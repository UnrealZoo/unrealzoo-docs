import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('check_site', Path(__file__).resolve().parents[1] / 'tools/check_site.py')
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)


class SiteChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec.loader.exec_module(checker)

    def check(self, markup, other='<h1>Other</h1>'):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'index.html').write_text(markup)
            (root / 'other').mkdir()
            (root / 'other/index.html').write_text(other)
            return checker.check_site(root)

    def test_empty_site_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(any('no HTML pages' in e for e in checker.check_site(Path(tmp))['errors']))

    def test_resolves_relative_and_deployment_prefix(self):
        self.assertEqual([], self.check('<h1>Home</h1><a href="/doc/other/#hello">Other</a>', '<h1 id="hello">Other</h1>')['errors'])

    def test_detects_broken_page(self):
        self.assertTrue(any('missing file' in e for e in self.check('<h1>Home</h1><a href="missing/">Oops</a>')['errors']))

    def test_detects_missing_anchor(self):
        self.assertTrue(any('missing anchor' in e for e in self.check('<h1>Home</h1><a href="other/#absent">Oops</a>', '<h1>Other</h1>')['errors']))

    def test_requires_single_main_heading(self):
        self.assertTrue(any('h1 count' in e for e in self.check('<h1>A</h1><h1>B</h1>')['errors']))

    def test_ignores_external_links(self):
        result = self.check('<h1>Home</h1><a href="https://example.org/nope#missing">External</a>')
        self.assertEqual([], result['errors'])

    def test_reports_broken_media_and_duplicate_ids(self):
        result = self.check('<h1 id="x">Home</h1><p id="x">duplicate</p><img src="missing.png">')
        self.assertTrue(any('missing file' in e for e in result['errors']))
        self.assertTrue(any('duplicate id' in e for e in result['errors']))


if __name__ == '__main__':
    unittest.main()
