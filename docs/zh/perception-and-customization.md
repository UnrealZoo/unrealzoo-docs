# 感知与运行时定制

本指南帮助你选择并运行新增的 LiDAR、占用栅格、图像采集、无人机、动画及外部场景工作流。物理仿真与策略集成见 [MuJoCo](mujoco.md)；面向智能体的运行时工具见[运行时 MCP](runtime-mcp.md)。这些工作流与下文示例分开介绍。

## 选择工作流与启动方式

所有命令均在 **unrealzoo-gym 仓库根目录**运行，而非本文档仓库。核查基线为 gym `01f56d4180c8dba2f5ca65430a61cb59e76b2ba0` 和 UnrealCV `67d466a246c7bacffab5392312b0746191fa5c10`。v3.1 更新日志属于开发快照，并不保证每个下载包都包含所有接口。[1][2]

| 目标 | `example/` 下的入口 | 谁启动 Unreal？ | 主要输出 |
|---|---|---|---|
| 玩家控制的 LiDAR 建图 | `new_features/suburb_street_slam.py` | Gym 启动并关闭 | RGB、扫描诊断、结合位姿的地图 |
| 检查 LiDAR 相机 | `new_features/lidar_visualization.py` | 先手动启动程序或 Editor PIE | 实时图或单张 PNG |
| GPU 占用栅格查看器 | `new_features/realtime_scene_occupancy_gpu.py` | 先手动启动程序或 PIE | 四个 GPU 实例化视图 |
| CPU 占用栅格预览与导出 | `new_features/realtime_scene_occupancy.py` | 先手动启动程序或 PIE | 四个投影视图，可选 PNG |
| 循环切换 Gym 无人机外观 | `new_features/drone_mesh_switch_demo.py` | Gym 启动并关闭 | 外观切换，可选 RGB 窗口 |
| 循环切换已放置无人机外观 | `new_features/cycle_placed_drone_appearances.py` | 先手动启动程序或 PIE | 修改现有 Actor |
| 录制演示 GIF | `new_features/record_feature_gif.py` | 使用窗口/屏幕或已运行的服务端 | GIF，可选保留 PNG 帧 |
| 社交动画、导航、外部关卡 | 下文 UnrealCV 命令 | 先手动启动兼容运行环境 | Actor 动作或加载后的关卡 |

此表以实际脚本为准：尽管更新日志笼统提及连接 PIE，**街景建图和 Gym 无人机示例仍会启动自己的进程**。不要让它们使用已被手动启动程序占用的端口。[1][3]

### 前置条件与环境包边界

- 在当前 Python 环境中运行 `python -m pip install -e .`，安装匹配的 gym 检出版本。项目元数据要求 Python 3.9+，固定 `unrealcv==1.3.2`，并声明 NumPy、Matplotlib、OpenCV、GLFW 和 ModernGL 依赖。安装依赖不会下载 Unreal 环境包。[7]
- 准备适配目标平台、包含所需地图、Actor、烘焙资产及 UnrealCV+ 命令的环境包。上游快速入门面向 v3.1 UE5.7 完整包；功能示例主要在 Windows 上验证。不要根据 Python 参数推断 Linux/macOS 程序或功能可用性。[1][2]
- 使用 Gym 启动时，将 `UnrealEnv` 设为配置所引用环境文件夹的父目录。`UnrealNavigation-SuburbNeighborhood_Day-MixedColor-v0` 等已注册 ID 只选择 Python 任务及配置，**不能证明**你的环境包中有相应地图或无人机。应检查生成的配置及实际安装内容。[1][3]
- 直接连接时，先启动程序或进入 PIE，等待地图及 UnrealCV 服务端就绪，再使用真实的主机、端口和相机 ID。本地共享内存读取器必须能访问同一台机器上的映射；仅有远程 TCP 连接不足以获得该访问能力。[3][4]

Windows CMD 配置示例（替换目录）：

```cmd
python -m pip install -e .
set "UnrealEnv=D:\UnrealZoo"
```

Bash 中使用 `export UnrealEnv=/path/to/UnrealEnv`。共用的 Navigation 启动参数包括 `--env-id`、`--binary`、`--map`、`--port`、`--width`、`--height` 和 `--sleep-time`。其中 `--port` 必须在 1024–9999 之间；`--binary` 可覆盖配置中的可执行文件。非 Windows 系统建议明确指定可执行文件，而不要假设辅助代码中的 Windows 程序自动查找逻辑适用。[3]

## 1. LiDAR 观测与结合位姿的建图

<!-- feature-media:lidar -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/lidar_street_slam.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/lidar_street_slam.gif" alt="LiDAR 街景建图演示" width="960" height="365" loading="lazy" decoding="async"></a><figcaption>LiDAR 街景建图演示</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/lidar_street_slam.png"><img src="../../assets/feature-demos/gym/doc/figs/new_features/lidar_street_slam.png" alt="玩家相机、传感器局部点云与累积二维体素地图" width="2466" height="935" loading="lazy" decoding="async"></a><figcaption>玩家相机、传感器局部点云与累积二维体素地图</figcaption></figure>
<!-- /feature-media:lidar -->

### 启动街景建图面板

```bash
python example/new_features/suburb_street_slam.py --width 640 --height 360 --transport auto
```

Gym 启动 Navigation 环境，生成临时玩家并查找其相机（通常是相机 1；应使用日志打印的 ID，而非依赖这一假设）。面板结合 RGB、当前传感器局部扫描和累积俯视体素地图。`auto` 首先尝试共享内存；首次共享内存采集失败时回退到 TCP NPY。[1][3]

按 `I/K` 前进/后退、`J/L` 转向、方向键调整视角、`Space` 跳跃、`Ctrl` 下蹲、`C` 清空地图、`P` 暂停建图。关闭面板、按 `Esc` 或 `Ctrl+C` 可退出。Windows 下键盘输入为全局监听。以下有限步数采集会在每步覆盖面板 PNG：[1][3]

```bash
python example/new_features/suburb_street_slam.py --transport npy --max-steps 30 --no-show --save artifacts/street-map.png
```

### 检查已经运行的相机

```bash
python example/new_features/lidar_visualization.py --host 127.0.0.1 --port 9000 --camera-id 1 --transport npy --once --no-show --save artifacts/lidar.png
```

此命令**不会**启动 Unreal。请选择支持 LiDAR 的相机。本地服务端可使用 `--transport shared` 或 `--transport both` 对比传输方式；此脚本接受 `npy/shared/both`，**不接受**街景示例的 `auto`，默认值为 `shared`。[3]

原始观测接口为：

```text
vget /camera/1/lidar npy
```

返回值是 `N x 4` 的 float32 XYZI 点云。XYZ 使用**传感器局部坐标，单位为米**；Unreal 相机/世界位置使用**厘米**，旋转按 `[pitch, yaw, roll]` 排列，单位为度。示例检查射线顺序、重复/量程异常、采集前后位姿跨度、静止一致性及地图重叠。这是**结合位姿的建图**，并非已展示带回环闭合的独立 SLAM 位姿估计器。[1][2][3]

**标定限制：**共享 LiDAR 元数据不包含 LiDAR 组件的采集位姿。街景建图假设生成的相机与 LiDAR 之间外参为单位变换。若传感器有平移或旋转偏置，应应用已标定外参，并且仅执行一次厘米到米的转换；图像看起来合理不代表标定正确。[2][3]

## 2. 占用栅格：观测契约与可视化的区别

<!-- feature-media:occupancy -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/perception/live_occupancy_panorama_depth.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/perception/live_occupancy_panorama_depth.gif" alt="同步显示的占据观测与全景深度" width="960" height="270" loading="lazy" decoding="async"></a><figcaption>同步显示的占据观测与全景深度</figcaption></figure>
<!-- /feature-media:occupancy -->

兼容运行环境返回 C 顺序的稠密布尔栅格，轴序为 `[x, y_up, z]`。这些栅格轴并非 Unreal 世界 XYZ 约定。输入模型前应先查询规格：[1][2]

```text
vget /scene/occupancy/spec lingo_vis mesh
vget /scene/occupancy npy lingo_vis mesh 0 0 0 0 0
```

最后五个值依次为世界坐标原点 XYZ（厘米）、偏航角（度）及 `include_dynamic`（此处为 `0`）。按任务替换原点；全零示例固定在世界原点，并不会自动跟随相机。[1][2]

| 配置 | 局部边界，单位米（最小 → 最大） | 形状 | 分辨率 |
|---|---|---|---|
| `lingo_vis` | `(-4, 0, -6)` → `(4, 2, 6)` | `400 x 100 x 600` | 2 厘米 |
| `lingo_train` | `(-3, 0, -4)` → `(3, 2, 4)` | `300 x 100 x 400` | 2 厘米 |

`bounds` 栅格化可见组件的轴对齐包围盒，适合更快的结构预览。`mesh` 检测渲染/烘焙碰撞三角形，但缺少兼容的 CPU 三角形数据时可能回退到包围盒。是否启用碰撞并非可见性筛选条件。仅在需要动态 Actor 参与时使用 `--include-dynamic`。[1][2]

### GPU 查看器：本地共享内存与 OpenGL 显示

先启动兼容运行环境：

```bash
python example/new_features/realtime_scene_occupancy_gpu.py --camera-id 0 --method mesh --extent-m 10 --voxel-size-m 0.3 --max-frames 30
```

此示例使用 GLFW/ModernGL 进行 GPU 实例化**可视化**，并不证明服务端使用 GPU 体素化；它要求可用的图形上下文。两个查看器请求的都是 `/scene/occupancy_shared_region`，而非固定 LINGO 配置：`--extent-m` 和 `--voxel-size-m` 定义自选立方体。GPU 默认值为 10 米和 0.3 米，CPU 默认值为 20 米和 0.05 米。不要把它们的默认负载视为相同并直接比较耗时。[3]

### CPU 查看器：不打开显示窗口的单次 PNG 导出

```bash
python example/new_features/realtime_scene_occupancy.py --camera-id 0 --method bounds --extent-m 10 --voxel-size-m 0.3 --max-frames 1 --no-display --output artifacts/occupancy.png
```

CPU 查看器使用 NumPy/OpenCV 投影，而非 ModernGL。`--no-display` 仅关闭其 OpenCV 窗口，**不会**关闭 Unreal 渲染，也不能免除对可用运行环境的要求。`--output` 覆盖最新可视化 PNG，并非原始栅格数据集或 MP4 录制。`--max-points` 仅限制绘制点数，不限制服务端稠密栅格分配。[3]

除非通过 `--origin-cm X Y Z` 和/或 `--yaw-degrees` 覆盖，两个查看器每帧都会跟随相机位置和偏航角。它们手动读取共享内存的代码支持 Windows 映射和 Linux `/dev/shm`；没有 TCP 回退，也没有实现 macOS 映射路径。请求大型稠密栅格前，应先减小范围或增大体素尺寸。[2][3]

## 3. 相机采集、传输与录制

<!-- feature-media:camera -->
<div class="uz-media-grid" data-columns="2">
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/cine-focus-mqrc-demo-v4.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/cine-focus-mqrc-demo-v4.gif" alt="电影相机手动对焦演示" width="512" height="288" loading="lazy" decoding="async"></a><figcaption>电影相机手动对焦演示</figcaption></figure>
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/cine-focus-mqrc-demo.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/cine-focus-mqrc-demo.gif" alt="电影相机 MQRC 对焦演示" width="512" height="288" loading="lazy" decoding="async"></a><figcaption>电影相机 MQRC 对焦演示</figcaption></figure>
</div>
<!-- /feature-media:camera -->

完整契约见[采集传输参考](https://docs.unrealcv.org/en/latest/reference/unrealzoo_capture_transport.html)和 [Python 传输对照表](https://docs.unrealcv.org/en/latest/reference/python_client_shared_transport.html)。自动选择传输方式由高级 API/版本管理器负责，而非任意原始 `Client.request` 字符串。[4]

| 需求 | 已核查客户端源码中的行为 |
|---|---|
| RGB/法线/掩码或深度数组 | `UnrealCv_API.get_image/get_depth` 选择服务端声明支持的共享命令，否则使用传统 TCP 采集 |
| 占用数组 | `UnrealCvPlusAPI.get_scene_occupancy/get_scene_occupancy_region` 可选择共享传输或 NPY 回退 |
| 全景数组 | `get_camera_panoramic_frame` 及法线/掩码/深度帧变体要求对应共享接口；不能等价回退到文件命令 |
| 全景文件 | `capture_panoramic` 及法线/掩码/深度变体写入运行环境侧文件，并非内存帧接口 |
| LiDAR 帧辅助方法 | `get_camera_lidar_frame` 要求其共享命令；需要时使用示例中显式的 NPY 路径 |

全景采集使用等距柱状投影布局；法线、掩码及深度支持取决于运行环境。详见[全景参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/panoramic-camera.html)。[2][4]

### 使用实际的高级 API 录制

核查源码中的录制方法属于 **`UnrealCvPlusAPI`**，而非套接字客户端 `unrealcv.Client`。上游部分录制/全景片段将这些方法写在 `Client` 上；不要照搬其 API 归属假设。源码或已安装 wheel 中存在方法，也不会给运行环境增加接口。[5]

下例要求客户端提供 `unrealcv.plus_api.UnrealCvPlusAPI`，且服务端声明支持录制命令。请替换相机 `0` 和输出目录；目录位于 **Unreal 主机**，不一定是 Python 所在机器：

```python
import time
from unrealcv.plus_api import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip="127.0.0.1", resolution=(640, 360))
try:
    command = api.start_simple_recording(
        "0", "C:/recordings/scene01", 30, 5.0, ["lit", "mask"], return_cmd=True
    )
    if api.supports_command(command) is not True:
        raise RuntimeError("Recording command is unavailable or unverified")
    api.set_warmup_frames(10)
    api.start_simple_recording("0", "C:/recordings/scene01", 30, 5.0, ["lit", "mask"])
    deadline = time.monotonic() + 30
    while api.is_recording("0"):
        if time.monotonic() > deadline:
            api.stop_recording("0")
            raise TimeoutError("Recording exceeded the wait limit")
        time.sleep(0.5)
finally:
    api.client.disconnect()
```

采集前配置预热等影响时序的设置，采集后检查运行环境响应及文件。启动确认不代表帧已完整输出，也不保证得到单个编码 MP4。源码中的 `example/DataRecording/VideoRecordingPipeline.py` 仅配置变量并打印完成信息，**没有**调用 `start_simple_recording`；请使用上文的显式调用。通道、暂停/恢复、视口/电影质量控制及命名详见[录制参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/video-recording-pipeline.html)。[5]

如果只需要文档演示媒体而非多模态数据集，可选用基于 Pillow 的 `record_feature_gif.py`：

```bash
python example/new_features/record_feature_gif.py --source window --window-title "UnrealZoo" --duration 8 --fps 12 --output artifacts/feature.gif
```

`--source window` 仅支持 Windows。`screen` 需要桌面捕获后端；`unrealcv` 需要正在运行的服务端及有效相机。若缺少 `PIL`，安装 Pillow；该工具导入它，但 gym 的依赖列表未显式声明。不要将屏幕 GIF 当作同步传感器录制。[3][7]

## 4. 无人机外观与三维导航

<!-- feature-media:drone -->
<div class="uz-media-grid" data-columns="2">
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/drone_mesh_switch.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/drone_mesh_switch.gif" alt="运行时无人机模型切换" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>运行时无人机模型切换</figcaption></figure>
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/drone_3d_navigation_v3.1.4.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/drone_3d_navigation_v3.1.4.gif" alt="无人机三维飞行：避障、爬升、转向与下降" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>无人机三维飞行：避障、爬升、转向与下降</figcaption></figure>
</div>
<!-- /feature-media:drone -->

### 不重新生成 Pawn，直接修改外观

```bash
python example/new_features/drone_mesh_switch_demo.py --interval 2 --cycles 2 --render
```

此命令启动 Gym Navigation，并使用定制无人机。不加 `--render` 时仅记录终端切换日志。除非设置 `--no-reset`，关闭前会恢复 `spy`。[1][3]

| `set_app` 索引 | 外观 | 用途 |
|---|---|---|
| 0 | `spy` | 带动画模型 |
| 1 | `fpv` | 带动画模型 |
| 2 | `police` | 带动画模型 |
| 3 | `template` | 定制模板 |
| 4 | `baba` | 带动画模型 |
| 5 | `delivery` | 带动画模型 |

对于手动启动运行环境中的现有 Actor，替换实例名：

```bash
python example/new_features/cycle_placed_drone_appearances.py --host 127.0.0.1 --port 9000 --actor bp_drone_customized_C_1 --appearances 0,1,2,3,4,5 --cycles 1
```

已放置无人机循环工具还会按外观设置 Actor 缩放（索引 0、2 为 `0.2`，其余为 `1.0`），它不是只读检查工具。这类缩放后，应先刷新导航碰撞包络，再提交新目标。[3]

`vbp <actor> set_app 2` 修改存活 Pawn 的外观，同时保留控制器、物理、相机和任务状态。`set_app_mesh_path` 接受兼容的**已烘焙 Unreal 对象路径**，而非文件系统路径；外部内容必须已经加载/挂载。单个导入的 Static Mesh 不会自动获得螺旋桨动画。[1][2]

### 仅在更新后的 v3.1.4 环境中使用导航

**仅更新 Python 不够。**必须使用包含 v3.1.4 导航功能的环境包和真实的 `BP_Drone_customized` 实例。以下代码使用已经连接的套接字 `client`：[1][2]

```python
drone_id = "bp_drone_customized_C_1"
client.request(f"vbp {drone_id} set_phy 1")
print(client.request(f"vbp {drone_id} nav_update_collision"))
client.request(f"vbp {drone_id} nav_to_goal 1500 0 1500")
print(client.request(f"vbp {drone_id} get_nav_status"))
```

提交目标前先检查 `nav_update_collision`：JSON 中的 `ReturnValue` 是缩放后避障包络半径，单位为世界厘米；`-1` 表示失败。应先完成重置时的缩放/外观修改，刷新会取消正在执行的导航。目标使用 UE 世界厘米坐标（Z 向上）；应选择可达点、保持原有关闭重力的物理飞行模式，并确保障碍物阻挡其查询通道。不需要地面 NavMesh。[1]

`nav_to_goal` 返回 `ok` 只表示请求已启动，不代表到达。轮询 `get_nav_status`，直到 `Succeeded`、`Failed` 或 `Cancelled`。`nav_stop` 会先制动再取消；切换到手动 `set_move` 或策略控制前，使用 `nav_release`，并注意释放会保留动量。[1]

## 5. 角色社交动画

<!-- feature-media:social -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/social_animation.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/social_animation.gif" alt="运行时角色社交动画" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>运行时角色社交动画</figcaption></figure>
<!-- /feature-media:social -->

使用兼容的 `BP_Character` 及其已烘焙社交动画资源包，而非无人机外观系统。将 `<actor>` 替换为真实角色实例：

```text
vbp <actor> set_social_anim MakeJokes
vbp <actor> set_social_anim Reading
vbp <actor> set_social_anim SpeakOnPhone
```

输入是 **`AM_` 之后区分大小写的后缀**：`AM_MakeJokes` 应写为 `MakeJokes`。`Selfy`、`DrinkCoffe` 和 `DrinkCoffy` 等都是实际标识符，不应纠正拼写。未知或未烘焙的名称应视为错误；通用 Blueprint 调度并不能证明当前 Actor 实现了该函数或包含动画。请查询[上游完整参数列表](https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/example/new_features/README.md#5-character-social-animations)，不要自行编造名称。[1][2]

## 6. 外部 3DGS 与 PAK 内容

<!-- feature-media:3dgs -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/3dgs_dynamic_load.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/3dgs_dynamic_load.gif" alt="加载外部 3DGS 环境并使用受支持的智能体" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>加载外部 3DGS 环境并使用受支持的智能体</figcaption></figure>
<!-- /feature-media:3dgs -->

运行时加载使用的是**已经导入并烘焙**的高斯泼溅场景，不会每次重置时导入原始 PLY。烘焙时必须匹配目标 UnrealZoo 的 **引擎版本、平台、插件构建及内容依赖**；PAK 教程中的 UE5.6 示例并不保证兼容 UE5.7 运行环境。[1][2][6]

1. 在兼容的 Editor 工程中导入 3DGS 资产并创建关卡。在烘焙流程中包含所需插件、材质及依赖。
2. 使用具有唯一正数分块 ID 的 Primary Asset Label，并适当加入关卡/网格和 Blueprint 资产。按 [PAK 工作流](https://docs.unrealcv.org/en/latest/tutorials/pak-workflow.html)启用 `Use Pak File` 和 `Generate Chunks`、禁用 `Use Io Store`，并确保标签不是仅限 Editor。[6]
3. 为**相同目标平台**烘焙并打包。仅在应用支持启动时发现内容的情况下，才在启动前将生成的 PAK 复制到应用的 `Content/Paks/`；否则使用运行环境支持的挂载/扫描命令。[6]
4. 验证挂载结果及资产可见性，再加载已烘焙关卡。以下使用 Windows 主机路径和虚拟内容根目录作为示例：

```text
vset /pak/mount D:/Paks/My3DGS_Windows.pak 0
vget /pak/mounted
vset /pak/scan /Game/3dgs 1
vget /pak/assets /Game/3dgs
vset /action/game/level /Game/3dgs/custom_3dgs
```

`/pak/*` 接口是可选的 UnrealZoo 扩展，开源 UnrealCV 不保证提供。使用前检查已连接服务端的命令/帮助信息；挂载成功本身不能证明关卡及其依赖可加载。详见 [PAK 命令参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html)。[6]

| 路径类型 | 示例 | 含义 |
|---|---|---|
| 运行环境主机的文件系统 | `D:/Paks/My3DGS_Windows.pak` | 待挂载容器 |
| Unreal 关卡/包 | `/Game/3dgs/custom_3dgs` | 待激活的烘焙关卡 |
| Unreal 对象 | `/Game/MyAssets/DroneMesh.DroneMesh` | 供要求对象路径的 API 使用的网格对象 |

加载后的场景可以复用受支持的 UnrealZoo Actor、相机、观测及任务 API，但不会凭空补齐缺失 Actor、碰撞几何、导航准备条件或任务注册。实验前应在新关卡中验证这些条件。普通资产导入另见[导入自定义资产](import-custom-assets.md)。[1][2]

## 运行验证

请在目标运行环境中验证环境包内容、传感器标定与录制输出。若缺少接口，请使用兼容的运行环境或有文档依据的回退方式；更新 Python 不会增加服务端能力。

## 来源

[1] https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/example/new_features/README.md
[2] https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/CHANGELOG_v3.1.md
[3] https://github.com/UnrealZoo/unrealzoo-gym/tree/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/example/new_features
[4] https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/docs/reference/python_client_shared_transport.md
[5] https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/client/python/unrealcv/plus_api.py
[6] https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/docs/tutorials/pak-workflow.rst
[7] https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/pyproject.toml
