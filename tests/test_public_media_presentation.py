"""Public media stays content-focused, grouped and geometrically reserved."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicMediaPresentationTests(unittest.TestCase):
    def test_no_layout_or_encoding_process_notes_in_public_guides(self):
        forbidden = [
            '同类示例在电脑端每行四个', 'GIF 统一缩放为',
            'Each category shows four GIFs per row',
            'GIF previews are uniformly resized to',
            'Original GIFs are embedded without frame truncation',
            '保留原始 GIF，不截断动画帧',
        ]
        for lang in ['en', 'zh']:
            for path in (ROOT / 'docs' / lang).glob('*.md'):
                text = path.read_text()
                for phrase in forbidden:
                    self.assertNotIn(phrase, text, str(path))

    def test_grouped_legacy_media_preserves_all_video_sources(self):
        for lang in ['en', 'zh']:
            for name, count in [('human-demonstration', 5), ('vlm-agent', 7),
                                ('unrealcv', 8), ('playable-entities', 8)]:
                text = (ROOT / f'docs/{lang}/{name}.md').read_text()
                videos = re.findall(r'<video\b[^>]*>', text)
                self.assertEqual(len(videos), count, (lang, name))
                self.assertIn('uz-media-', text, (lang, name))
                for video in videos:
                    self.assertRegex(video, r'\bwidth="\d+"')
                    self.assertRegex(video, r'\bheight="\d+"')
                    self.assertIn('controls', video)
                    self.assertNotIn('autoplay', video)

    def test_localized_figures_and_single_frame_poster(self):
        from PIL import Image
        for path in (ROOT / 'docs/zh').glob('*.md'):
            for figure in re.findall(r'<figure class="uz-doc-figure[^\"]*">.*?</figure>', path.read_text(), re.S):
                self.assertIn('src="../assets/', figure, str(path))
        for lang in ['en', 'zh']:
            source = (ROOT / f'docs/{lang}/vlm-agent.md').read_text()
            self.assertIn('media-posters/gpt-navigation-failure.jpg', source)
            self.assertNotRegex(source, r'poster="[^"]*gpt_nav_failure_2\.png"')
        with Image.open(ROOT / 'docs/assets/media-posters/gpt-navigation-failure.jpg') as image:
            self.assertEqual(image.size, (640, 360))

    def test_related_feature_blocks_have_explicit_groups(self):
        for lang in ['en', 'zh']:
            for page, groups in [('mujoco', ['parkour']),
                                 ('perception-and-customization', ['camera', 'drone'])]:
                source = (ROOT / f'docs/{lang}/{page}.md').read_text()
                for group in groups:
                    match = re.search(r'<!-- feature-media:' + group + r' -->(.*?)<!-- /feature-media:' + group + r' -->', source, re.S)
                    assert match is not None
                    self.assertIn('uz-media-grid', match.group(1), (lang, page, group))
            mcp = (ROOT / f'docs/{lang}/runtime-mcp.md').read_text()
            self.assertEqual(mcp.count('class="uz-demo-grid"'), 4)
            self.assertEqual(mcp.count('<img '), 34)


if __name__ == '__main__':
    unittest.main()
