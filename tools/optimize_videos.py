#!/usr/bin/env python3
"""Conservative MP4 optimization using a frozen source inventory.

Dry-run unless --apply is passed. Deduplicate by source hash, never rescale or
force an output frame rate, copy audio without generation loss, and retain an
external source backup before atomic replacement. Only apply an encode with
>=10% savings, frame/dimension/audio/timing checks, and full-frame SSIM >=0.985.
Other MP4s get lossless faststart remuxing only when needed.
"""
import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
from fractions import Fraction
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def faststart(path):
    atoms = []
    size = Path(path).stat().st_size
    with Path(path).open('rb') as handle:
        offset = 0
        while offset + 8 <= size:
            handle.seek(offset)
            length, kind = struct.unpack('>I4s', handle.read(8))
            if length == 1:
                length = struct.unpack('>Q', handle.read(8))[0]
            elif length == 0:
                length = size - offset
            if length < 8 or offset + length > size:
                raise ValueError('Invalid MP4 box size')
            atoms.append(kind)
            offset += length
    return b'moov' in atoms and b'mdat' in atoms and atoms.index(b'moov') < atoms.index(b'mdat')


def should_encode(row):
    return row['bytes'] >= 2 * 1024 * 1024 and (
        '/notion/assets/' in row['path'] or int(row['video'].get('bit_rate') or 0) >= 2_000_000
    )


def worth_encoding(before, after):
    return after <= before * 0.90


def probe(path):
    result = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', str(path)], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    video = next(s for s in data['streams'] if s['codec_type'] == 'video')
    return {'width': video['width'], 'height': video['height'], 'frames': int(video['nb_read_frames']), 'video_duration': float(video.get('duration') or data['format']['duration']), 'audio': sum(s['codec_type'] == 'audio' for s in data['streams']), 'fps': video['avg_frame_rate'], 'codec': video['codec_name'], 'pix_fmt': video['pix_fmt']}


def integrity_errors(before, after):
    errors = []
    for key in ('width', 'height', 'frames', 'audio'):
        if before[key] != after[key]:
            errors.append(f'{key} changed: {before[key]} -> {after[key]}')
    if abs(before['video_duration'] - after['video_duration']) > 0.08:
        errors.append('Video duration changed by more than 80 ms')
    return errors


def compare(source, target):
    # Compare corresponding frame indices, not ambiguous duplicate source PTS.
    filters = '[0:v]settb=AVTB,setpts=N/(25*TB)[a];[1:v]settb=AVTB,setpts=N/(25*TB)[b];[a][b]ssim'
    result = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-threads', '2', '-i', str(source), '-threads', '2', '-i', str(target), '-filter_complex_threads', '2', '-filter_complex', filters, '-an', '-f', 'null', '-'], capture_output=True, text=True, check=True)
    matches = re.findall(r'All:([0-9.]+)', result.stderr)
    if not matches:
        raise ValueError('SSIM result missing')
    return float(matches[-1])


def optimize_group(group, root, backup, work, apply, reuse_main):
    row = group[0]
    source = root / row['path']
    expected = row['sha256']
    if any(digest(root / r['path']) != expected for r in group):
        raise ValueError('Source differs from frozen inventory: ' + row['path'])
    result = {'source_sha256': expected, 'paths': [r['path'] for r in group], 'copies': len(group), 'original_bytes': row['bytes'], 'action': 'unchanged', 'reencode_candidate': should_encode(row)}
    if not apply:
        result.update(output_bytes=row['bytes'], output_sha256=expected)
        return result
    before = probe(source)
    target = work / (expected + '.mp4')
    if should_encode(row):
        for crf in ([22, 20, 18] if row['bytes'] > 100 * 1024 * 1024 else [20, 18]):
            if crf == 22 and row['bytes'] > 100 * 1024 * 1024 and reuse_main and reuse_main.is_file():
                shutil.copy2(reuse_main, target)
            else:
                fps = float(Fraction(row['video']['avg_frame_rate']))
                command = ['ffmpeg', '-v', 'error', '-y', '-threads', '4', '-i', str(source), '-map', '0:v:0', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-threads', '4', '-pix_fmt', 'yuv420p', '-vsync', '0', '-g', str(max(1, round(fps * 2))), '-c:a', 'copy', '-movflags', '+faststart', str(target)]
                subprocess.run(command, check=True, timeout=900)
            after = probe(target)
            errors = integrity_errors(before, after)
            if errors:
                raise ValueError(row['path'] + ': ' + '; '.join(errors))
            ssim = compare(source, target)
            if ssim >= 0.985 and worth_encoding(row['bytes'], target.stat().st_size):
                result.update(action='reencoded', crf=crf, ssim=ssim)
                break
            if not worth_encoding(row['bytes'], target.stat().st_size):
                break
        else:
            result['note'] = 'No candidate met quality/size gate'
    if result['action'] == 'unchanged' and not faststart(source):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(source), '-map', '0', '-c', 'copy', '-movflags', '+faststart', str(target)], check=True, timeout=120)
        result['action'] = 'lossless_faststart'
    if result['action'] != 'unchanged':
        after = probe(target)
        errors = integrity_errors(before, after)
        if errors or not faststart(target):
            raise ValueError(row['path'] + ': final media validation failed ' + str(errors))
        # Decode audio and video, not just headers. Passthrough avoids mux timing warnings.
        subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', str(target), '-map', '0:v:0', '-map', '0:a?', '-vsync', '0', '-f', 'null', '-'], capture_output=True, check=True, timeout=300)
        backup.mkdir(parents=True, exist_ok=True)
        backup_path = backup / (expected + '.mp4')
        if not backup_path.exists():
            shutil.copy2(source, backup_path)
        if digest(backup_path) != expected:
            raise ValueError('Source backup hash mismatch')
        for item in group:
            path = root / item['path']
            temporary = path.with_name('.' + path.name + '.optimized-part')
            shutil.copy2(target, temporary)
            os.replace(temporary, path)
        result.update(output_bytes=target.stat().st_size, output_sha256=digest(target), source_backup=str(backup_path), source_probe=before, output_probe=after, faststart=True, decoded=True)
    else:
        result.update(output_bytes=row['bytes'], output_sha256=expected, source_probe=before, output_probe=before, faststart=faststart(source))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--backup', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--reuse-main', type=Path)
    args = parser.parse_args()
    rows = json.loads(args.inventory.read_text())
    groups = {}
    for row in rows:
        groups.setdefault(row['sha256'], []).append(row)
    args.work.mkdir(parents=True, exist_ok=True)
    results = []
    args.report.parent.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(optimize_group, group, args.root, args.backup, args.work, args.apply, args.reuse_main) for group in groups.values()]
        for future in concurrent.futures.as_completed(futures):
            item = future.result()
            results.append(item)
            args.report.write_text(json.dumps(sorted(results, key=lambda r:r['paths'][0]), indent=2, ensure_ascii=False) + '\n')
            print(json.dumps({k:item.get(k) for k in ['paths','action','original_bytes','output_bytes','ssim']}, ensure_ascii=False), flush=True)
    print(json.dumps({'unique_videos':len(results),'logical_files':sum(r['copies'] for r in results),'bytes_before':sum(r['original_bytes']*r['copies'] for r in results),'bytes_after':sum(r['output_bytes']*r['copies'] for r in results),'action_counts':{a:sum(r['action']==a for r in results) for a in sorted(set(r['action'] for r in results))}},indent=2))


if __name__ == '__main__':
    main()
