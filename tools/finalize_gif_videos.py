"""Finalize and verify source-GIF playback derivatives after encoding.
Run using a Python environment with Pillow and PyAV (the local Hermes venv).
Input item manifests retain original sources outside the publication directory.
"""
import concurrent.futures
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(path):
    import av
    item = json.loads(path.read_text())
    source = Path(item['original']['backup_path'])
    target = ROOT / item['derivative']['path']
    if digest(source) != item['original']['sha256'] or digest(target) != item['derivative']['sha256']:
        raise ValueError('Source/derivative hash mismatch: ' + item['block_id'])
    info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_frames', '-show_streams', '-of', 'json', str(target)], capture_output=True, text=True, check=True).stdout)
    frames = info['frames']
    stream = info['streams'][0]
    durations = item['original']['frame_durations_ms']
    starts = []
    position = 0
    for duration in durations:
        starts.append(position / 1000)
        position += duration
    if len(frames) != len(starts):
        raise ValueError('Frame count mismatch')
    timestamp_error = max(abs(float(frame['best_effort_timestamp_time']) - start) for frame, start in zip(frames, starts))
    duration_error = abs(float(stream['duration']) - position / 1000)
    if timestamp_error > 0.00011 or duration_error > 0.00011:
        raise ValueError('Presentation timing mismatch')
    if stream['width'] != item['original']['width'] or stream['height'] != item['original']['height']:
        raise ValueError('Dimensions changed')
    # Decode every frame, not just the MP4 headers.
    with av.open(str(target)) as container:
        decoded = sum(1 for _ in container.decode(video=0))
    if decoded != len(starts):
        raise ValueError('Full decode frame count mismatch')
    interval = max(1, len(starts) // 24)
    filters = f"[0:v]format=yuv420p,select='not(mod(n,{interval}))',settb=1/1000,setpts=N*1000[a];[1:v]format=yuv420p,select='not(mod(n,{interval}))',settb=1/1000,setpts=N*1000[b];[a][b]ssim"
    run = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-threads', '2', '-ignore_loop', '1', '-i', str(source), '-threads', '2', '-i', str(target), '-filter_complex_threads', '1', '-filter_complex', filters, '-an', '-f', 'null', '-'], capture_output=True, text=True, check=True)
    scores = re.findall(r'All:([0-9.]+)', run.stderr)
    if not scores:
        raise ValueError('No quality measurement')
    item['derivative'].update(frames=decoded, duration_seconds=float(stream['duration']), max_frame_timestamp_error_seconds=timestamp_error)
    item['validation'] = {'full_decode': True, 'all_frames_preserved': True, 'variable_frame_timestamps_preserved': True, 'last_frame_hold_preserved': True, 'duration_error_seconds': duration_error, 'ssim_sample_all_yuv420p': float(scores[-1]), 'ssim_sampling_every_n_frames': interval, 'note': 'SSIM is a sampled signal metric, not a claim of mathematical or perceptual losslessness; GIF dithering is difficult to compress.'}
    item['status'] = 'verified'
    item.pop('error', None)
    path.write_text(json.dumps(item, indent=2) + '\n')
    return item


def main():
    paths = sorted((ROOT / 'reports/gif-video-optimization-items').glob('*.json'))
    if len(paths) != 27:
        raise ValueError('Expected all 27 animated source blocks')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        items = list(executor.map(verify, paths))
    # Original proxy files are truncated previews, not authoritative originals.
    # Do not keep them in the published directory once verified full derivatives exist.
    for item in items:
        proxy = ROOT / 'docs/en/notion/assets' / (item['block_id'] + '.gif')
        if proxy.exists():
            backup = Path(item['original']['backup_path']).with_name(item['block_id'] + '-proxy.gif')
            if not backup.exists() or digest(backup) != item['proxy']['sha256'] or digest(proxy) != item['proxy']['sha256']:
                raise ValueError('Proxy backup not verified')
            proxy.unlink()
    summary = {'items': items, 'summary': {'animations': len(items), 'truncated_proxy_count': sum(i['proxy_truncated'] for i in items), 'proxy_bytes': sum(i['proxy']['bytes'] for i in items), 'complete_original_bytes': sum(i['original']['bytes'] for i in items), 'playback_bytes': sum(i['derivative']['bytes'] for i in items), 'complete_original_frames': sum(i['original']['frames'] for i in items), 'playback_frames': sum(i['derivative']['frames'] for i in items), 'ssim_sample_min': min(i['validation']['ssim_sample_all_yuv420p'] for i in items), 'ssim_sample_max': max(i['validation']['ssim_sample_all_yuv420p'] for i in items)}}
    (ROOT / 'reports/gif-video-optimization.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary['summary'], indent=2))


if __name__ == '__main__':
    main()
