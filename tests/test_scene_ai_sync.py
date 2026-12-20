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

    def test_missing_mapping_is_unknown(self):
        self.assertEqual(self.mod.ai_record({}, {})['status'], 'unknown')

    def test_wrong_listing_is_unknown(self):
        records = self.record(False)
        records[self.url]['data']['uid'] = '00000000-0000-0000-0000-000000000000'
        self.assertEqual(self.mod.ai_record(self.mapping, records)['status'], 'unknown')

    def test_markdown_sync_preserves_rows_and_is_idempotent(self):
        text = '# Gallery\n\n    | Map | Category | Scale | Style | Dynamics | Agents | Tasks | UE | Cost | Source | Preview |\n    |---|---|---|---|---|---|---|---|---|---|---|\n    | `Demo` | Outside | Large | Modern | None | Human | Tracking | UE5 | Free | — | screenshot |\n'
        updated = self.mod.update_table(text, {'Demo': {'status': 'unknown', 'fabUrl': None}}, 'en')
        self.assertIn('AI usage', updated)
        self.assertIn('Unverified', updated)
        self.assertEqual(updated.count('`Demo`'), 1)
        self.assertEqual(updated, self.mod.update_table(updated, {'Demo': {'status': 'unknown', 'fabUrl': None}}, 'en'))

    def test_published_catalog_parity_and_provenance(self):
        en = json.loads((ROOT / 'docs/assets/scenes-en.json').read_text())
        zh = json.loads((ROOT / 'docs/assets/scenes-zh.json').read_text())
        self.assertEqual([s['name'] for s in en['scenes']], [s['name'] for s in zh['scenes']])
        self.assertEqual(len(en['scenes']), 110)
        for left, right in zip(en['scenes'], zh['scenes']):
            self.assertEqual(left['ai'], right['ai'])
            ai = left['ai']
            self.assertIn(ai['status'], ('noai', 'ai-allowed', 'unknown'))
            if ai['status'] != 'unknown':
                self.assertTrue(ai['checkedAt'])
                self.assertTrue(ai['evidenceEndpoint'].startswith('https://www.fab.com/p/agents/listings/'))
                self.assertIsInstance(ai['isAiForbidden'], bool)
        self.assertEqual(en['aiNoAI'], 'NoAI')
        self.assertEqual(zh['aiUnknown'], '待核实')

if __name__ == '__main__':
    unittest.main()
