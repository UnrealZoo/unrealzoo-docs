"""Real GIFs, equal reserved boxes, 4 categories × 4 examples in both languages."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


class TrackingGalleryTests(unittest.TestCase):
    def test_bilingual_four_by_four_galleries(self):
        names = []
        for lang in ['en', 'zh']:
            source = (ROOT / 'docs' / lang / 'active-visual-tracking.md').read_text()
            self.assertNotIn('<video', source)
            groups = re.findall(r'<div class="uz-avt-grid" data-category="([^"]+)">(.*?)</div>', source, re.S)
            self.assertEqual([g[0] for g in groups], ['interior', 'palaces', 'wilds', 'modern'])
            urls = []
            for category, body in groups:
                self.assertEqual(body.count('<figure>'), 4)
                self.assertEqual(body.count('<figcaption>'), 4)
                images = re.findall(r'<img [^>]+>', body)
                self.assertEqual(len(images), 4)
                for image in images:
                    self.assertIn('width="256" height="256"', image)
                    self.assertIn('loading="lazy"', image)
                    match = re.search(r'src="([^"]+)"', image)
                    assert match is not None
                    url = match.group(1)
                    self.assertRegex(url, r'^https://raw\.githubusercontent\.com/UnrealZoo/unrealzoo-docs/[a-f0-9]{40}/media/active-visual-tracking/avt_' + category + r'_[1-4]\.gif$')
                    urls.append(url)
            names.append(urls)
        self.assertEqual(names[0], names[1])
        css = (ROOT / 'docs/assets/docs.css').read_text()
        self.assertIn('grid-template-columns: repeat(4, minmax(0, 1fr))', css)
        self.assertIn('grid-template-columns: repeat(2, minmax(0, 1fr))', css)
        self.assertIn('@media (max-width: 959px)', css)
        self.assertIn('@media (max-width: 359px)', css)
        self.assertIn('grid-template-columns: minmax(0, 1fr)', css)
        self.assertIn('aspect-ratio: 1 / 1', css)
        self.assertIn('object-fit: contain', css)

    def test_all_complete_duration_gifs_decode_and_match_manifest(self):
        report = json.loads((ROOT / 'reports/active-tracking-gifs.json').read_text())
        self.assertEqual(len(report['assets']), 16)
        self.assertEqual(len({a['file'] for a in report['assets']}), 16)
        total = 0
        for asset in report['assets']:
            path = ROOT / asset['file']
            self.assertFalse(path.is_relative_to(ROOT / 'docs'))
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), asset['sha256'])
            total += path.stat().st_size
            with Image.open(path) as image:
                self.assertEqual(image.format, 'GIF')
                self.assertEqual(image.size, (256, 256))
                self.assertEqual(image.info['loop'], 0)
                frames = int(getattr(image, 'n_frames', 1))
                self.assertGreater(frames, 1)
                self.assertEqual(frames, asset['frames'])
                duration = 0
                for frame in range(frames):
                    image.seek(frame)
                    image.load()
                    duration += image.info['duration']
                self.assertEqual(duration, asset['duration_ms'])
                self.assertEqual(duration, asset['source_duration_ms'])
        self.assertEqual(total, report['total_bytes'])


if __name__ == '__main__':
    unittest.main()
