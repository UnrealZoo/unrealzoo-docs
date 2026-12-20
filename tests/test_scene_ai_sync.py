import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('sync_scene_ai', ROOT / 'tools/sync_scene_ai.py')

def module():
    mod = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(mod)
    return mod

class SceneAiSyncTests(unittest.TestCase):
    def setUp(self):
        self.mod = module()
        self.url = 'https://www.fab.com/listings/32aca4d1-84c0-4ad9-950c-9dde7995dca8'
        self.mapping = {'fabUrl': self.url, 'sourceUrl': 'https://example.test/original'}

    def record(self, flag, status=200):
        return {self.url: {'fabUrl': self.url, 'httpStatus': status, 'checkedAt': '2026-12-20T00:00:00Z', 'data': {'uid': self.url.rsplit('/', 1)[1], 'isAiForbidden': flag}}}

    def test_flags_remain_tristate(self):
        for flag, expected in [(True, 'noai'), (False, 'ai-allowed'), (None, 'unknown'), ('false', 'unknown'), (0, 'unknown')]:
            with self.subTest(flag=flag):
                ai = self.mod.ai_record(self.mapping, self.record(flag))
                self.assertEqual(ai['status'], expected)
                self.assertIs(ai['isAiForbidden'], flag if isinstance(flag, bool) else None)

    def test_unavailable_is_never_allowed(self):
        for code in (403, 404, 429, None):
            ai = self.mod.ai_record(self.mapping, self.record(False, code))
            self.assertEqual(ai['status'], 'unknown')
            self.assertIsNone(ai['isAiForbidden'])

    def test_candidate_link_does_not_grant_permission(self):
        mapping = dict(self.mapping, mappingStatus='candidate')
        ai = self.mod.ai_record(mapping, self.record(False))
        self.assertEqual(ai['status'], 'unknown')
        self.assertEqual(ai['reason'], 'candidate-source')
        self.assertIsNone(ai['isAiForbidden'])
        self.assertEqual(ai['fabUrl'], self.url)

    def test_original_authorization_is_not_a_fabricated_fab_flag(self):
        mapping = {'ownership': 'original', 'generativeAiAllowed': True,
                   'confirmedAt': '2026-12-20', 'permissionBasis': 'UnrealZoo maintainer confirmation'}
        ai = self.mod.ai_record(mapping, {})
        self.assertEqual(ai['status'], 'ai-allowed')
        self.assertEqual(ai['reason'], 'maintainer-confirmed-original')
        self.assertEqual(ai['checkedAt'], '2026-12-20')
        self.assertIsNone(ai['isAiForbidden'])
        self.assertIsNone(ai['fabUrl'])
        self.assertIsNone(ai['evidenceEndpoint'])

    def test_labels_explicitly_scope_noai_to_generative_ai(self):
        for lang in ('en', 'zh'):
            self.assertEqual(self.mod.LABELS[lang]['aiNoAI'], 'GenAI: No')
            self.assertEqual(self.mod.LABELS[lang]['aiAllowed'], 'GenAI: Yes')
            self.assertEqual(self.mod.LABELS[lang]['aiUnknown'], 'GenAI: ?')
        self.assertIn('生成式', self.mod.LABELS['zh']['aiDisclaimer'])

    def test_summary_only_defines_marks_and_links_to_licenses(self):
        rows = [{'name': 'Demo', 'ai': {'status': 'unknown', 'checkedAt': None}}]
        for lang in ('en', 'zh'):
            text = self.mod.update_summary('## Scene List' if lang == 'en' else '## 场景清单', rows, lang)
            self.assertIn('GenAI', text)
            self.assertIn('https://www.fab.com/eula', text)
            self.assertIn('https://www.unrealengine.com/eula/content', text)
            self.assertLess(len(text), 500)
            self.assertNotIn('Agent API', text)
            self.assertNotIn('Exact-name', text)

    def test_confirmed_source_replaces_candidate_link_label(self):
        text = '    | Map | Category | Scale | Style | Dynamics | Agents | Tasks | UE | Cost | Source | Preview | GenAI |\n    |---|---|---|---|---|---|---|---|---|---|---|---|\n    | `Demo` | Outside | Large | Modern | None | Human | Tracking | UE5 | Free | [Candidate Fab source (map association unverified)](' + self.url + ') | screenshot | ? |\n'
        updated = self.mod.update_table(text, {'Demo': {'status': 'noai', 'fabUrl': self.url, 'reason': 'official-api'}}, 'en')
        self.assertNotIn('Candidate', updated)
        self.assertIn('[Marketplace](' + self.url + ')', updated)
        self.assertIn('[No](' + self.url + ')', updated)

    def test_maintainer_confirmed_associations_are_not_candidates(self):
        mappings = json.loads((ROOT / 'tools/scene_fab_sources.json').read_text())['scenes']
        names = {'ContainerYard_Day', 'Demo_Roof', 'Greek_Island', 'Map_ChemicalPlant_1', 'MiddleEast', 'Old_Town'}
        for lang in ('en', 'zh'):
            data = json.loads((ROOT / f'docs/assets/scenes-{lang}.json').read_text())
            for scene in data['scenes']:
                if scene['name'] not in names:
                    continue
                self.assertEqual(mappings[scene['name']]['mappingStatus'], 'confirmed')
                self.assertEqual(scene['ai']['reason'], 'official-api')
                self.assertFalse(scene['preview']['candidate'])
                self.assertEqual(scene['ai']['status'], 'ai-allowed' if scene['name'] == 'ContainerYard_Day' else 'noai')
            self.assertNotIn('candidate-source', json.dumps(data['scenes']))

    def test_requested_night_duplicates_are_merged_without_losing_metadata(self):
        for lang in ('en', 'zh'):
            data = json.loads((ROOT / f'docs/assets/scenes-{lang}.json').read_text())
            text = (ROOT / f'docs/{lang}/scene-gallery.md').read_text()
            for name in ('ContainerYard_Night', 'SuburbNeighborhood_Night'):
                records = [s for s in data['scenes'] if s['name'] == name]
                self.assertEqual(len(records), 1)
                self.assertTrue(records[0]['cats'])
                self.assertEqual(records[0]['ue'], 'UE4')
                self.assertEqual(set(records[0]['tasks']), {'Navigation', 'Tracking'})
                self.assertTrue(records[0]['img'])
                self.assertTrue(records[0]['source'])
                rows = [line for line in text.splitlines() if line.startswith('    | ') and '`' + name + '`' in line]
                self.assertEqual(len(rows), 1)
                self.assertIn('id="' + records[0]['anchor'][1:] + '"', rows[0])
            self.assertEqual(sum(s['name'] == 'SuburbNeighborhood_Day' for s in data['scenes']), 1)

    def test_missing_mapping_is_unknown(self):
        self.assertEqual(self.mod.ai_record({}, {})['status'], 'unknown')

    def test_wrong_listing_is_unknown(self):
        records = self.record(False)
        records[self.url]['data']['uid'] = '00000000-0000-0000-0000-000000000000'
        self.assertEqual(self.mod.ai_record(self.mapping, records)['status'], 'unknown')

    def test_markdown_sync_preserves_rows_and_is_idempotent(self):
        text = '# Gallery\n\n    | Map | Category | Scale | Style | Dynamics | Agents | Tasks | UE | Cost | Source | Preview |\n    |---|---|---|---|---|---|---|---|---|---|---|\n    | `Demo` | Outside | Large | Modern | None | Human | Tracking | UE5 | Free | — | screenshot |\n'
        updated = self.mod.update_table(text, {'Demo': {'status': 'unknown', 'fabUrl': None}}, 'en')
        self.assertIn('GenAI', updated)
        self.assertIn(' ? |', updated)
        self.assertEqual(updated.count('`Demo`'), 1)
        self.assertEqual(updated, self.mod.update_table(updated, {'Demo': {'status': 'unknown', 'fabUrl': None}}, 'en'))

    def test_published_catalog_parity_and_provenance(self):
        en = json.loads((ROOT / 'docs/assets/scenes-en.json').read_text())
        zh = json.loads((ROOT / 'docs/assets/scenes-zh.json').read_text())
        self.assertEqual([s['name'] for s in en['scenes']], [s['name'] for s in zh['scenes']])
        self.assertEqual(len(en['scenes']), 101)
        for left, right in zip(en['scenes'], zh['scenes']):
            self.assertEqual(left['ai'], right['ai'])
            ai = left['ai']
            self.assertIn(ai['status'], ('noai', 'ai-allowed', 'unknown'))
            if ai['status'] != 'unknown':
                self.assertTrue(ai['checkedAt'])
                if ai['reason'] == 'maintainer-confirmed-original':
                    self.assertEqual(left['name'], 'FlexibleRoom')
                    self.assertIsNone(ai['isAiForbidden'])
                    self.assertIsNone(ai['evidenceEndpoint'])
                else:
                    self.assertTrue(ai['evidenceEndpoint'].startswith('https://www.fab.com/p/agents/listings/'))
                    self.assertIsInstance(ai['isAiForbidden'], bool)
        self.assertEqual(en['aiNoAI'], 'GenAI: No')
        self.assertEqual(zh['aiUnknown'], 'GenAI: ?')

if __name__ == '__main__':
    unittest.main()
