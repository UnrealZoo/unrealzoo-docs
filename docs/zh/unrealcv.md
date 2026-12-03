# UnrealCV+

## 已核对的指令契约

本页对照 UnrealZoo-Gym `v3.1` 与 UnrealCV 客户端 `1.3.2` / 默认源码分支 `5.2`。[最新开源指令参考](https://docs.unrealcv.org/en/latest/reference/commands.html)与 [UnrealCV Dev for UnrealZoo](https://docs.unrealcv.org/en/latest/unrealcv_plus/overview.html) 是不同契约；后者是开发特性，除非同一指令也出现在前者。安装客户端或存在新 Python 方法，不会升级已打包的服务端。在线 latest 文档也可能与默认 Git 分支不同。



> 📌 UnrealCV+ 使用指南。

UnrealCV+ 基于 UnrealCV 构建，旨在帮助研究人员基于 Unreal Engine（UE4/UE5）构建和使用虚拟世界。它通过插件扩展 Unreal Engine 项目，提供：

1. 一组用于与虚拟世界交互的命令。
1. UE 环境与外部程序（如 Python）之间的通信。

请根据所需能力选择接入方式：

- **使用 UnrealZoo 功能：**运行包含所需服务端能力的 UnrealZoo 二进制包，再通过 Python 客户端连接。
- **构建自己的 Unreal 项目：**遵循[开源 UnrealCV 插件安装指南](https://docs.unrealcv.org/en/latest/plugin/install.html)。UnrealZoo 开发扩展**不是另一套公开插件发行版**，安装核心插件不会自动获得这些能力；使用前须查询实际服务端指令清单。

## 📦 安装 UnrealCV 客户端

建议使用 Anaconda 安装和管理 Python 环境。CV2 用于图像处理，例如提取对象掩码和边界框。Matplotlib 用于可视化。

在终端中运行以下命令安装 UnrealCV+ 客户端：

```bash
python -m pip install 'unrealcv==1.3.2'
```

使用 Gym 时，优先在 `v3.1` 的 gym 源码目录执行 `python -m pip install -e .`：其 `pyproject.toml` 固定 `unrealcv==1.3.2`、`gym==0.10.9`，要求 Python >=3.9。上面的独立安装仅安装客户端，不安装 UE 插件或场景二进制。

## 🐍 Python API

### 启动 UE 二进制文件

```python
from unrealcv.launcher import RunUnreal

# Replace with the executable path relative to $UnrealEnv and a packaged map.
env_bin = 'YOUR_PACKAGE/PROJECT/Binaries/Linux/PROJECT'
env_map = None  # None uses the packaged default map
ue_binary = RunUnreal(ENV_BIN=env_bin, ENV_MAP=env_map)

env_ip, env_port = ue_binary.start(
    docker=False, resolution=(640, 480), offscreen=False, gpu_id=None
)
```

### 连接到 UE 环境

```python
from unrealcv.api import UnrealCv_API

# connect to the launched UE environment
# mode: 'tcp' or 'unix', 'unix' is only for local machine in Linux
unrealcv = UnrealCv_API(port=9000, ip='127.0.0.1', resolution=(640, 480), mode='tcp')

# examples of calling functions by Python APIs
# get the number of cameras
print(unrealcv.get_camera_num())

# get a color image
img = unrealcv.get_image(cam_id=0, viewmode='lit', mode='bmp', show=True)

# disconnect to UE environment
unrealcv.client.disconnect()
```

## 🆕 UnrealCV+ 的改进

> 📌 通过在 UnrealCV Server 中引入并行处理，多智能体场景下的 FPS（每秒帧数）和图像渲染性能得到提升。请注意，降低图像分辨率、降低渲染质量以及减少环境中的智能体数量，可进一步提升 FPS。

### 图像渲染速度（UnrealCV vs. UnrealCV+）

整体图像渲染速度提升最高达 120%。

| UnrealCV | UnrealCV+ |
|---|---|
| <video controls loop muted playsinline preload="none" title="UnrealCV" poster="../../assets/ucvplus_color_old.jpg" src="../../assets/ucvplus_color_old.mp4" style="max-width:100%;border-radius:6px"></video> | <video controls loop muted playsinline preload="none" title="UnrealCV+" poster="../../assets/ucvplus_color_new.jpg" src="../../assets/ucvplus_color_new.mp4" style="max-width:100%;border-radius:6px"></video> |
| <video controls loop muted playsinline preload="none" title="UnrealCV" poster="../../assets/ucvplus_color_old_labeled.jpg" src="../../assets/ucvplus_color_old_labeled.mp4" style="max-width:100%;border-radius:6px"></video> | <video controls loop muted playsinline preload="none" title="UnrealCV+" poster="../../assets/ucvplus_color_new_labeled.jpg" src="../../assets/ucvplus_color_new_labeled.mp4" style="max-width:100%;border-radius:6px"></video> |

### 多智能体交互速度（UnrealCV vs. UnrealCV+）

提升多智能体场景下的 FPS 可有效增强基于视觉的多智能体模型的训练和推理。

| 8 players + UnrealCV | 8 players + UnrealCV+ |
|---|---|
| <video controls loop muted playsinline preload="none" title="8 players + UnrealCV" poster="../../assets/ucvplus_multi_old.jpg" src="../../assets/ucvplus_multi_old.mp4" style="max-width:100%;border-radius:6px"></video> | <video controls loop muted playsinline preload="none" title="8 players + UnrealCV+" poster="../../assets/ucvplus_multi_new.jpg" src="../../assets/ucvplus_multi_new.mp4" style="max-width:100%;border-radius:6px"></video> |
| <video controls loop muted playsinline preload="none" title="8 players + UnrealCV" poster="../../assets/ucvplus_multi_mask_old.jpg" src="../../assets/ucvplus_multi_mask_old.mp4" style="max-width:100%;border-radius:6px"></video> | <video controls loop muted playsinline preload="none" title="8 players + UnrealCV+" poster="../../assets/ucvplus_multi_mask_new.jpg" src="../../assets/ucvplus_multi_mask_new.mp4" style="max-width:100%;border-radius:6px"></video> |

---

## 🆕 UnrealCV+ 的功能特性

以下可选示例使用基础 `UnrealCv_API` 的子类 `UnrealCvPlusAPI`。客户端 1.3.2 的 PAK、全景、录制与标注方法位于 `UnrealCvPlusAPI`，不在基础 API 或 socket `Client` 上。`spawn_object_from_path()` 仍在基础 API 上，但也依赖扩展服务端指令。**存在 Python 方法不代表服务端支持**；执行各流程前先检查下文的准确指令模板。



权威特性参考：[指令清单](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html)、[PAK](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html)、[全景](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/panoramic-camera.html)、[录制](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/video-recording-pipeline.html)、[生成对象](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/object-spawning-from-path.html)、[标注](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/annotation-system.html)。保留的性能视频是历史演示，不保证所有构建均有同样表现。

上游特性页仍包含部分历史 `Client` 便捷方法示例。对于固定的 1.3.2 客户端，应采用本页按源码核对的 `UnrealCvPlusAPI` 示例，不要原样复制那些旧封装类名。

### 通用设置

先执行本节；后续示例复用 `require_commands`。文件路径位于 **UE 服务端机器**，不一定在 Python 客户端。将相机 ID、Actor 名、资源路径及输出目录替换为实际包中的值，并先创建可写输出目录。默认使用 TCP；Unix 模式仅是本机 Linux 兼容路径，不是 WebSocket。

```python
from unrealcv import UnrealCvPlusAPI

def require_commands(api, required):
    response = api.client.request('vget /unrealcv/commands')
    if not isinstance(response, str) or response.lower().startswith('error'):
        raise RuntimeError('Server cannot report command templates; check its build/help')
    templates = set(response.splitlines())
    missing = set(required) - templates
    if missing:
        raise RuntimeError(f'Unsupported server command templates: {sorted(missing)}')

api = UnrealCvPlusAPI(
    port=9000,
    ip='127.0.0.1',
    resolution=(640, 480),
)
```

---

### PAK 挂载

PAK 挂载系统允许在运行时加载额外内容，无需重新构建项目，适用于使用外部资源动态扩展场景。

#### 用法

PAK 系统支持：

- 挂载和卸载 PAK 文件
- 列出已挂载的 PAK 并检查挂载状态
- 枚举 PAK 内的文件和资源
- 扫描并注册资源以供使用

#### 示例

```python
from unrealcv import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))

require_commands(api, ['vset /pak/mount [str] [uint]', 'vget /pak/ismounted [str]', 'vget /pak/mounted', 'vget /pak/files [str]', 'vget /pak/assets_in_pak [str]', 'vset /pak/scan [str] [uint]', 'vget /pak/load [str]', 'vset /pak/register [str] [str]', 'vset /pak/unmount [str]'])

pak_path = 'C:/Content/ExtraAssets.pak'

# Mount a PAK file
api.mount_pak(pak_path, pak_order=0)

# Check if a PAK is mounted
if api.is_pak_mounted(pak_path):
    print('PAK is mounted successfully')

# List all mounted PAKs
mounted_paks = api.get_mounted_paks()
for pak in mounted_paks:
    print(f'Mounted: {pak}')

# List files inside the PAK
files = api.get_pak_files(pak_path)
print(f'Files in PAK: {len(files)}')

# Get Unreal asset package paths discovered inside the PAK
assets = api.get_pak_assets_in_pak(pak_path)
print(f'Assets in PAK: {len(assets)}')

# Scan assets from a mounted PAK mount point
api.scan_pak_assets('/Game/ExtraAssets', force_rescan=True)

# Load an asset from the PAK
asset_data = api.load_pak_asset('/Game/ExtraAssets/MyActor.MyActor')
print(asset_data)

# Register assets into the UnrealCV asset pool for spawning
api.register_pak_assets('/Game/ExtraAssets', 'Props')

# Unmount when done
api.unmount_pak(pak_path)
```

---

### 全景相机

全景相机捕获会从场景中的某一点生成 360 度等距柱状投影图像，适用于 VR 预览和虚拟导览。

![](assets/860f927fc867.png)

#### 用法

- 为每个相机配置立方体贴图分辨率以控制质量
- 直接将全景图像捕获到文件
- 可选指定输出尺寸

建议分辨率和输出宽高使用 2^n 的数值；否则图像拼接时可能出现裂缝。

#### 示例

```python
from unrealcv import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))

# Use a valid camera identifier.
# Legacy numeric camera ids like 0 also work in many cases.
require_commands(api, [
    'vset /camera/[camera_id]/panoramic/resolution [uint]',
    'vget /camera/[camera_id]/panoramic [str]',
    'vget /camera/[camera_id]/panoramic [str] [uint] [uint]',
])

cam_id = 0

# Set panoramic camera resolution (cube map face resolution)
# Higher values mean better quality but slower capture.
api.set_camera_panoramic_resolution(cam_id, 1024)

# Capture a panoramic image to file.
# The output is an equirectangular projection, typically with 2:1 aspect ratio.
output_path = 'C:/captures/panoramic_01.jpg'
api.capture_panoramic(cam_id, output_path)

# Capture with custom output dimensions
api.capture_panoramic(cam_id, 'C:/captures/pano_360.png', width=4096, height=2048)

# You can also capture to other formats such as EXR if your runtime supports them
api.capture_panoramic(cam_id, 'C:/captures/panoramic.exr')
```

---

### 视频录制流水线

C++ 视频录制流水线提供高性能捕获，并具有可配置的设置，适用于大规模生成工作流。帧率根据游戏内时间膨胀动态控制。

![](assets/b46a12cf8562.png)

#### 用法

- start_simple_recording()：使用输出路径、FPS、时长和通道开始录制
- stop_recording()：停止正在进行的录制
- is_recording()：检查相机当前是否正在录制
- 电影级渲染、视口捕获、预热帧和 tick 间隔的全局设置

#### 示例

```python
import time
from unrealcv import UnrealCvPlusAPI

# Use your port num (9000 in default), check with 'vget /unrealcv/status' in the console
api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))


require_commands(api, ['vset /captureactor/[camera_id]/record [str] [uint] [float] [str]', 'vget /captureactor/[camera_id]/is_recording'])

cam_id = 0  # id 0 is your main viewport

# Configure global recording settings
# api.set_use_movie_quality_rendering(False)  # not funcional in v3.0
# api.set_record_via_viewport(False)          # not funcional in v3.0
# Warmup controls vary by build; consult the linked recording reference.

# Start recording a 5-second clip at 30 FPS
# Record options can be: 'lit', 'mask', 'depth', 'normal', 'flow', etc.
output_folder = 'C:/recordings/scene01'
fps = 30
duration = 5.0
record_options = ['lit', 'mask']

api.start_simple_recording(cam_id, output_folder, fps, duration, record_options)

# api.set_recording_paused(cam_id, paused=True)  # not funcional in v3.0
# api.set_recording_paused(cam_id, paused=False) # not funcional in v3.0
# is_paused = api.get_recording_paused(cam_id)   # not funcional in v3.0
# print(f'Paused: {is_paused}')

# Force stop if needed
# api.stop_recording(cam_id)

# Wait for recording to complete
while api.is_recording(cam_id):
    print('Recording in progress...')
    time.sleep(0.5)

print('Recording completed!')
```

---

### 从路径生成对象

使用完整资源路径直接生成资源，这比基于类生成更适合运行时内容加载。

#### 用法

- spawn_object_from_path()：从完整资源路径生成，可选自动标注
- set_new_obj()：仍可用于基于类的生成，并可在输入类似路径时自动重试

#### 示例

```python
from unrealcv import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))

require_commands(api, ['vset /objects/spawn_from_path [str] [str]',
                       'vset /objects/spawn_from_path_wo_annotation [str] [str]'])

# Spawn an object from its full asset path
# Format: /Game/Path/To/Asset.AssetName
asset_path = '/Game/Props/Chair_Mesh.Chair_Mesh'
obj_name = 'MySpawnedChair'

# With auto-annotation enabled
spawned_name = api.spawn_object_from_path(asset_path, obj_name)
print(f'Spawned: {spawned_name}')

# Without auto-annotation
stable_name = api.spawn_object_from_path(asset_path, 'MySpawnedChairNoAnno', annotate=False)
print(f'Spawned without annotation: {stable_name}')

# set_new_obj() can also auto-detect path-like input and retry with spawn_object_from_path()
api.set_new_obj('/Game/Props/Table.Table', 'MyTable')
```

---

### 标注系统

标注系统为语义分割和对象检测训练工作流提供场景标注。

#### 用法

- annotate_object()：标注单个 actor
- annotate_world()：标注场景中的所有 actor
- clear_world_annotation()：移除所有标注
- 用于性能优化的缓存管理

#### 示例

```python
from unrealcv import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))

require_commands(api, ['vset /annotation/object/[str]', 'vset /annotation/world', 'vset /annotation/world/clear', 'vset /annotation/cache/enable [uint]', 'vset /annotation/cache/clear'])

# Annotate a specific actor by name
api.annotate_object('Chair_01')

# Annotate all actors in the current world
api.annotate_world()

# Clear all annotations
api.clear_world_annotation()

# Enable annotation cache for better performance
api.set_annotation_cache_enabled(True)

# Clear the annotation cache when done
api.clear_annotation_cache()
```
