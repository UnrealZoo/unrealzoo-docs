"""Catalogue identity and lossless legacy-name migration regressions."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {'SuburbNeighborhood_Day', 'ContainerYard_Day', 'Demo_Roof', 'Greek_Island', 'Map_ChemicalPlant_1', 'MiddleEast', 'Old_Town'}


class SceneDeduplicationTests(unittest.TestCase):
    def test_every_map_is_unique_and_legacy_names_are_preserved(self):
        audit = json.loads((ROOT / 'tools/scene_gallery_merges.json').read_text())
        self.assertEqual({m['canonical'] for m in audit['merges']}, EXPECTED)
        self.assertEqual(audit['beforeRows'], 108)
        self.assertEqual(audit['afterRows'], 101)
        for lang in ('en', 'zh'):
            data = json.loads((ROOT / f'docs/assets/scenes-{lang}.json').read_text())
            scenes = data['scenes']
            self.assertEqual(len(scenes), 101)
            self.assertEqual(len({s['name'] for s in scenes}), 101)
            names_and_aliases = [n for s in scenes for n in [s['name']] + s.get('aliases', [])]
            self.assertEqual(len(names_and_aliases), 107)
            self.assertEqual(len(set(names_and_aliases)), 107)
            by_name = {s['name']: s for s in scenes}
            text = (ROOT / f'docs/{lang}/scene-gallery.md').read_text()
            for merge in audit['merges']:
                scene = by_name[merge['canonical']]
                self.assertEqual(scene.get('aliases', []), merge['aliases'])
                self.assertTrue(scene['cats'])
                self.assertTrue(scene['img'])
                self.assertTrue(scene['videoEmbed'])
                for file in merge['originalImages']:
                    self.assertTrue((ROOT / f'docs/{lang}/assets/scenes' / file).is_file())
                    self.assertTrue(file == scene['img'] or any(u.endswith('/' + file) for u in scene['extra']))
                    self.assertIn(file, text)
                for url in merge['originalLinks']:
                    self.assertIn(url, [scene['source'], scene['videoEmbed']] + scene['extra'])
                for anchor in merge['originalAnchors']:
                    self.assertIn('id="' + anchor[1:] + '"', text)
                if merge.get('historicalPage'):
                    history = (ROOT / merge['historicalPage']).read_text()
                    # Preserve the source token literally; the historical ChemicalPlant cell has a trailing comma.
                    self.assertRegex(history, r'\| Name\s*\| ' + re.escape(scene['name']) + r'(?:\s*\||,\s*\|)')
            self.assertIn('crash', by_name['ContainerYard_Day']['note'].lower())
            self.assertEqual(by_name['FlexibleRoom']['ai']['reason'], 'maintainer-confirmed-original')
            self.assertEqual(by_name['track_train']['ai']['status'], 'unknown')
            self.assertFalse(by_name['FlexibleRoom'].get('aliases'))
            self.assertFalse(by_name['track_train'].get('aliases'))
            for group in audit['distinctVariantsRetained']:
                self.assertTrue(all(name in by_name for name in group))

    def test_native_tables_have_one_primary_row_per_map(self):
        for lang in ('en', 'zh'):
            text = (ROOT / f'docs/{lang}/scene-gallery.md').read_text()
            rows = [line for line in text.splitlines() if line.startswith('    | ') and re.search(r'`([^`]+)`', line)]
            primary = [match.group(1) for line in rows if (match := re.search(r'`([^`]+)`', line))]
            self.assertEqual(len(primary), 101)
            self.assertEqual(len(set(primary)), 101)
            self.assertTrue(all(len(line.split('|')) == 14 for line in rows))
            incompatible = next(line for line in text.splitlines() if line.startswith('    - **') and 'Rendering Incompatible' in line)
            self.assertIn('(5):', incompatible)
            self.assertEqual(set(re.findall(r'`([^`]+)`', incompatible)), {'Lighthouse Island', 'School Gym', 'Supermarket', 'Victorian Train Station', 'World Football Stadium'})


if __name__ == '__main__':
    unittest.main()
