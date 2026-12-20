#!/usr/bin/env python3
"""Refresh official Fab AI metadata, then synchronize both gallery locales.

Usage:
  python tools/sync_scene_ai.py --refresh
  python tools/sync_scene_ai.py --input /path/to/official-responses.jsonl
  python tools/sync_scene_ai.py --check

Only exact source mappings are used. Network failures and absent fields stay unknown.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
MAPPINGS = ROOT / 'tools/scene_fab_sources.json'
SNAPSHOT = ROOT / 'docs/assets/scene-ai-audit.json'
BASE = 'https://www.fab.com/p/agents/listings/'
FAB_URL = re.compile(r'https://www\.fab\.com/listings/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}')
LABELS = {
    'en': {'aiUsage': 'GenAI', 'aiNoAI': 'GenAI: No', 'aiAllowed': 'GenAI: Yes', 'aiUnknown': 'GenAI: ?', 'aiOriginalAllowed': 'GenAI: Yes', 'aiOriginalSource': 'Self-developed by UnrealZoo; maintainer-confirmed permission', 'aiCandidateSource': 'Candidate Fab source (map association unverified)', 'aiChecked': 'Checked / confirmed', 'aiSource': 'Fab listing', 'aiDisclaimer': 'GenAI means generative AI: Yes = permitted flag; No = prohibited (NoAI); ? = unverified.'},
    'zh': {'aiUsage': 'GenAI', 'aiNoAI': 'GenAI: No', 'aiAllowed': 'GenAI: Yes', 'aiUnknown': 'GenAI: ?', 'aiOriginalAllowed': 'GenAI: Yes', 'aiOriginalSource': 'UnrealZoo 自主开发；维护者已确认允许使用', 'aiCandidateSource': '候选 Fab 来源（地图对应待确认）', 'aiChecked': '核查／确认日期', 'aiSource': 'Fab 商品页', 'aiDisclaimer': 'GenAI 指生成式 AI：Yes 为允许标记，No 为禁止（NoAI），? 为待核实。'}
}

def ai_record(mapping, records):
    url = mapping.get('fabUrl')
    result = {'status': 'unknown', 'isAiForbidden': None, 'checkedAt': None, 'fabUrl': url, 'evidenceEndpoint': None, 'reason': 'missing-source'}
    if (mapping.get('ownership') == 'original' and mapping.get('generativeAiAllowed') is True
            and mapping.get('confirmedAt') and mapping.get('permissionBasis')):
        result.update(status='ai-allowed', checkedAt=mapping['confirmedAt'], fabUrl=None,
                      reason='maintainer-confirmed-original', permissionBasis=mapping['permissionBasis'])
        return result
    if mapping.get('mappingStatus') == 'candidate':
        if url and not FAB_URL.fullmatch(url):
            raise ValueError('Invalid candidate Fab URL: ' + url)
        result['reason'] = 'candidate-source'
        return result
    if not url:
        return result
    if not FAB_URL.fullmatch(url):
        raise ValueError('Invalid canonical Fab source: ' + url)
    rec = records.get(url)
    if not rec:
        result['reason'] = 'not-queried'
        return result
    result.update(checkedAt=rec.get('checkedAt'), evidenceEndpoint=BASE + url.rsplit('/', 1)[1])
    data = rec.get('data') or {}
    flag = data.get('isAiForbidden')
    if rec.get('httpStatus') != 200:
        result['reason'] = 'http-' + str(rec.get('httpStatus') or 'error')
    elif data.get('uid') != url.rsplit('/', 1)[1]:
        result['reason'] = 'listing-id-mismatch'
    elif not isinstance(flag, bool):
        result['reason'] = 'missing-boolean-flag'
    elif not result['checkedAt']:
        result['reason'] = 'missing-check-date'
    else:
        result.update(status='noai' if flag else 'ai-allowed', isAiForbidden=flag, reason='official-api')
    return result

def update_table(text, by_name, lang):
    words = LABELS[lang]
    labels = {'noai': 'No', 'ai-allowed': 'Yes', 'unknown': '?'}
    result = []
    table = False
    for line in text.splitlines():
        if line.startswith('    | ') and re.match(r'    \| (Map|地图) \|', line):
            table = True
            cells = line.split('|')
            if len(cells) == 13:
                line = line.rstrip() + ' GenAI |'
            elif len(cells) == 14:
                cells[-2] = ' GenAI '
                line = '|'.join(cells)
        elif table and line.startswith('    |---'):
            if len(line.split('|')) == 13:
                line = line.rstrip() + '---|'
        elif table and line.startswith('    | ') and re.search(r'`([^`]+)`', line):
            name = re.search(r'`([^`]+)`', line).group(1)
            ai = by_name[name]
            original = ai.get('reason') == 'maintainer-confirmed-original'
            candidate = ai.get('reason') == 'candidate-source'
            label = labels[ai['status']]
            value = '[' + label + '](' + ai['fabUrl'] + ')' if ai.get('fabUrl') else label
            cells = line.split('|')
            if candidate and cells[10].strip() == '—':
                cells[10] = ' [' + words['aiCandidateSource'] + '](' + ai['fabUrl'] + ') '
            elif original:
                cells[10] = ' UnrealZoo (self-developed) ' if lang == 'en' else ' UnrealZoo（自研） '
            elif ai.get('fabUrl') and (cells[10].strip() == '—' or words['aiCandidateSource'] in cells[10]):
                link_label = 'Marketplace' if lang == 'en' else '市场链接'
                cells[10] = ' [' + link_label + '](' + ai['fabUrl'] + ') '
            if not candidate:
                cells[11] = cells[11].replace('Fab product example (candidate source)', 'Fab product example').replace('Fab 商品示例图（候选来源）', 'Fab 商品示例图')
            if len(cells) == 13:
                line = '|'.join(cells).rstrip() + ' ' + value + ' |'
            elif len(cells) == 14:
                cells[-2] = ' ' + value + ' '
                line = '|'.join(cells)
            else:
                raise ValueError('Unexpected gallery table width for ' + name)
        elif table and line and not line.startswith('    |'):
            table = False
        result.append(line)
    return '\n'.join(result) + ('\n' if text.endswith('\n') else '')

def update_summary(text, rows, lang):
    if lang == 'en':
        body = ('### GenAI\n\n'
                '**GenAI** means generative AI: **Yes** = permitted flag, **No** = prohibited (NoAI), **?** = unverified. '
                'Base-asset marks only; see the [Fab license](https://www.fab.com/eula) and '
                '[Epic Content License](https://www.unrealengine.com/eula/content).')
    else:
        body = ('### GenAI\n\n'
                '**GenAI** 指生成式 AI：**Yes** 为允许标记，**No** 为禁止（NoAI），**?** 为待核实。'
                '仅代表基础资产标记，具体以 [Fab 许可](https://www.fab.com/eula) 和 '
                '[Epic 内容许可](https://www.unrealengine.com/eula/content)为准。')
    block = '<!-- scene-ai-summary:start -->\n' + body + '\n<!-- scene-ai-summary:end -->\n\n'
    pattern = r'<!-- scene-ai-summary:start -->.*?<!-- scene-ai-summary:end -->\n*'
    if re.search(pattern, text, re.S):
        return re.sub(pattern, lambda _: block, text, flags=re.S)
    heading = '## Scene List' if lang == 'en' else '## 场景清单'
    if heading not in text:
        raise ValueError('Missing gallery table heading')
    return text.replace(heading, block + heading, 1)

def fetch_record(url):
    if not FAB_URL.fullmatch(url):
        raise ValueError('Invalid source URL: ' + url)
    endpoint = BASE + url.rsplit('/', 1)[1]
    record = {'fabUrl': url, 'endpoint': endpoint, 'checkedAt': datetime.now(timezone.utc).isoformat()}
    scratch = ROOT / '.cache'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='fab-api-', dir=scratch) as directory:
        body, headers = Path(directory) / 'body', Path(directory) / 'headers'
        for attempt in range(3):
            response = subprocess.run(['curl', '-sS', '--connect-timeout', '10', '--max-time', '40', '--proto', '=https', '-H', 'Accept: application/json', '-D', str(headers), '-o', str(body), '-w', '%{http_code}', endpoint], capture_output=True, text=True, timeout=50)
            if response.returncode:
                record.update(httpStatus=None, error={'reason': 'transport-error'})
                return record
            status = int(response.stdout.strip())
            if status == 429 and attempt < 2:
                retry = re.search(r'^retry-after:\s*(\d+)\s*$', headers.read_text(), re.I | re.M)
                delay = int(retry.group(1)) if retry else 2 ** (attempt + 2)
                if delay > 120:
                    raise RuntimeError('HTTP429; retry after ' + str(delay) + ' seconds')
                time.sleep(max(1, delay))
                continue
            if status == 429:
                raise RuntimeError('HTTP429 retry budget exhausted')
            record['httpStatus'] = status
            if status == 200:
                try:
                    record['data'] = json.loads(body.read_text())
                except ValueError:
                    record['error'] = {'reason': 'non-json-response'}
            else:
                record['error'] = {'reason': 'http-' + str(status)}
            return record
    raise RuntimeError('No API response')

def synchronize(records, check=False):
    mappings = json.loads(MAPPINGS.read_text())['scenes']
    outputs = {}
    catalogs = {}
    for lang in ('en', 'zh'):
        path = ROOT / ('docs/assets/scenes-' + lang + '.json')
        data = json.loads(path.read_text())
        data.update(LABELS[lang])
        for scene in data['scenes']:
            mapping = mappings.get(scene['name'], {})
            scene['ai'] = ai_record(mapping, records)
            if not scene.get('source') and mapping.get('sourceUrl'):
                scene['source'] = mapping['sourceUrl']
        catalogs[lang] = data
        outputs[path] = json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n'
        by_name = {s['name']: s['ai'] for s in data['scenes']}
        md = ROOT / ('docs/' + lang + '/scene-gallery.md')
        text = update_table(md.read_text(), by_name, lang)
        outputs[md] = update_summary(text, data['scenes'], lang)
    if [s['name'] for s in catalogs['en']['scenes']] != [s['name'] for s in catalogs['zh']['scenes']]:
        raise ValueError('Locale scene identities differ')
    en = catalogs['en']['scenes']
    compact = []
    for url, rec in sorted(records.items()):
        d = rec.get('data') or {}
        compact.append({'fabUrl': url, 'httpStatus': rec.get('httpStatus'), 'checkedAt': rec.get('checkedAt'), 'data': {k: d.get(k) for k in ('uid', 'title', 'isAiForbidden', 'isAiGenerated')}, 'licenses': [{'name': x.get('name'), 'group': x.get('group'), 'slug': x.get('slug')} for x in (d.get('licenses') or rec.get('licenses') or [])], 'seller': (d.get('user') or {}).get('sellerName') or rec.get('seller')})
    # Preserve compact records with the same schema needed for offline regeneration.
    snapshot = {'schemaVersion': 1, 'apiDocumentation': 'https://www.fab.com/llms.txt', 'catalogueRows': len(en), 'distinctSceneNames': len({s['name'] for s in en}), 'rowCounts': dict(Counter(s['ai']['status'] for s in en)), 'sceneCounts': dict(Counter(s['ai']['status'] for s in {s['name']: s for s in en}.values())), 'listings': compact}
    snapshot['originalAuthorizations'] = {name: {key: value for key, value in mapping.items()
                                               if key in ('ownership', 'generativeAiAllowed', 'confirmedAt', 'permissionBasis')}
                                          for name, mapping in mappings.items() if mapping.get('ownership') == 'original'}
    outputs[SNAPSHOT] = json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n'
    changed = [str(p.relative_to(ROOT)) for p, content in outputs.items() if not p.exists() or p.read_text() != content]
    if check:
        if changed:
            raise SystemExit('Gallery AI metadata out of sync: ' + ', '.join(changed))
    else:
        for path, content in outputs.items():
            if not path.exists() or path.read_text() != content:
                path.write_text(content)
    print(json.dumps({k: snapshot[k] for k in ('catalogueRows', 'distinctSceneNames', 'rowCounts', 'sceneCounts')}, indent=2))
    return snapshot

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--refresh', action='store_true')
    mode.add_argument('--input', type=Path, help='Saved official API JSONL responses')
    mode.add_argument('--check', action='store_true', help='Verify committed data offline without network or writes')
    args = parser.parse_args()
    if args.refresh:
        mappings = json.loads(MAPPINGS.read_text())['scenes']
        urls = sorted({m['fabUrl'] for m in mappings.values() if m.get('fabUrl')})
        records = {}
        checkpoint = ROOT / '.cache/scene-ai-refresh.jsonl'
        checkpoint.parent.mkdir(exist_ok=True)
        with checkpoint.open('w') as handle:
            for url in urls:
                record = fetch_record(url)
                records[url] = record
                handle.write(json.dumps(record) + '\n')
                handle.flush()
                print(url, record.get('httpStatus'), flush=True)
                time.sleep(1.2)
    elif args.input:
        rows = [json.loads(line) for line in args.input.read_text().splitlines() if line.strip()]
        records = {r['fabUrl']: r for r in rows}
        if len(rows) != len(records):
            raise ValueError('Duplicate listing evidence')
    else:
        records = {r['fabUrl']: r for r in json.loads(SNAPSHOT.read_text())['listings']}
    synchronize(records, check=args.check)

if __name__ == '__main__':
    main()
