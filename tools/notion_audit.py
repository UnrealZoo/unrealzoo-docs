#!/usr/bin/env python3
"""Public Notion snapshot + conservative block-unit audit and lossless-text archive.
Raw responses stay outside the repo. Never needs credentials; optional bounded image restoration.
Run from repository root: .venv/bin/python tools/notion_audit.py --snapshot PATH
Use --offline to rebuild from saved snapshots without network access.
"""
import argparse
import collections
import hashlib
import html
import json
import pathlib
import re
import time
import urllib.parse

ROOT = 'dd4d1f7a-48e3-4d09-a4a6-616ab21ed713'
BASE = 'https://unrealzoo.notion.site/'
PAGE_TYPES = {'page', 'collection_view_page'}
MEDIA_TYPES = {'image', 'video', 'audio', 'file', 'pdf', 'embed', 'bookmark'}

def video_markup(href, width, height, poster=None, loop=False):
    """Markdown resolves from source; raw media resolves from built archive URL."""
    raw = '../' + href
    attributes = ' controls playsinline preload="none"'
    if loop:
        attributes += ' loop muted'
    if width and height:
        attributes += f' width="{int(width)}" height="{int(height)}"'
    if poster:
        attributes += ' poster="' + html.escape('../' + poster, quote=True) + '"'
    return '[Open playback video](' + href + ')\n\n<video' + attributes + ' src="' + html.escape(raw, quote=True) + '"></video>\n'


def localize_archive_video(text):
    # Translate both src and poster; archive media stays in the default locale.
    return text.replace('="../../assets/', '="../../../assets/').replace('="../assets/', '="../../../notion/assets/')


def unwrap(entry):
    while isinstance(entry, dict) and 'value' in entry:
        entry = entry['value']
    return entry

def safe_url(url: str) -> str:
    parts = urllib.parse.urlsplit(url)
    if any(x in parts.query.lower() for x in ('x-amz-', 'signature=', 'token=')):
        return urllib.parse.urlunsplit(parts._replace(query='', fragment=''))
    return url

def plain(items):
    return ''.join(str(x[0]) for x in items if isinstance(x, list) and x)

def rich(items):
    out = []
    for item in items:
        if not isinstance(item, list) or not item:
            continue
        text = str(item[0])
        for mark in item[1] if len(item) > 1 else []:
            if mark[0] == 'a' and len(mark) > 1:
                text = '[' + text.replace('[', r'\[').replace(']', r'\]') + '](' + safe_url(mark[1]) + ')'
            elif mark[0] == 'c':
                text = '`' + text + '`'
            elif mark[0] == 'b':
                text = '**' + text + '**'
        out.append(text)
    return ''.join(out)

def norm(text):
    text = re.sub(r'<br\s*/?>', '\n', text, flags=re.I)
    text = re.sub(r'\[((?:\\.|[^\]])*)\]\([^)]*\)', r'\1', text)
    return re.sub(r'[^\w]+', '', text).casefold()

def units(block):
    result = []
    for key, items in block.get('properties', {}).items():
        if key in {'size', 'language'}:
            continue
        value = plain(items)
        if value:
            kind = 'media' if key == 'source' and block.get('type') in MEDIA_TYPES else ('link' if key in {'source','link'} else ('code' if block.get('type') == 'code' else 'text'))
            result.append({'kind': kind, 'property': key, 'value': safe_url(value) if kind in {'link','media'} else value})
        for item in items:
            for mark in item[1] if len(item) > 1 else []:
                if mark[0] == 'a' and len(mark) > 1:
                    result.append({'kind':'link', 'property':key, 'value':safe_url(mark[1])})
    return result

def archive_href(href, pages):
    if not href.startswith('/'):
        return href
    token = urllib.parse.urlsplit(href).path.strip('/')
    target = next((p for p in pages if p.replace('-','') == token.replace('-','')),None)
    return target + '.md' if target else BASE.rstrip('/') + href

def crawl(snapshot, offline=False):
    import requests
    snapshot.mkdir(parents=True, exist_ok=True)
    queue = collections.deque([ROOT])
    seen = set()
    blocks = {}
    pages = {}
    failures = []
    collections_found = {}
    schemas = {}
    session = requests.Session()
    def query_collection(block, record_map):
        cid = block.get('collection_id')
        vids = block.get('view_ids', [])
        if not cid or not vids or cid in collections_found:
            return
        vid = vids[0]
        path = snapshot / ('collection-' + cid + '.json')
        try:
            if path.exists():
                data = json.loads(path.read_text())
            elif offline:
                raise RuntimeError('Missing collection snapshot')
            else:
                payload = {'collectionId':cid, 'collectionViewId':vid, 'loader':{'type':'reducer', 'reducers':{'collection_group_results':{'type':'results','limit':10000}}, 'searchQuery':'','userTimeZone':'UTC'},'query':{}}
                response = session.post(BASE+'api/v3/queryCollection',json=payload,timeout=90)
                response.raise_for_status()
                data = response.json()
                path.write_text(json.dumps(data))
            result = data['result']['reducerResults']['collection_group_results']
            ids = result['blockIds']
            if result.get('hasMore') or len(ids) >= 10000:
                failures.append({'collection_id':cid,'error':'Collection result truncated; pagination unresolved'})
            collections_found[cid] = {'ids':ids,'count':len(ids),'has_more':bool(result.get('hasMore',False))}
            queue.extend(ids)
            blocks.update({k:unwrap(v) for k,v in data.get('recordMap',{}).get('block',{}).items()})
            for k,v in {**record_map.get('collection',{}),**data.get('recordMap',{}).get('collection',{})}.items():
                schemas[k] = unwrap(v).get('schema',{})
            block.setdefault('content', []).extend(ids)
        except Exception as exc:
            failures.append({'collection_id':cid,'error':str(exc)})
    while queue:
        pid = queue.popleft()
        if pid in seen:
            continue
        seen.add(pid)
        cursor = {'stack': []}
        count = 0
        chunks = 0
        while True:
            path = snapshot / f'{pid}-{count}.json'
            try:
                if path.exists():
                    data = json.loads(path.read_text())
                elif offline:
                    raise RuntimeError('Snapshot missing: ' + str(path))
                else:
                    for attempt in range(4):
                        response = session.post(BASE + 'api/v3/loadPageChunk', json={'pageId':pid, 'limit':100, 'cursor':cursor, 'chunkNumber':count, 'verticalColumns':False}, timeout=90)
                        if response.ok:
                            break
                        time.sleep(2 ** attempt)
                    response.raise_for_status()
                    data = response.json()
                    path.write_text(json.dumps(data))
                found = {bid:unwrap(v) for bid,v in data.get('recordMap',{}).get('block',{}).items()}
                blocks.update(found)
                for block in found.values():
                    if block.get('type') in {'collection_view','collection_view_page'} and (block.get('id') == pid or block.get('parent_id') == pid):
                        query_collection(block, data.get('recordMap',{}))
                chunks += 1
                cursor = data.get('cursor', {'stack':[]})
                if not cursor.get('stack'):
                    break
                count += 1
                if count > 1000:
                    raise RuntimeError('Pagination limit exceeded')
            except Exception as exc:
                failures.append({'page_id':pid, 'chunk':count, 'error':str(exc)})
                break
        if pid not in blocks:
            continue
        pages[pid] = {'chunks':chunks}
        # Traverse only descendants, never unrelated parent/sibling records.
        todo = [pid]
        walked = set()
        while todo:
            bid = todo.pop()
            if bid in walked:
                continue
            walked.add(bid)
            block = blocks.get(bid,{})
            if bid != pid and block.get('type') in PAGE_TYPES:
                queue.append(bid)
                continue
            todo.extend(block.get('content',[]))
            fmt = block.get('format',{})
            pointer = fmt.get('transclusion_reference_pointer',{})
            if pointer.get('id'):
                todo.append(pointer['id'])
                if pointer['id'] not in blocks:
                    queue.append(pointer['id'])
            target = fmt.get('alias_pointer',{}).get('id')
            if target:
                queue.append(target)
        print('Fetched',pid,plain(blocks[pid].get('properties',{}).get('title',[])), 'chunks',chunks, flush=True)
    # loadPageChunk omits collapsed toggle descendants even with an empty cursor.
    # Fetch each unresolved reachable block explicitly, without mistaking it for a page.
    from concurrent.futures import ThreadPoolExecutor
    attempted = set()
    def fetch_block(bid):
        merged = {}
        cursor = {'stack':[]}
        for chunk in range(1000):
            path = snapshot / f'block-{bid}-{chunk}.json'
            if path.exists():
                data = json.loads(path.read_text())
            elif offline:
                return bid, {}, 'Missing block snapshot'
            else:
                response = requests.post(BASE+'api/v3/loadPageChunk',json={'pageId':bid,'limit':100,'cursor':cursor,'chunkNumber':chunk,'verticalColumns':False},timeout=90)
                response.raise_for_status()
                data = response.json()
                path.write_text(json.dumps(data))
            merged.update({k:unwrap(v) for k,v in data.get('recordMap',{}).get('block',{}).items()})
            cursor = data.get('cursor',{'stack':[]})
            if not cursor.get('stack'):
                return bid, merged, None
        return bid, merged, 'Pagination exceeded'
    while True:
        reachable = set()
        pending = list(pages)
        missing = set()
        while pending:
            bid = pending.pop()
            if bid in reachable:
                continue
            reachable.add(bid)
            block = blocks.get(bid)
            if block is None:
                missing.add(bid)
                continue
            pending.extend(block.get('content',[]))
            ptr = block.get('format',{}).get('transclusion_reference_pointer',{}).get('id')
            if ptr:
                pending.append(ptr)
        wanted = sorted(missing-attempted)
        if not wanted:
            break
        attempted.update(wanted)
        print('Resolving collapsed descendants:',len(wanted),flush=True)
        with ThreadPoolExecutor(max_workers=8) as pool:
            for bid, found, error in pool.map(fetch_block,wanted):
                blocks.update(found)
                if error:
                    failures.append({'block_id':bid,'error':error})
    for block in blocks.values():
        cid = block.get('collection_id')
        if cid in collections_found:
            block['content'] = list(dict.fromkeys(block.get('content',[]) + collections_found[cid]['ids']))
    return blocks, pages, failures, collections_found, schemas

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', type=pathlib.Path, required=True)
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--restore-images', action='store_true',help='Restore missing images through public Notion image proxy; max 16 MiB/image, 200 MiB per run')
    parser.add_argument('--restore-small-videos', action='store_true',help='Restore uploaded videos with source-declared size at most 32 MiB; never download external embeds')
    args = parser.parse_args()
    blocks, pages, failures, collection_results, schemas = crawl(args.snapshot,args.offline)
    repo = pathlib.Path(__file__).resolve().parents[1]
    docs = repo/'docs'
    existing = {str(p.relative_to(repo)):p.read_text() for p in docs.rglob('*.md') if not any(s.startswith('notion') for s in p.parts)}
    normalized = {p:norm(t) for p,t in existing.items()}

    archive_dir = docs/'en'/'notion'
    archive_dir.mkdir(parents=True, exist_ok=True)
    assets = collections.defaultdict(list)
    for asset in (docs/'en'/'assets').rglob('*'):
        if asset.is_file():
            assets[asset.name].append(asset)
    media_names = {}
    for page in json.loads((repo/'tools'/'media-spec.json').read_text())['pages']:
        for medium in page['media']:
            media_names[(page['page_id'],medium['name'])] = medium.get('out',medium['name'])
    media_inventory = []
    source_identities = collections.defaultdict(set)
    for block in blocks.values():
        src = safe_url(plain(block.get('properties',{}).get('source',[])))
        if src:
            name = urllib.parse.unquote(urllib.parse.urlsplit(src).path.split('/')[-1]) if not src.startswith('attachment:') else src.split(':')[-1]
            source_identities[name].add(src)
    restored_dir = archive_dir/'assets'
    restored_dir.mkdir(exist_ok=True)
    # Playback derivatives are deliberately outside the UUID.* restoration glob.
    derivative_manifest = repo/'reports'/'gif-video-optimization.json'
    derivatives = {}
    if derivative_manifest.exists():
        for item in json.loads(derivative_manifest.read_text()).get('items', []):
            if item.get('status') == 'verified':
                path = repo/item['derivative']['path']
                if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != item['derivative']['sha256']:
                    raise ValueError('Missing or changed GIF derivative: '+item['block_id'])
                derivatives[item['block_id']] = item
    playback_manifest = repo/'reports'/'video-playback.json'
    playback = json.loads(playback_manifest.read_text()) if playback_manifest.exists() else {}
    image_download_failures = []
    if (args.restore_images or args.restore_small_videos) and not args.offline:
        import requests
        from concurrent.futures import ThreadPoolExecutor
        from threading import Lock
        budget = [200 * 1024 * 1024]
        lock = Lock()
        reachable = set()
        pending = list(pages)
        while pending:
            bid = pending.pop()
            if bid in reachable or bid not in blocks:
                continue
            reachable.add(bid)
            pending.extend(blocks[bid].get('content',[]))
        wanted = [blocks[bid] for bid in reachable if blocks[bid].get('type') == 'image' and args.restore_images]
        if args.restore_small_videos:
            for bid in reachable:
                block = blocks[bid]
                props = block.get('properties',{})
                size = plain(props.get('size',[]))
                source = plain(props.get('source',[]))
                if block.get('type') == 'video' and size.endswith('KB') and float(size[:-2]) <= 32768 and (source.startswith('attachment:') or 'amazonaws.com' in source):
                    wanted.append(block)
        def download_image(block):
            bid = block['id']
            if bid in derivatives or list(restored_dir.glob(bid+'.*')):
                return
            source = plain(block.get('properties',{}).get('source',[]))
            if not source:
                return
            # Reuse a known spec mapping or an unambiguous filename instead.
            name = urllib.parse.unquote(urllib.parse.urlsplit(source).path.split('/')[-1]) if not source.startswith('attachment:') else source.split(':')[-1]
            ancestor = block
            ancestor_seen = set()
            while ancestor.get('id') not in pages and ancestor.get('id') not in ancestor_seen:
                ancestor_seen.add(ancestor.get('id'))
                ancestor = blocks.get(ancestor.get('parent_id'),{})
                if not ancestor:
                    break
            # Fetch by source block UUID even when a basename matches an old asset:
            # basename equality alone is not an independent media identity check.
            try:
                endpoint = 'signed/' if block.get('type') == 'video' else 'image/'
                url = BASE+endpoint+urllib.parse.quote(source,safe='')+'?table=block&id='+bid+'&cache=v2'
                with requests.get(url,stream=True,timeout=60) as response:
                    response.raise_for_status()
                    mime = response.headers.get('Content-Type','').split(';')[0]
                    ext = {'image/png':'.png','image/jpeg':'.jpg','image/gif':'.gif','image/webp':'.webp','video/mp4':'.mp4'}.get(mime)
                    if not ext:
                        raise ValueError('Unexpected image MIME '+mime)
                    body = bytearray()
                    for chunk in response.iter_content(65536):
                        body.extend(chunk)
                        if len(body) > (32 if block.get('type') == 'video' else 16) * 1024 * 1024:
                            raise ValueError('Media exceeds per-file cap')
                    with lock:
                        if len(body) > budget[0]:
                            raise ValueError('Image restore total budget exhausted')
                        budget[0] -= len(body)
                        (restored_dir/(bid+ext)).write_bytes(body)
            except Exception as exc:
                # Do not serialize response URLs, which can contain signed credentials.
                image_download_failures.append({'block_id':bid,'error':type(exc).__name__})
        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(download_image,wanted))
        print('Restored image bytes:',200*1024*1024-budget[0],flush=True)
    audit_pages = []
    missing_blocks = set()
    totals = collections.Counter()
    for pid, info in pages.items():
        root = blocks[pid]
        title = plain(root.get('properties',{}).get('title',[])) or pid
        filename = pid + '.md'
        lines = ['---','search:','  exclude: true','---','','# '+title, '', '> **Historical source, not current validated instructions.** Original English content is retained for completeness. For execution use the [current Getting Started](../getting-started.md) and [current UnrealCV command guide](../unrealcv.md); do not copy historical commands without checking current compatibility.', '', '[Original source]('+BASE+pid.replace('-','')+')', '']
        page_units = []
        schema = schemas.get(root.get('parent_id'), {})
        for key, value in root.get('properties',{}).items():
            if key != 'title' and not key.startswith('notion://wiki/'):
                label = schema.get(key,{}).get('name',key)
                lines.extend(['- **'+label+'**: '+rich(value),''])
        visited = set()
        def render(bid,depth=0):
            if bid in visited:
                return
            visited.add(bid)
            b = blocks.get(bid)
            if not b:
                missing_blocks.add(bid)
                lines.extend(['> Unresolved source block: `'+bid+'`',''])
                return
            typ = b.get('type','unknown')
            if bid != pid and typ in PAGE_TYPES:
                t = plain(b.get('properties',{}).get('title',[])) or bid
                lines.extend(['- ['+t+']('+bid+'.md)', ''])
                return
            props = b.get('properties',{})
            for u in units(b):
                if u['property'].startswith('notion://wiki/'):
                    continue
                val = u['value']
                matches = [p for p,t in normalized.items() if norm(val) and norm(val) in t] if u['kind'] in {'text','code'} else [p for p,t in existing.items() if val in t]
                item = dict(u, block_id=bid, block_type=typ, current_docs=matches, archive='docs/en/notion/'+filename)
                page_units.append(item)
                totals[u['kind']] += 1
                if matches:
                    totals[u['kind']+'_matched_before'] += 1
            text = rich(props.get('title',[]))
            if bid != pid:
                if typ == 'code':
                    code = plain(props.get('title',[]))
                    fence = '`' * max(3, max([len(x) for x in re.findall(r'`+',code)] or [0])+1)
                    lines.extend([fence+plain(props.get('language',[])), code, fence,''])
                    for unit in units(b):
                        if unit['kind'] == 'link' and unit['value'] not in code:
                            lines.extend(['[Original code hyperlink]('+unit['value']+')',''])
                elif typ == 'table_row':
                    parent = blocks.get(b.get('parent_id'),{})
                    order = parent.get('format',{}).get('table_block_column_order',list(props))
                    cells = [rich(props.get(key,[])).replace('|','\\|').replace('\n','<br>') for key in order]
                    lines.append('| ' + ' | '.join(cells) + ' |')
                    if parent.get('content',[None])[0] == bid:
                        lines.append('| ' + ' | '.join('---' for _ in cells) + ' |')
                elif typ in MEDIA_TYPES:
                    source = safe_url(plain(props.get('source',[])))
                    # Signed file URLs are not durable links. Keep filename and block permalink.
                    local_name = urllib.parse.unquote(urllib.parse.urlsplit(source).path.split('/')[-1]) if not source.startswith('attachment:') else source.split(':')[-1]
                    lines.extend(['- **'+typ+'**: '+(text or local_name or '(untitled)')+' — [view original media]('+BASE+pid.replace('-','')+'#'+bid.replace('-','')+')',''])
                    asset_name = media_names.get((pid,local_name),local_name)
                    candidates = assets.get(asset_name,[])
                    if (pid,local_name) not in media_names and len(source_identities[local_name]) > 1:
                        candidates = []  # Never guess which of many Untitled.png files this is.
                    restored = list(restored_dir.glob(bid+'.*'))
                    if restored:
                        candidates = restored
                    derivative = derivatives.get(bid)
                    if derivative:
                        identity = hashlib.sha256(plain(props.get('source',[])).encode()).hexdigest()
                        if identity != derivative['source_identity_sha256']:
                            raise ValueError('Derivative source identity changed: '+bid)
                        candidates = [repo/derivative['derivative']['path']]
                    if typ in {'image','video','audio','file','pdf'}:
                        external = source.startswith('http') and not any(x in source for x in ('amazonaws.com','notion.so','notion-static.com'))
                        media_inventory.append({'page_id':pid,'block_id':bid,'kind':typ,'filename':local_name,'local_files':[str(p.relative_to(repo)) for p in candidates],'identity_evidence':('public_signed_proxy_source_and_block_uuid' if typ == 'video' else 'public_image_proxy_source_and_block_uuid') if restored else ('page_uuid_and_media_spec_filename' if (pid,local_name) in media_names else ('unambiguous_filename_only' if candidates else 'none')),'external_source_url_preserved':bool(external),'binary_verified':False})
                    if derivative and typ in {'image','video','audio','file','pdf'}:
                        media_inventory[-1].update({'identity_evidence':'signed_original_gif_source_and_block_uuid_to_verified_h264_derivative','transformed':True,'byte_equivalent':False,'source_original_sha256':derivative['original']['sha256'],'source_original_frames':derivative['original']['frames'],'derivative_validation':derivative['validation']})
                    if derivative or len(candidates) == 1:
                        media = candidates[0]
                        if derivative:
                            href = 'assets/web-video/'+urllib.parse.quote(media.name)
                        else:
                            href = ('assets/' if media.parent == restored_dir else '../assets/')+urllib.parse.quote(media.name)
                        if media.suffix.lower() in {'.mp4','.webm'}:
                            info = playback.get(str(media.relative_to(repo)), {})
                            poster = pathlib.Path(info['poster']).relative_to(archive_dir.relative_to(repo)).as_posix() if info.get('poster') else None
                            lines.extend([video_markup(href, info.get('width'), info.get('height'), poster, loop=bool(derivative)), ''])
                            if derivative:
                                lines.extend(['*Playback derivative of the complete original GIF; original frame timing and resolution retained. Not byte-identical to the upload.*',''])
                        elif media.suffix.lower() in {'.png','.jpg','.jpeg','.gif','.webp'}:
                            lines.extend(['!['+(text or 'Legacy source image')+']('+href+')',''])
                        else:
                            lines.extend(['[Local preserved media]('+href+')',''])
                    if source.startswith('http') and not any(x in source for x in ('amazonaws.com','notion.so','notion-static.com')):
                        lines.extend(['  [Source link]('+source+')',''])
                    caption = rich(props.get('caption',[]))
                    if caption:
                        lines.extend([caption,''])
                elif text:
                    prefix = {'header':'## ', 'sub_header':'### ', 'sub_sub_header':'#### ', 'bulleted_list':'- ', 'numbered_list':'1. ', 'quote':'> ', 'callout':'> ', 'toggle':'**'}.get(typ,'')
                    lines.extend([prefix+text+('**' if typ=='toggle' else ''),''])
                # Preserve arbitrary row/cell properties, not just title.
                if typ != 'table_row':
                    for key,value in props.items():
                        if key not in {'title','caption','source','size','language'}:
                            lines.extend([rich(value),''])
            for child in b.get('content',[]):
                render(child,depth+1)
            pointer = b.get('format',{}).get('transclusion_reference_pointer',{}).get('id')
            if pointer:
                render(pointer,depth+1)
        render(pid)
        archive_text = '\n'.join(lines)+'\n'
        def resolve_link(match):
            return '](' + archive_href(match.group(1),pages) + ')'
        archive_text = re.sub(r'\]\((/[^)]+)\)', resolve_link, archive_text)
        (archive_dir/filename).write_text(archive_text)
        if '<video ' in archive_text:
            # Raw video and poster paths need a physical locale fallback page.
            zh_archive = docs/'zh'/'notion'
            zh_archive.mkdir(parents=True, exist_ok=True)
            zh_text = localize_archive_video(archive_text)
            zh_text = zh_text.replace('[Original source](', '> **英文历史原文补充，尚未翻译；本地视频为保留内容的网页播放版。**\n\n[Original source](', 1)
            (zh_archive/filename).write_text(zh_text)
        for item in page_units:
            # Distinguish text/link restoration from media inventory, not binary parity.
            expected = archive_href(item['value'],pages)
            item['archive_verified'] = (norm(item['value']) in norm(archive_text)) if item['kind'] in {'text','code'} else (expected in archive_text)
            if item['archive_verified']:
                totals[item['kind']+'_archive_verified'] += 1
        audit_pages.append({'id':pid,'title':title,**info,'blocks':len(visited),'units':page_units})
    index = ['---','search:','  exclude: true','---','','# Legacy Notion reference','','**Historical source, not current validated instructions.** For execution use [current Getting Started](../getting-started.md) and current command documentation. This supplement preserves original English wording, tables, commands, download links and callouts. Known local media are embedded; other media entries link to their original Notion block. Binary media equivalence is **not** claimed.','','## Pages','']
    index.extend('- ['+p['title']+']('+p['id']+'.md)' for p in audit_pages)
    (archive_dir/'index.md').write_text('\n'.join(index)+'\n')
    zh = docs/'zh'/'notion'
    zh.mkdir(parents=True,exist_ok=True)
    (zh/'index.md').write_text('---\nsearch:\n  exclude: true\n---\n\n# 旧版 Notion 原文存档\n\n**历史原文，并非当前已验证的操作指引。** 执行命令请以[当前入门指南](../getting-started.md)和最新命令文档为准。为避免遗漏旧文档的技术细节，保留英文原文作为补充参考（尚未逐页翻译）。旧版命令、基准数据及下载链接不代表当前版本的兼容性承诺。\n\n[浏览完整英文原文存档](../../en/notion/index.md)\n\n已知本地媒体在原文页嵌入，其余保留原始 Notion 页面定位和文件清单；不声称已完整迁移媒体二进制文件。\n')
    # No signed URLs, user records, permission records or auth data in committed audit.
    report = {'source':BASE,'root_id':ROOT,'scope':'Public root plus all rows from its wiki and scene collections, descendants via content, transclusion and alias pointers, including collapsed toggle children. Unrelated recordMap parents excluded; inaccessible/deleted/unlinked pages are not enumerable.', 'metric':'Each nonempty block property except size/language and wiki owner is one unit; rich-text hyperlink is an additional unit. Counts are page/block/property occurrences, not unique prose statements. Non-archive match: normalized exact text/code substring or literal link/media URL in current non-archive Markdown at audit time (not a frozen pre-migration baseline; semantically equivalent rewrites can count unmatched). Archive: independently checked against generated archive, resolving root-relative Notion links and normalizing Markdown/linebreak markup. Media URL match is NOT binary coverage.', 'page_count':len(audit_pages),'totals':dict(totals),'fetch_failures':failures,'missing_block_ids':sorted(missing_blocks),'pages':audit_pages}
    reports = repo/'reports'
    reports.mkdir(exist_ok=True)
    report['collections'] = collection_results
    report['media_inventory'] = media_inventory
    report['media_preservation'] = {'source_occurrences':len(media_inventory),'local_file_occurrences':sum(bool(m['local_files']) for m in media_inventory),'image_proxy_uuid_occurrences':sum(m['identity_evidence']=='public_image_proxy_source_and_block_uuid' for m in media_inventory),'external_link_occurrences':sum(m['external_source_url_preserved'] for m in media_inventory),'unmirrored_uploaded_blocks':[m['block_id'] for m in media_inventory if not m['local_files'] and not m['external_source_url_preserved']]}
    report['image_download_failures'] = image_download_failures
    report['comparison_doc_sha256'] = {p:hashlib.sha256(text.encode()).hexdigest() for p,text in existing.items()}
    report['snapshot_sha256'] = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(args.snapshot.glob('*.json'))}
    for medium in media_inventory:
        medium['local_file_integrity'] = [{'path':p,'bytes':(repo/p).stat().st_size,'sha256':hashlib.sha256((repo/p).read_bytes()).hexdigest()} for p in medium['local_files']]
    (reports/'notion-coverage.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:report[k] for k in ['page_count','totals','fetch_failures','missing_block_ids','image_download_failures']},indent=2))

if __name__ == '__main__':
    main()
