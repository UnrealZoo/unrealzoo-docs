"""Editorial regressions for maintained guides, excluding historical archives."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EditorialConsistencyTests(unittest.TestCase):
    def test_spelling_and_term_case(self):
        forbidden = ['Imcompatable', 'icluding', 'rendering ,', 'examplar',
                     'sequneces', 'a item', 'BluePrint', 'Navmesh']
        for lang in ['en', 'zh']:
            for p in (ROOT/'docs'/lang).glob('*.md'):
                for word in forbidden:
                    self.assertNotIn(word, p.read_text(), f'{p.name}: {word}')

    def test_chinese_gallery_tag_cell_punctuation(self):
        source = (ROOT/'docs/zh/scene-gallery.md').read_text()
        rows = []
        for line in source.splitlines():
            cells = line.split('|')
            if line.lstrip().startswith('|') and len(cells) == 13 and '`' in cells[1]:
                rows.append(cells)
                for cell in cells[2:8]:
                    # Inline code and links, if introduced later, are not prose.
                    prose = re.sub(r'`+[^`]*`+|\[[^\]]*\]\([^)]*\)', '', cell)
                    self.assertNotIn(',', prose)
        self.assertEqual(len(rows), 110)
        self.assertIn('每批显示 24 个场景', source)

    def test_gallery_ui_uses_corrected_english_display_alias(self):
        data = json.loads((ROOT/'docs/assets/scenes-en.json').read_text())
        self.assertEqual(data.get('valueLabels', {}).get('Rendering Imcompatable'),
                         'Rendering Incompatible')

    def test_no_trailing_whitespace_or_excessive_blank_lines(self):
        for lang in ['en', 'zh']:
            for p in (ROOT/'docs'/lang).glob('*.md'):
                fence = None
                blank = 0
                for line in p.read_text().splitlines():
                    self.assertEqual(line, line.rstrip(' \t'), str(p))
                    match = re.match(r'^\s*(`{3,}|~{3,})', line)
                    if match:
                        token = match.group(1)
                        if fence is None:
                            fence = token
                        elif token[0] == fence[0] and len(token) >= len(fence):
                            fence = None
                    if fence is not None:
                        continue
                    blank = blank + 1 if not line.strip() else 0
                    self.assertLessEqual(blank, 2, str(p))


if __name__ == '__main__':
    unittest.main()
