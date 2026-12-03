"""Source-level bilingual regression checks; no simulator or network required."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
NEW_GUIDES = ['mujoco', 'runtime-mcp', 'perception-and-customization']


def text(locale, page):
    return (ROOT / 'docs' / locale / (page + '.md')).read_text()


def headings(source):
    result, fenced = [], False
    for line in source.splitlines():
        if line.strip().startswith('```'):
            fenced = not fenced
            continue
        match = re.match(r'^(#{1,6})\s+', line)
        if match and not fenced:
            result.append(len(match.group(1)))
    return result


class BilingualDocsTests(unittest.TestCase):
    def test_primary_pages_never_depend_on_english_fallback(self):
        en = {p.name for p in (ROOT / 'docs/en').glob('*.md')}
        zh = {p.name for p in (ROOT / 'docs/zh').glob('*.md')}
        self.assertEqual(en, zh)

    def test_new_workflows_have_substantive_bilingual_guides(self):
        for page in NEW_GUIDES:
            for locale in ['en', 'zh']:
                with self.subTest(page=page, locale=locale):
                    source = text(locale, page)
                    self.assertGreater(len(source), 1200)
                    self.assertIn('https://github.com/', source)
                    self.assertGreaterEqual(len(headings(source)), 5)

    def test_new_guides_preserve_section_and_reference_coverage(self):
        for page in NEW_GUIDES:
            with self.subTest(page=page):
                en, zh = text('en', page), text('zh', page)
                self.assertEqual(headings(en), headings(zh))
                urls = lambda s: {u.rstrip('.,;') for u in re.findall(r"https?://[^\s)>`\"']+", s)}
                self.assertEqual(urls(en), urls(zh))

    def test_main_documentation_has_no_invalid_plain_text_fences(self):
        for locale in ['en', 'zh']:
            for path in (ROOT / 'docs' / locale).glob('*.md'):
                with self.subTest(path=str(path)):
                    self.assertNotIn('```plain text', path.read_text())

    def test_asset_import_has_matching_complete_step_structure(self):
        en, zh = text('en', 'import-custom-assets'), text('zh', 'import-custom-assets')
        self.assertEqual(headings(en), headings(zh))
        for source in [en, zh]:
            self.assertIn('pakchunk111', source)
            self.assertIn('PrimaryAssetLabel', source)
            self.assertIn('Package Project', source)

    def test_licenses_are_explicit_and_do_not_reference_missing_notices(self):
        self.assertIn('Apache License', (ROOT / 'LICENSE').read_text())
        for locale in ['en', 'zh']:
            source = text(locale, 'citation')
            self.assertIn('Apache-2.0', source)
            self.assertNotIn('MIT', source)
            self.assertNotIn('THIRD_PARTY_NOTICES', source)

    def test_chinese_control_labels_do_not_confuse_turning_and_strafing(self):
        source = text('zh', 'user-guide')
        self.assertRegex(source, r'\|\s*`J`\s*\|\s*左转\s*\|')
        self.assertRegex(source, r'\|\s*`L`\s*\|\s*右转\s*\|')

    def test_gallery_has_chinese_labels_without_changing_scene_identifiers(self):
        import json
        en = json.loads((ROOT / 'docs/assets/scenes-en.json').read_text())
        zh = json.loads((ROOT / 'docs/assets/scenes-zh.json').read_text())
        self.assertEqual(zh['valueLabels']['Exterior'], '室外')
        self.assertEqual(zh['valueLabels']['Navigation'], '导航')
        self.assertEqual(len(en['scenes']), len(zh['scenes']))
        tags = {value for scene in zh['scenes']
                for key in ['cats', 'scale', 'style', 'dyn', 'agents', 'tasks']
                for value in scene[key] if value}
        self.assertFalse(tags - set(zh['valueLabels']))
        for a, b in zip(en['scenes'], zh['scenes']):
            for key in a:
                if key != 'note':
                    self.assertEqual(a[key], b[key], (a['name'], key))
        for scene in zh['scenes']:
            if scene['note']:
                self.assertRegex(scene['note'], r'[\u4e00-\u9fff]')

    def test_feature_guides_are_in_the_navigation(self):
        config = (ROOT / 'mkdocs.yml').read_text()
        for page in NEW_GUIDES:
            self.assertIn(page + '.md', config)


if __name__ == '__main__':
    unittest.main()
