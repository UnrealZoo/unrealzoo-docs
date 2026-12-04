"""Embed original upstream feature media without inflating the Pages artifact.

Usage: python tools/sync_feature_media.py --gym GYM_CHECKOUT --mcp MCP_CHECKOUT
Static PNGs are copied byte-for-byte; original GIFs/videos use immutable URLs.
Source checkouts must contain the pinned commits and unchanged asset bytes.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'gym': ('UnrealZoo/unrealzoo-gym', '01f56d4180c8dba2f5ca65430a61cb59e76b2ba0'),
    'mcp': ('unrealcv/unrealcv-runtime-mcp', '02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3'),
}
GROUPS = {
    'robots': ('mujoco', '## Supported robots and policies', '## 支持的机器人与策略'),
    'control': ('mujoco', '## Launch and single-robot control', '## 启动与单机器人控制'),
    'parkour': ('mujoco', '## Go1 visual Parkour', '## Go1 视觉跑酷'),
    'lidar': ('perception-and-customization', '## 1. LiDAR observations and pose-conditioned mapping', '## 1. LiDAR 观测与结合位姿的建图'),
    'occupancy': ('perception-and-customization', '## 2. Occupancy: observation contract versus visualization', '## 2. 占用栅格：观测契约与可视化的区别'),
    'camera': ('perception-and-customization', '## 3. Camera capture, transport, and recording', '## 3. 相机采集、传输与录制'),
    'drone': ('perception-and-customization', '## 4. Drone appearance and 3D navigation', '## 4. 无人机外观与三维导航'),
    'social': ('perception-and-customization', '## 5. Character social animations', '## 5. 角色社交动画'),
    '3dgs': ('perception-and-customization', '## 6. External 3DGS and PAK content', '## 6. 外部 3DGS 与 PAK 内容'),
}
# Paths and captions refer to actual upstream demonstrations, not generated results.
GYM_MEDIA = [
    ('robots', 'mujoco_microduck.gif', 'Micro Duck pretrained locomotion', 'Micro Duck 预训练运动控制'),
    ('control', 'mujoco_go1_keyboard.gif', 'Go1 keyboard control in UnrealZoo', 'UnrealZoo 中的 Go1 键盘控制'),
    ('parkour', 'mujoco_go1_parkour.gif', 'Go1 Parkour: third-person and depth views', 'Go1 跑酷：第三人称与深度视图'),
    ('parkour', 'mujoco_go1_parkour_third_person.gif', 'Go1 Parkour: third-person view', 'Go1 跑酷：第三人称视图'),
    ('parkour', 'mujoco_go1_parkour_depth.gif', 'Go1 Parkour: depth observation', 'Go1 跑酷：深度观测'),
    ('lidar', 'lidar_street_slam.gif', 'LiDAR street mapping demonstration', 'LiDAR 街景建图演示'),
    ('lidar', 'lidar_street_slam.png', 'Player camera, sensor-local point scan and accumulated 2D voxel map', '玩家相机、传感器局部点云与累积二维体素地图'),
    ('occupancy', 'perception/live_occupancy_panorama_depth.gif', 'Synchronized occupancy and panoramic depth observation', '同步显示的占据观测与全景深度'),
    ('camera', 'cine-focus-mqrc-demo-v4.gif', 'Cine Camera manual focus demonstration', '电影相机手动对焦演示'),
    ('camera', 'cine-focus-mqrc-demo.gif', 'Cine Camera MQRC focus demonstration', '电影相机 MQRC 对焦演示'),
    ('drone', 'drone_mesh_switch.gif', 'Runtime drone mesh switching', '运行时无人机模型切换'),
    ('drone', 'drone_3d_navigation_v3.1.4.gif', 'Drone flight: avoidance, climbing, turning and descending', '无人机三维飞行：避障、爬升、转向与下降'),
    ('social', 'social_animation.gif', 'Runtime character social animations', '运行时角色社交动画'),
    ('3dgs', '3dgs_dynamic_load.gif', 'External 3DGS environment loaded with a supported actor', '加载外部 3DGS 环境并使用受支持的智能体'),
]
MCP_GROUPS = [
    ('navigation', 'Complex-scene navigation', '复杂场景导航', 'examples/complex_scene_navigation/MCP_Scene_Nav_1080x576.gif', 'examples/complex_scene_navigation', [
        ('01_initial_first_person_sakura_spotted.png', 'First-person view: finding the sakura tree', '第一人称视图：发现樱花树'),
        ('02_first_sakura_reached.png', 'Reaching the first sakura tree', '抵达第一棵樱花树'),
        ('03_second_sakura_close_range.png', 'Reaching the second sakura tree', '近距离抵达第二棵樱花树'),
        ('04_detached_camera_front_framing.png', 'Detached camera: front framing', '分离相机：正面构图'),
        ('05_detached_camera_left_framing.png', 'Detached camera: left framing', '分离相机：左侧构图'),
        ('06_detached_camera_right_framing.png', 'Detached camera: right framing', '分离相机：右侧构图'),
        ('07_final_character_and_sakura.png', 'Final character and sakura-tree capture', '最终角色与樱花树合影'),
    ]),
    ('caption', 'Multi-direction scene captioning', '多方向场景描述', 'examples/scene_caption/MCP_Scene_Caption_1080x576.gif', 'examples/scene_caption', [
        (direction+'.png', 'View: '+direction, '视角：'+zh) for direction, zh in [('north','北'),('east','东'),('south','南'),('west','西'),('up','上'),('down','下')]
    ]),
    ('appearance', 'Character appearance control', '角色外观切换', 'examples/change_character_appearance/MCP_set_app_1080x576.gif', 'examples/change_character_appearance', [
        ('scene_capture_camera0_'+ident+'.png', 'Character appearance '+str(i), '角色外观 '+str(i)) for i, ident in enumerate([
            '02361BD7497A7A2B','0AFAD5F74A646BBB','1770029B466F96B5','220DDDD84A4CE6B4','2666930E4792C594','288557AF4FE4C721','752B949D4BE1825E','91C39BDB47E3D6B2','BD21E84447B2618F','EDE9EA1E4A5D8B99'],1)
    ]),
    ('generation', 'Scene generation and inspection', '场景生成与多视角检查', 'artifacts/runtime_mcp_scene_generation.gif', 'examples/scene_generation_demo/images', [
        ('00_pre_generation_top_down.png', 'Before generation: top-down view', '生成前：俯视图'),
        ('01_top_down.png', 'After generation: top-down view', '生成后：俯视图'),
        ('02_x_positive_down_45.png', 'Evaluation from positive X', 'X 正方向评估视图'),
        ('03_x_negative_down_45.png', 'Evaluation from negative X', 'X 负方向评估视图'),
        ('04_y_positive_down_45.png', 'Evaluation from positive Y', 'Y 正方向评估视图'),
        ('05_y_negative_down_45.png', 'Evaluation from negative Y', 'Y 负方向评估视图'),
        ('06_hero_view.png', 'Generated street-side rest point', '生成的街边休憩点'),
    ]),
]


def replace_block(text, key, body, anchor):
    start, end = f'<!-- feature-media:{key} -->', f'<!-- /feature-media:{key} -->'
    block = f'{start}\n{body}\n{end}'
    if start in text:
        return re.sub(re.escape(start)+r'.*?'+re.escape(end), lambda _: block, text, count=1, flags=re.S)
    assert text.count(anchor+'\n') == 1, (key, anchor)
    return text.replace(anchor+'\n', anchor+'\n\n'+block+'\n', 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gym', type=Path, required=True)
    parser.add_argument('--mcp', type=Path, required=True)
    args = parser.parse_args()
    assets = []

    def media(repo, path, group, en, zh):
        checkout = getattr(args, repo)
        slug, sha = SOURCES[repo]
        data = (checkout/path).read_bytes()
        expected = subprocess.check_output(['git','-C',str(checkout),'rev-parse',sha+':'+path],text=True).strip()
        actual = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        assert actual == expected, f'Changed/untracked upstream asset: {path}'
        entry = dict(repo=slug, commit=sha, path=path, group=group, en=en, zh=zh,
                     url=f'https://raw.githubusercontent.com/{slug}/{sha}/{path}',
                     bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        if Path(path).suffix.lower() in ['.png','.gif']:
            with Image.open(checkout/path) as image:
                entry.update(width=image.width,height=image.height,frames=getattr(image,'n_frames',1))
        if path.endswith('.png'):
            destination = Path('assets/feature-demos')/repo/Path(path)
            target = ROOT/'docs'/destination
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(data)
            entry['local'] = destination.as_posix()
        assets.append(entry)
        return entry

    gym_entries = [(group, media('gym','doc/figs/new_features/'+path,group,en,zh)) for group,path,en,zh in GYM_MEDIA]
    mcp_entries = []
    for group,en,zh,gif,directory,images in MCP_GROUPS:
        animated = media('mcp',gif,group,en,zh)
        stills = [media('mcp',directory+'/'+name,group,caption_en,caption_zh) for name,caption_en,caption_zh in images]
        mcp_entries.append((group,en,zh,animated,stills))
    video = media('mcp','artifacts/runtime_mcp_scene_generation.mp4','generation','Original scene-generation video','原始场景生成视频')

    def figure(entry,lang,gallery=False):
        src = ('../' if lang=='en' else '../../')+entry['local'] if 'local' in entry else entry['url']
        caption = html.escape(entry[lang],quote=True)
        classes = 'uz-demo uz-media-card' if gallery else 'uz-demo'
        frame = ' class="uz-media-frame"' if gallery else ''
        return (f'<figure class="{classes}"><a{frame} href="{entry["url"]}">'
                f'<img src="{src}" alt="{caption}" width="{entry["width"]}" height="{entry["height"]}" loading="lazy" decoding="async"></a>'
                f'<figcaption>{caption}</figcaption></figure>')

    for lang in ['en','zh']:
        for group,(page,en_anchor,zh_anchor) in GROUPS.items():
            p = ROOT/f'docs/{lang}/{page}.md'
            entries = [entry for key,entry in gym_entries if key==group]
            grouped = len(entries) > 1 and group != 'lidar'
            if group == 'parkour':
                overview = figure(entries[0],lang)
                pair = '\n'.join(figure(entry,lang,gallery=True) for entry in entries[1:])
                body = overview + '\n<div class="uz-media-grid" data-columns="2">\n' + pair + '\n</div>'
            else:
                body = '\n'.join(figure(entry,lang,gallery=grouped) for entry in entries)
                if grouped:
                    body = f'<div class="uz-media-grid" data-columns="{len(entries)}">\n{body}\n</div>'
            p.write_text(replace_block(p.read_text(),group,body,en_anchor if lang=='en' else zh_anchor))
        sections = []
        for group,en,zh,animated,stills in mcp_entries:
            summary = 'Screenshots' if lang=='en' else '截图'
            sections.append(f'### {en if lang=="en" else zh}\n\n'+figure(animated,lang)+'\n\n'+
                            f'<details><summary>{summary} ({len(stills)})</summary>\n<div class="uz-demo-grid">\n'+
                            '\n'.join(figure(entry,lang) for entry in stills)+'\n</div>\n</details>')
        sections.append(f'[{video[lang]}]({video["url"]})')
        heading = '## Demonstrations' if lang=='en' else '## 功能演示'
        note = ('These examples illustrate upstream demonstrations, not guaranteed capabilities of every runtime build.' if lang=='en' else '这些素材展示上游示例，不代表所有运行时构建均具备相同能力。')
        body = heading+'\n\n'+note+'\n\n'+'\n\n'.join(sections)
        p = ROOT/f'docs/{lang}/runtime-mcp.md'
        anchor = '## Availability and prerequisites' if lang=='en' else '## 可用范围与前置条件'
        # The entire visual gallery precedes prerequisites, not its first paragraph.
        text = p.read_text()
        marker = '<!-- feature-media:mcp -->'
        if marker not in text:text = text.replace(anchor, marker+'\n<!-- /feature-media:mcp -->\n\n'+anchor,1)
        p.write_text(replace_block(text,'mcp',body,anchor))
    report = dict(sources={key:dict(repository=slug,commit=sha) for key,(slug,sha) in SOURCES.items()},
                  policy='Static PNGs copied byte-for-byte; original animated media embedded from immutable upstream URLs to preserve complete frames without exceeding the Pages size budget.',
                  assets=assets)
    (ROOT/'reports/feature-media.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'assets':len(assets),'local_pngs':sum('local' in e for e in assets),'original_gifs':sum(e['path'].endswith('.gif') for e in assets),'local_bytes':sum(e['bytes'] for e in assets if 'local' in e)},indent=2))


if __name__=='__main__':
    main()
