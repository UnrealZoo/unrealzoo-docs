"""Exercise the actual gallery script in headless Chrome's real DOM.

Run: python -m unittest discover -s tests -p 'test_scene_gallery_ai.py' -v
Requires Chrome/Chromium (no npm packages or browser automation library).
"""
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from typing import Any
import unittest

ROOT = Path(__file__).resolve().parents[1]

CHECKS = r"""
(async function () {
  var passed = [];
  function check(ok, name) { if (!ok) throw new Error(name); passed.push(name); }
  function change(node, value, event) {
    node.value = value;
    node.dispatchEvent(new Event(event || 'change', { bubbles: true }));
  }
  try {
    await new Promise(function (resolve) { setTimeout(resolve, 50); });
    var root = document.getElementById('scene-gallery-app');
    var cards = function () { return root.querySelectorAll('.sg-card'); };
    var ai = root.querySelector('select[aria-label="' + fixture.labels.aiUsage + '"]');
    check(!!ai, 'AI filter is accessible and localized');
    check(Array.from(ai.options).map(function (o) { return o.value; }).join(',') === ',noai,ai-allowed,unknown', 'all three explicit states are filterable');
    check(!ai.options[2].textContent.includes('Fab'), 'allowed filter covers both Fab flags and self-developed permission');
    check(cards().length === 24, 'initial pagination remains 24');
    check(cards()[0].querySelector('.sg-ai-noai').textContent === fixture.labels.aiNoAI, 'visible localized NoAI badge');
    check(cards()[0].querySelector('.sg-ai-noai').classList.contains('sg-tag') && cards()[0].querySelector('.sg-ai-noai').closest('.sg-tags'), 'GenAI shares category chip class and row');
    check(cards()[1].querySelector('.sg-ai-ai-allowed').textContent === fixture.labels.aiAllowed, 'visible localized Yes badge');
    check(cards()[2].querySelector('.sg-ai-unknown').textContent === fixture.labels.aiUnknown, 'missing AI field defaults to Unknown');
    root.querySelector('.sg-more').click();
    check(cards().length === 30 && document.activeElement === cards()[24].querySelector('.sg-name'), 'show more retains keyboard focus and order');
    change(ai, 'noai');
    check(cards().length === 1 && cards()[0].textContent.includes('Scene 0'), 'NoAI filtering resets pagination');
    change(root.querySelector('select'), 'urban');
    check(cards().length === 0 && !!root.querySelector('.sg-empty'), 'AI combines with existing category filter');
    root.querySelector('.sg-btn').click();
    check(ai.value === '' && cards().length === 24, 'clear resets AI and other filters and page size');
    change(ai, 'ai-allowed');
    check(cards().length === 1 && cards()[0].textContent.includes('Scene 1'), 'Unknown is never treated as false/allowed');
    change(ai, 'unknown');
    check(cards().length === 24 && !root.querySelector('.sg-more').hidden, 'unknown includes absent, null, and unsupported states');
    root.querySelector('.sg-more').click();
    check(cards().length === 28, 'all unknown records preserved without deduplication');
    check(cards()[26].querySelector('.sg-name').textContent === cards()[27].querySelector('.sg-name').textContent, 'same-name records remain separate and ordered');
    root.querySelector('.sg-btn').click();
    var search = root.querySelector('input');
    payload.scenes[0].aliases = ['Former_scene_name', '<img src=x onerror=alert(1)>'];
    change(search, 'Former_scene_name', 'input');
    check(cards().length === 1 && cards()[0].querySelector('.sg-name').textContent === 'Scene 0', 'old names find one canonical map rather than duplicate cards');
    cards()[0].querySelector('.sg-name').click();
    check(document.querySelector('.sg-modal').textContent.includes('Former_scene_name') && document.querySelector('.sg-modal').textContent.includes('<img src=x onerror=alert(1)>') && !document.querySelector('.sg-modal img[src="x"]'), 'aliases remain visible as text without HTML injection');
    document.querySelector('.sg-modal-close').click();
    root.querySelector('.sg-btn').click();
    change(search, fixture.labels.aiNoAI, 'input');
    check(cards().length === 1 && !!cards()[0].querySelector('.sg-ai-noai'), 'search finds localized AI status');
    change(search, 'ai-allowed', 'input');
    check(cards().length === 1 && !!cards()[0].querySelector('.sg-ai-ai-allowed'), 'search finds raw AI status');
    root.querySelector('.sg-btn').click();
    var trigger = cards()[0].querySelector('.sg-name');
    trigger.focus(); trigger.click();
    var modal = document.querySelector('.sg-modal');
    check(modal.classList.contains('open') && document.activeElement === modal.querySelector('.sg-modal-close'), 'detail dialog opens and focuses close');
    check(modal.querySelector('.sg-ai-detail').textContent.includes(fixture.labels.aiNoAI), 'modal includes AI status');
    check(modal.querySelector('time').dateTime === '2026-12-20T01:02:03Z', 'checked date preserves exact machine-readable timestamp');
    check(modal.querySelector('time').textContent === '2026-12-20' && modal.querySelector('time').title === '2026-12-20T01:02:03Z', 'checked date is compact with full timestamp on hover');
    check(modal.querySelector('.sg-ai-source').href === fixture.scenes[0].ai.fabUrl && modal.querySelector('.sg-ai-source').rel.includes('noopener'), 'official Fab source link is safe and exact');
    check(modal.querySelector('.sg-ai-disclaimer').textContent.startsWith(fixture.labels.aiDisclaimer) && modal.querySelector('.sg-ai-disclaimer a').href === 'https://www.fab.com/eula', 'concise localized legend links to original license');
    check(modal.querySelector('iframe').getAttribute('src') === null, 'video iframe remains lazy');
    var details = modal.querySelector('details'); details.open = true;
    details.dispatchEvent(new Event('toggle'));
    check(modal.querySelector('iframe').getAttribute('src') === fixture.scenes[0].videoEmbed, 'video source loads only on expansion');
    var source = modal.querySelector('.sg-ai-source');
    source.focus();
    // The original final table link must still wrap back to close on Tab.
    var links = modal.querySelectorAll('a'); links[links.length - 1].focus();
    var tab = new KeyboardEvent('keydown', {key: 'Tab', bubbles: true, cancelable: true});
    document.dispatchEvent(tab);
    check(tab.defaultPrevented && document.activeElement === modal.querySelector('.sg-modal-close'), 'dialog keyboard focus trap retained');
    document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true, cancelable: true}));
    check(!modal.classList.contains('open') && document.activeElement === trigger && !modal.querySelector('iframe'), 'Escape restores focus and unloads media');
    cards()[2].querySelector('.sg-name').click();
    check(modal.querySelector('.sg-ai-detail').textContent.includes(fixture.labels.aiUnknown) && !modal.querySelector('time') && !modal.querySelector('.sg-ai-source'), 'missing metadata shows Unknown without invented date/source');
    modal.querySelector('.sg-modal-close').click();
    cards()[3].querySelector('.sg-name').click();
    check(!modal.querySelector('.sg-ai-source'), 'non-Fab AI source is not linked');
    modal.querySelector('.sg-modal-close').click();
    payload.scenes[1].ai = {status: 'ai-allowed', isAiForbidden: null, reason: 'maintainer-confirmed-original', checkedAt: '2026-12-20', fabUrl: null};
    root.querySelector('.sg-btn').click();
    check(cards()[1].querySelector('.sg-ai-badge').textContent === 'GenAI: Yes' && cards()[1].querySelector('.sg-ai-badge').title.toLowerCase().includes(fixture.lang === 'zh' ? '自研' : 'self-developed'), 'self-developed permission uses compact badge with tooltip provenance');
    cards()[1].querySelector('.sg-name').click();
    check(!modal.querySelector('.sg-ai-source') && modal.querySelector('.sg-ai-detail').textContent.includes(fixture.lang === 'zh' ? '维护者' : 'maintainer'), 'self-developed permission shows maintainer basis without invented Fab source');
    modal.querySelector('.sg-modal-close').click();
    payload.scenes[3].ai = {status: 'unknown', isAiForbidden: null, reason: 'candidate-source', fabUrl: fixture.scenes[0].ai.fabUrl};
    payload.scenes[3].source = fixture.scenes[0].ai.fabUrl;
    root.querySelector('.sg-btn').click();
    check(cards()[3].querySelector('.sg-link').textContent.includes(fixture.lang === 'zh' ? '候选' : 'Candidate'), 'candidate card source is explicitly qualified');
    cards()[3].querySelector('.sg-name').click();
    check(modal.querySelector('.sg-ai-source').textContent.includes(fixture.lang === 'zh' ? '候选' : 'Candidate') && modal.querySelector('.sg-ai-unknown'), 'candidate source remains unverified');
    modal.querySelector('.sg-modal-close').click();
    payload.scenes[3].img = 'fab-example.jpg';
    payload.scenes[3].preview = {kind: 'fab-example', fabUrl: fixture.scenes[0].ai.fabUrl, seller: 'Example seller', candidate: true};
    root.querySelector('.sg-btn').click();
    var previewSource = cards()[3].querySelector('.sg-preview-source');
    check(!previewSource && !!cards()[3].querySelector('.sg-thumb'), 'preview images show normally without provenance badges');
    check(!cards()[3].textContent.includes('Example seller'), 'image-source metadata is not repeated on cards');
    cards()[3].querySelector('.sg-name').click();
    check(!modal.querySelector('.sg-preview-source') && !modal.querySelector('.sg-preview-notice') && !!modal.querySelector('.sg-modal-img'), 'detail images have no extra provenance label or notice');
    modal.querySelector('.sg-modal-close').click();
    payload.scenes[3].preview = {kind: 'project-example', sourceUrl: 'https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/doc/figs/UE4_ExampleScene/track_train.png', seller: 'UnrealZoo'};
    root.querySelector('.sg-btn').click();
    check(!cards()[3].querySelector('.sg-preview-source') && !!cards()[3].querySelector('.sg-thumb'), 'project images use the same clean card presentation');
    cards()[3].querySelector('.sg-name').click();
    check(!modal.querySelector('.sg-preview-notice') && !!modal.querySelector('.sg-modal-img'), 'project images use the same clean detail presentation');
    modal.querySelector('.sg-modal-close').click();
    var publishedImage = 'https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/1234567890123456789012345678901234567890/docs/en/assets/scenes/fab-example.jpg';
    payload.scenes[3].preview.publishedImageUrl = publishedImage;
    root.querySelector('.sg-btn').click();
    check(cards()[3].querySelector('.sg-thumb').src === publishedImage, 'pinned repository image is used without duplicating Pages assets');
    cards()[3].querySelector('.sg-name').click();
    check(modal.querySelector('.sg-modal-img').src === publishedImage, 'detail image uses the same immutable source');
    modal.querySelector('.sg-modal-close').click();
    payload.scenes[3].preview.publishedImageUrl = 'https://example.org/untrusted.jpg';
    root.querySelector('.sg-btn').click();
    check(cards()[3].querySelector('.sg-thumb').src !== 'https://example.org/untrusted.jpg', 'untrusted image override is ignored');
    document.getElementById('result').textContent = JSON.stringify({passed: passed});
  } catch (e) {
    document.getElementById('result').textContent = JSON.stringify({passed: passed, error: e.message});
  }
})();
"""


class SceneGalleryAITests(unittest.TestCase):
    def run_gallery(self, lang, fallback=False):
        chrome = next((shutil.which(x) for x in ['google-chrome', 'chromium', 'chromium-browser'] if shutil.which(x)), None)
        if not chrome:
            self.skipTest('Chrome/Chromium required for real-DOM regression tests')
        labels = ({'aiUsage': 'GenAI', 'aiNoAI': 'GenAI: No', 'aiAllowed': 'GenAI: Yes', 'aiUnknown': 'GenAI: ?', 'aiChecked': '核查日期', 'aiSource': 'Fab来源', 'aiDisclaimer': 'GenAI 指生成式 AI：Yes 为允许标记，No 为禁止（NoAI），? 为待核实。'} if lang == 'zh' else {'aiUsage': 'GenAI', 'aiNoAI': 'GenAI: No', 'aiAllowed': 'GenAI: Yes', 'aiUnknown': 'GenAI: ?', 'aiChecked': 'Checked', 'aiSource': 'Fab source', 'aiDisclaimer': 'GenAI means generative AI: Yes = permitted flag; No = prohibited (NoAI); ? = unverified.'})
        scenes: list[dict[str, Any]] = [dict(name='Scene ' + str(i), cats=['forest' if i == 0 else 'urban'], scale=['small'], style=['realistic'], tasks=['navigation'], ue='5.4') for i in range(30)]
        scenes[0].update(ai=dict(status='noai', isAiForbidden=True, checkedAt='2026-12-20T01:02:03Z', fabUrl='https://www.fab.com/listings/12345678-1234-1234-1234-123456789abc'), videoEmbed='https://example.org/embed')
        scenes[1]['ai'] = dict(status='ai-allowed', isAiForbidden=False, checkedAt=None, fabUrl=None)
        scenes[3]['ai'] = dict(status='unknown', isAiForbidden=None, checkedAt=None, fabUrl='javascript:alert(1)')
        scenes[4]['ai'] = dict(status='unexpected', isAiForbidden=False)
        scenes[5]['ai'] = None
        scenes[29]['name'] = scenes[28]['name']
        fixture = dict(lang=lang, labels=labels, scenes=scenes)
        script = (ROOT / 'docs/assets/scene-gallery.js').read_text()
        css = (ROOT / 'docs/assets/scene-gallery.css').read_text()
        payload = dict(fixture, labels={}) if fallback else fixture
        page = '<!doctype html><style>' + css + '</style><div id="scene-gallery-app" data-data="fixture.json"></div><pre id="result"></pre><script>var fixture=' + json.dumps(fixture) + ';var payload=' + json.dumps(payload) + ';window.fetch=function(){return Promise.resolve({ok:true,json:function(){return Promise.resolve(payload);}})};</script><script>' + script + '</script><script>' + CHECKS + '</script>'
        with tempfile.TemporaryDirectory(prefix='gallery-ai-', dir=os.environ.get('TMPDIR')) as temp:
            path = Path(temp) / 'test.html'
            path.write_text(page)
            proc = subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage', '--no-first-run', '--user-data-dir=' + temp + '/profile', '--virtual-time-budget=3000', '--dump-dom', path.as_uri()], text=True, capture_output=True, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        match = re.search(r'<pre id="result">(.*?)</pre>', proc.stdout, re.S)
        self.assertIsNotNone(match, proc.stdout)
        assert match is not None
        result = json.loads(html.unescape(match.group(1)))
        self.assertNotIn('error', result, result)
        print('\n' + lang + (' fallback' if fallback else '') + ': ' + str(len(result['passed'])) + ' real-DOM checks passed')

    def test_english_gallery_ai(self):
        self.run_gallery('en')

    def test_chinese_gallery_ai(self):
        self.run_gallery('zh')

    def test_english_fallback_labels(self):
        self.run_gallery('en', fallback=True)

    def test_chinese_fallback_labels(self):
        self.run_gallery('zh', fallback=True)


if __name__ == '__main__':
    unittest.main()
