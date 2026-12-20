import json
import pathlib
import unittest
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ScenePreviewTests(unittest.TestCase):
    def test_fab_examples_have_traceable_sources_in_both_languages(self):
        manifest = json.loads((ROOT / 'docs/assets/scene-preview-sources.json').read_text())
        self.assertEqual(len(manifest['scenes']), 12)
        for lang in ('en', 'zh'):
            data = json.loads((ROOT / f'docs/assets/scenes-{lang}.json').read_text())
            self.assertEqual(len(data['scenes']), 108)
            examples = [s for s in data['scenes'] if s.get('preview', {}).get('kind') in ('fab-example', 'project-example')]
            self.assertEqual(len(examples), 13)
            self.assertEqual({s['name'] for s in examples}, set(manifest['scenes']))
            self.assertTrue(all(s.get('img') for s in data['scenes']))
            for scene in examples:
                source = scene['preview']
                self.assertEqual(source, manifest['scenes'][scene['name']])
                self.assertEqual(scene['img'], source['imageFile'])
                if source['kind'] == 'fab-example':
                    self.assertEqual(source['fabUrl'], scene['ai']['fabUrl'])
                    self.assertTrue(source['imageUrl'].startswith('https://media.fab.com/'))
                    self.assertTrue(source['mediaUid'])
                    self.assertEqual(source['candidate'], scene['ai']['reason'] == 'candidate-source')
                    if source['candidate']:
                        self.assertEqual(scene['ai']['status'], 'unknown')
                else:
                    self.assertEqual(scene['name'], 'track_train')
                    self.assertEqual(scene['ai']['status'], 'unknown')
                    self.assertTrue(source['sourceUrl'].startswith('https://github.com/UnrealZoo/unrealzoo-gym/blob/'))
                self.assertTrue(source['seller'])
                self.assertTrue(source['retrievedAt'])
                with Image.open(ROOT / f'docs/{lang}/assets/scenes' / scene['img']) as image:
                    self.assertGreaterEqual(image.width, 960)
                    self.assertGreaterEqual(image.height, 500)
            text = (ROOT / f'docs/{lang}/scene-gallery.md').read_text()
            self.assertNotIn('Fab product example', text)
            self.assertNotIn('Fab 商品示例图', text)
            self.assertNotIn('Image sources:', text)
            self.assertNotIn('图源：', text)
            for scene in examples:
                lines = [line for line in text.splitlines() if line.startswith('    | ') and '`' + scene['name'] + '`' in line]
                self.assertTrue(lines)
                self.assertTrue(all(scene['img'] in line for line in lines))


if __name__ == '__main__':
    unittest.main()
