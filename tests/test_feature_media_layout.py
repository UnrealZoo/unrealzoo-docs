"""Reserve feature-demo space before lazy images supply intrinsic dimensions."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def declarations(selector):
    css = (ROOT / 'docs/assets/feature-demos.css').read_text()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    match = re.search(re.escape(selector) + r'\s*\{([^}]+)\}', css)
    if not match:
        return {}
    return dict((key.strip(), value.strip()) for key, value in
                (item.split(':', 1) for item in match.group(1).split(';') if ':' in item))


class FeatureMediaLayoutTests(unittest.TestCase):
    def test_standalone_figure_has_width_before_image_load(self):
        style = declarations('.md-typeset .uz-demo')
        self.assertEqual(style.get('width'), '100%')
        self.assertEqual(style.get('max-width'), '720px')
        self.assertEqual(style.get('margin'), '1.2rem auto')

    def test_grid_figure_fills_its_own_track(self):
        style = declarations('.md-typeset .uz-demo-grid .uz-demo')
        self.assertEqual(style.get('max-width'), 'none')
        self.assertEqual(style.get('margin'), '0')
        self.assertEqual(style.get('min-width'), '0')

    def test_image_border_is_inside_reserved_width(self):
        style = declarations('.md-typeset .uz-demo img')
        self.assertEqual(style.get('box-sizing'), 'border-box')
        self.assertEqual(style.get('width'), '100%')
        self.assertEqual(style.get('height'), 'auto')


if __name__ == '__main__':
    unittest.main()
