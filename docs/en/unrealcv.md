# UnrealCV+

## Client and server compatibility

This guide uses UnrealZoo-Gym `v3.1`, UnrealCV client `1.3.2`, and UnrealCV source branch `5.2`. The served [latest open-source command reference](https://docs.unrealcv.org/en/latest/reference/commands.html) and [UnrealCV Dev for UnrealZoo](https://docs.unrealcv.org/en/latest/unrealcv_plus/overview.html) are separate contracts; the latter is development-only unless a command is also in the former. Neither installing a client nor using a newer Python method upgrades a packaged server. Latest served docs can differ from the default Git branch.

> 📌 Usage guidance of UnrealCV+.

UnrealCV+ is built upon UnrealCV and aims to help researchers build and use virtual worlds based on Unreal Engine (UE4/UE5). It extends the Unreal Engine project with a plugin by providing:

1. A set of commands to interact with the virtual world.
1. Communication between the UE environment and an external program, such as Python.
Choose the integration route by the capabilities you need:

- **Use UnrealZoo features:** run an UnrealZoo binary with the required server capabilities and connect through the Python client.
- **Build your own Unreal project:** follow the [open-source UnrealCV plugin installation guide](https://docs.unrealcv.org/en/latest/plugin/install.html). UnrealZoo development extensions are **not a second public plugin distribution** and are not automatically included with the core plugin. Check the actual server inventory before using them.
## 📦 Install UnrealCV Client


We recommend you use Anaconda to install and manage your Python environment. CV2 is used for image processing, like extracting object masks and bounding boxes. Matplotlib is used for visualization.

Run the command in terminal to install UnrealCV+ client:

```bash
python -m pip install 'unrealcv==1.3.2'
```

For Gym, prefer `python -m pip install -e .` in the `v3.1` gym checkout: its `pyproject.toml` pins `unrealcv==1.3.2` and `gym==0.10.9`, with Python >=3.9. Standalone installation above installs the client only, not the UE plugin or scene binaries.

## 🐍 Python APIs


### Launch the UE Binary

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

### Connect to UE Environment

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


## 🆕 Improvement in UnrealCV+

> 📌 We have enhanced the FPS (frames per second) in multi-agent settings and image rendering by incorporating parallel processes into the UnrealCV Server. Note that FPS can be further improved by reducing the image resolution, lowering the rendering quality, and decreasing the number of agents in the environment.

### Image Rendering Speed (UnrealCV vs. UnrealCV+)

We enhanced the overall image rendering speed by up to 120%.

<div class="uz-media-grid" data-columns="2" style="--uz-media-ratio: 4 / 3">
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="UnrealCV" poster="../assets/ucvplus_color_old.jpg" src="../assets/ucvplus_color_old.mp4" width="640" height="480"></video>
    </div>
    <figcaption>UnrealCV · RGB</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="UnrealCV+" poster="../assets/ucvplus_color_new.jpg" src="../assets/ucvplus_color_new.mp4" width="640" height="480"></video>
    </div>
    <figcaption>UnrealCV+ · RGB</figcaption>
  </figure>
</div>

<div class="uz-media-grid" data-columns="2" style="--uz-media-ratio: 4 / 3">
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="UnrealCV" poster="../assets/ucvplus_color_old_labeled.jpg" src="../assets/ucvplus_color_old_labeled.mp4" width="640" height="480"></video>
    </div>
    <figcaption>UnrealCV · Mask</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="UnrealCV+" poster="../assets/ucvplus_color_new_labeled.jpg" src="../assets/ucvplus_color_new_labeled.mp4" width="640" height="480"></video>
    </div>
    <figcaption>UnrealCV+ · Mask</figcaption>
  </figure>
</div>

### Multi-agent Interaction Speed (UnrealCV vs. UnrealCV+)

Improving FPS in multi-agent settings can effectively enhance the training and inference of vision-based multi-agent models.

<div class="uz-media-grid" data-columns="2" style="--uz-media-ratio: 4 / 3">
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="8 players + UnrealCV" poster="../assets/ucvplus_multi_old.jpg" src="../assets/ucvplus_multi_old.mp4" width="320" height="240"></video>
    </div>
    <figcaption>8 players · UnrealCV · RGB</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="8 players + UnrealCV+" poster="../assets/ucvplus_multi_new.jpg" src="../assets/ucvplus_multi_new.mp4" width="320" height="240"></video>
    </div>
    <figcaption>8 players · UnrealCV+ · RGB</figcaption>
  </figure>
</div>

<div class="uz-media-grid" data-columns="2" style="--uz-media-ratio: 4 / 3">
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="8 players + UnrealCV" poster="../assets/ucvplus_multi_mask_old.jpg" src="../assets/ucvplus_multi_mask_old.mp4" width="320" height="240"></video>
    </div>
    <figcaption>8 players · UnrealCV · Mask</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls loop muted playsinline preload="none" title="8 players + UnrealCV+" poster="../assets/ucvplus_multi_mask_new.jpg" src="../assets/ucvplus_multi_mask_new.mp4" width="320" height="240"></video>
    </div>
    <figcaption>8 players · UnrealCV+ · Mask</figcaption>
  </figure>
</div>

---

## 🆕 Features in UnrealCV+

These optional examples use `UnrealCvPlusAPI`, a subclass of the base `UnrealCv_API`. In client 1.3.2, PAK, panoramic, recording and annotation methods live on `UnrealCvPlusAPI`, not on the base API or socket `Client`. `spawn_object_from_path()` remains on the base API but still needs an extended server command. A Python method does **not** prove runtime support. Run the capability check below before each workflow.

Authoritative feature references: [command inventory](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html), [PAK](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html), [panoramic](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/panoramic-camera.html), [recording](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/video-recording-pipeline.html), [spawning](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/object-spawning-from-path.html), [annotation](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/annotation-system.html). Retained performance videos are historical demonstrations, not a guarantee for every build.

The linked upstream feature pages still contain some legacy `Client` convenience-method snippets. For the pinned 1.3.2 client, follow the source-checked `UnrealCvPlusAPI` examples here; do not copy those legacy wrapper names verbatim.

### Common Setup

Run this setup first; later examples reuse `require_commands`. Paths are on the **UE server machine**, not automatically on the Python client. Replace camera IDs, actor names, asset paths and output directories with values from your package; create writable output directories first. Use TCP by default; Unix mode is a local Linux compatibility path, not WebSocket.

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

### PAK Mounting

The PAK mounting system allows you to load additional content at runtime without rebuilding the project. This is useful for dynamically extending your scene with external assets.

#### Usage

The PAK system supports:

- Mounting and unmounting PAK files
- Listing mounted PAKs and checking mount status
- Enumerating files and assets within PAKs
- Scanning and registering assets for use
#### Example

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

### Panoramic Camera

Panoramic camera capture generates 360-degree equirectangular images from a point in your scene, useful for VR previews and virtual tours.

<figure class="uz-doc-figure"><img src="../assets/b6761932f19a.jpg" alt="" width="640" height="480" loading="lazy" decoding="async"></figure>

#### Usage

- Configure per-camera cube map resolution for quality control
- Capture panoramic images directly to file
- Optionally specify output dimensions
It is recommended to use a value of 2^n for resolution and output width and height; otherwise, cracks may appear during image stitching.

#### Example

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

### Video Recording Pipeline

The C++ video recording pipeline provides high-performance capture with configurable settings for large-scale generation workflows. Frame rate is dynamically controlled based on in-game time dilation.

<figure class="uz-doc-figure"><img src="../assets/81d43ff3deef.jpg" alt="" width="640" height="480" loading="lazy" decoding="async"></figure>

#### Usage

- start_simple_recording(): Start recording with output path, FPS, duration, and channels
- stop_recording(): Stop an active recording
- is_recording(): Check if a camera is currently recording
- Global settings for movie-quality rendering, viewport capture, warmup frames, and tick intervals
#### Example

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

### Object Spawning from Path

Spawn assets directly using full asset paths, which is more convenient for runtime content loading than class-based spawning.

#### Usage

- spawn_object_from_path(): Spawn from full asset path with optional auto-annotation
- set_new_obj(): Still works for class-based spawning and can auto-retry on path-like input
#### Example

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

### Annotation System

The annotation system provides scene labeling for semantic segmentation and object detection training workflows.

#### Usage

- annotate_object(): Label a single actor
- annotate_world(): Annotate all actors in the scene
- clear_world_annotation(): Remove all annotations
- Cache management for performance optimization
#### Example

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

