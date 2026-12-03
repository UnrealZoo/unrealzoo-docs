"""Regression coverage for original upstream feature demonstrations."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FeatureMediaTests(unittest.TestCase):
    def test_original_assets_and_bilingual_embeds(self):
        manifest = ROOT/'reports/feature-media.json'
        self.assertTrue(manifest.is_file(), 'Original demonstrations must be inventoried')
        entries = json.loads(manifest.read_text())['assets']
        required = ['mujoco_go1_keyboard.gif','mujoco_go1_parkour_third_person.gif',
                    'mujoco_go1_parkour_depth.gif','mujoco_microduck.gif',
                    'MCP_Scene_Nav_1080x576.gif','MCP_Scene_Caption_1080x576.gif',
                    'MCP_set_app_1080x576.gif','lidar_street_slam.png']
        names = {Path(entry['path']).name for entry in entries}
        self.assertFalse(set(required)-names)
        seen = set()
        pages = {lang:'\n'.join((ROOT/f'docs/{lang}/{page}.md').read_text()
                               for page in ['mujoco','runtime-mcp','perception-and-customization'])
                 for lang in ['en','zh']}
        for entry in entries:
            self.assertNotIn(entry['url'],seen)
            seen.add(entry['url'])
            self.assertRegex(entry['url'],r'https://raw\.githubusercontent\.com/[^/]+/[^/]+/[0-9a-f]{40}/')
            for lang in pages:
                self.assertIn(entry['url'],pages[lang])
                self.assertIn(entry[lang],pages[lang])
            if 'local' in entry:
                asset = ROOT/'docs'/entry['local']
                self.assertEqual(hashlib.sha256(asset.read_bytes()).hexdigest(),entry['sha256'])
            if entry['path'].endswith('.gif'):
                self.assertGreater(entry['frames'],1)
        for lang,body in pages.items():
            for tag in re.findall(r'<img [^>]+>',body):
                self.assertIn('loading="lazy"',tag)
                self.assertIn('width="',tag)
                self.assertIn('height="',tag)


if __name__=='__main__':
    unittest.main()
