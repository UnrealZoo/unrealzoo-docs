"""Offline regression tests; run python -m unittest discover -s tools -p 'notion*_test.py'."""
import unittest
import notion_audit as n

class AuditTests(unittest.TestCase):
    def test_nested_record(self):
        self.assertEqual(n.unwrap({'value': {'value': {'id': 'x'}}}), {'id': 'x'})
    def test_signed_url(self):
        self.assertEqual(n.safe_url('https://a.s3.amazonaws.com/a.png?X-Amz-Signature=secret'), 'https://a.s3.amazonaws.com/a.png')
    def test_rich_links(self):
        self.assertEqual(n.rich([['Download', [['a', 'https://example.com/download']]]]), '[Download](https://example.com/download)')
    def test_units_include_table_and_code(self):
        units = n.units({'type':'table_row','properties': {'a':[['Cell 1']], 'b':[['Cell 2']]}})
        self.assertEqual([u['value'] for u in units], ['Cell 1','Cell 2'])
    def test_link_resolution(self):
        pid = 'beecf355-e71a-49c6-a846-7d5e6decef6a'
        self.assertEqual(n.archive_href('/'+pid.replace('-','')+'?pvs=25', {pid: {}}),pid+'.md')
        self.assertEqual(n.archive_href('/missing?pvs=25', {}),n.BASE+'missing?pvs=25')
    def test_bracket_link_label(self):
        self.assertEqual(n.norm(n.rich([['[Linux]', [['a','https://example.com']]]])),n.norm('[Linux]'))
    def test_line_breaks(self):
        self.assertEqual(n.norm('first<br>second'),n.norm('first\nsecond'))
    def test_bookmark_link_unit(self):
        self.assertEqual(n.units({'type':'bookmark','properties':{'link':[['https://example.com']]}})[0]['kind'],'link')
    def test_video_markup_uses_built_archive_paths(self):
        text=n.video_markup('assets/web-video/clip.mp4',640,480,'assets/posters/clip.jpg',loop=True)
        self.assertIn('src="../assets/web-video/clip.mp4"',text)
        self.assertIn('poster="../assets/posters/clip.jpg"',text)
        self.assertIn('width="640" height="480"',text)
        self.assertIn('preload="none"',text)

    def test_video_markup_for_shared_assets(self):
        text=n.video_markup('../assets/clip.mp4',640,480)
        self.assertIn('src="../../assets/clip.mp4"',text)
        localized=n.localize_archive_video(text)
        self.assertIn('src="../../../assets/clip.mp4"',localized)

    def test_localized_archive_posters_and_video(self):
        text=n.video_markup('assets/web-video/clip.mp4',640,480,'assets/posters/clip.jpg')
        localized=n.localize_archive_video(text)
        self.assertIn('src="../../../notion/assets/web-video/clip.mp4"',localized)
        self.assertIn('poster="../../../notion/assets/posters/clip.jpg"',localized)

    def test_normalize(self):
        self.assertEqual(n.norm('**Hello**, world!'), n.norm('Hello world'))

if __name__ == '__main__': unittest.main()
