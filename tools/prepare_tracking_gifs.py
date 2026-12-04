#!/usr/bin/env python3
"""Build complete-duration tracking GIF previews from verified original uploads.

Run with --originals pointing to the external original-GIF backup directory.
Keep media outside docs/: pages use immutable GitHub URLs, avoiding Pages' size cap.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import subprocess
import uuid
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PAGE = '7df1c9d9-fc7c-4ea6-8f4b-62720c4f6945'


def metadata(path):
    with Image.open(path) as image:
        duration = 0
        frames = int(getattr(image, 'n_frames', 1))
        for frame in range(frames):
            image.seek(frame)
            image.load()
            duration += image.info.get('duration', 0)
        return dict(width=image.width, height=image.height,
                    frames=frames, duration_ms=duration,
                    loop=int(image.info.get('loop', -1)))


def finish_duration(path, target_ms):
    """Correct the final GIF delay after 10-fps sampling, without re-encoding."""
    current = metadata(path)['duration_ms']
    difference = target_ms - current
    if not difference:
        return
    assert abs(difference) <= 100 and difference % 10 == 0
    data = bytearray(path.read_bytes())
    position = 13
    if data[10] & 128:
        position += 3 * (2 ** ((data[10] & 7) + 1))
    last_delay = None
    while position < len(data):
        marker = data[position]
        if marker == 0x3B:
            break
        if marker == 0x21:
            label = data[position + 1]
            position += 2
            if label == 0xF9:
                last_delay = position + 2
        elif marker == 0x2C:
            packed = data[position + 9]
            position += 10
            if packed & 128:
                position += 3 * (2 ** ((packed & 7) + 1))
            position += 1  # LZW minimum code size
        else:
            raise ValueError('Unexpected GIF block')
        while data[position]:
            position += 1 + data[position]
        position += 1
    assert last_delay is not None
    delay = int.from_bytes(data[last_delay:last_delay + 2], 'little') + difference // 10
    assert delay > 0
    data[last_delay:last_delay + 2] = delay.to_bytes(2, 'little')
    path.write_bytes(data)
    assert metadata(path)['duration_ms'] == target_ms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--originals', type=Path, required=True)
    args = parser.parse_args()
    archive = (ROOT / 'docs/en/notion' / (PAGE + '.md')).read_text()
    identifiers = {name: str(uuid.UUID(identifier)) for name, identifier in re.findall(
        r'- \*\*image\*\*: (.*?) — \[view original media\]\([^\n]+#([0-9a-f]{32})\)', archive)}
    spec = json.loads((ROOT / 'tools/media-spec.json').read_text())
    items = next(page['media'] for page in spec['pages'] if page['page_id'] == PAGE)
    output = ROOT / 'media/active-visual-tracking'
    output.mkdir(parents=True, exist_ok=True)

    def generate(item):
        identifier = identifiers[item['name']]
        original = args.originals / (identifier + '-original.gif')
        source = metadata(original)
        assert source['width'] == source['height'] and source['frames'] > 1
        target = output / (Path(item['out']).stem + '.gif')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error',
                        '-threads', '1', '-filter_complex_threads', '1',
                        '-ignore_loop', '1', '-i', str(original),
                        '-filter_complex',
                        '[0:v]fps=10,scale=256:256:flags=lanczos,split[x][p];'
                        '[p]palettegen=max_colors=64:stats_mode=diff[pal];'
                        '[x][pal]paletteuse=dither=none:diff_mode=rectangle',
                        '-loop', '0', '-y', str(target)], check=True)
        finish_duration(target, source['duration_ms'])
        result = metadata(target)
        assert result['width'] == result['height'] == 256
        assert result['loop'] == 0 and result['frames'] > 1
        row: dict = dict(file=str(target.relative_to(ROOT)), bytes=target.stat().st_size,
                   sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                   **result, source_name=item['name'], source_block=identifier,
                   source_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),
                   source_frames=source['frames'], source_duration_ms=source['duration_ms'])
        print(json.dumps(row), flush=True)
        return row

    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(generate, items))
    assert len(rows) == 16
    report = dict(policy='Full-duration 256x256, 10 fps, 64-color looping GIF previews; '
                  'spatial/temporal/palette resampling is lossy; originals are retained separately.',
                  source_page='https://unrealzoo.notion.site/' + PAGE.replace('-', ''),
                  total_bytes=sum(row['bytes'] for row in rows), assets=rows)
    (ROOT / 'reports/active-tracking-gifs.json').write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
