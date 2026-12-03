#!/usr/bin/env python3
"""Validate built local links, fragments, assets, and article headings.

External links are deliberately not fetched: offline builds must be reproducible.
Root-relative URLs support the production /doc/ prefix. Run after mkdocs build.
"""
import argparse
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.refs = []
        self.h1 = 0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'h1':
            self.h1 += 1
        for key in ('href', 'src', 'poster'):
            if attrs.get(key):
                self.refs.append(attrs[key])


def check_site(site):
    site = Path(site).resolve()
    pages = {p.resolve(): Page(p.read_text(encoding='utf-8')) for p in site.rglob('*.html')}
    errors = []
    if not pages:
        errors.append('site: no HTML pages found; build output is empty or incomplete')
    checked = 0
    for path, page in sorted(pages.items()):
        source = str(path.relative_to(site))
        # Search/offline/error pages need not contain a documentation article.
        if source not in ('404.html',) and not source.endswith('search.html') and page.h1 != 1:
            errors.append(f'{source}: h1 count {page.h1}, expected 1')
        for ident, count in Counter(page.ids).items():
            if count > 1:
                errors.append(f'{source}: duplicate id {ident!r}')
        for ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            decoded = unquote(url.path)
            if not decoded:
                target = path
            elif decoded.startswith('/'):
                relative = decoded.lstrip('/')
                if relative.startswith('doc/'):
                    relative = relative[4:]
                target = (site / relative).resolve()
            else:
                target = (path.parent / decoded).resolve()
            if target.is_dir():
                target = target / 'index.html'
            checked += 1
            if not target.is_file():
                errors.append(f'{source}: missing file {ref}')
            elif url.fragment and target in pages:
                fragment = unquote(url.fragment)
                if fragment not in pages[target].ids:
                    errors.append(f'{source}: missing anchor {ref}')
    return {'pages': len(pages), 'references_checked': checked, 'errors': sorted(set(errors))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=Path(__file__).resolve().parents[1] / 'site')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    if not args.site.is_dir():
        parser.error('Site directory not found; run mkdocs build first')
    report = check_site(args.site)
    result = json.dumps(report, ensure_ascii=False, indent=2)
    print(result)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(result + '\n', encoding='utf-8')
    return 1 if report['errors'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
