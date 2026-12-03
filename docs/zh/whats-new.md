# 新功能

> **UnrealZoo v3.1 在 v3.0 基础上扩展**：更快的视觉观测、3-D 感知、物理驱动机器人、运行时智能体定制，以及外部打包环境。

> **Windows、Linux、macOS 二进制包均已发布。** 各平台及渠道的补丁版本可能不同，请按[快速开始](getting-started.md)选择实际包。

需要具体操作步骤时，阅读[感知与运行时定制](perception-and-customization.md)、[MuJoCo 机器人](mujoco.md)和[运行时 MCP](runtime-mcp.md)。

## v3.1 功能更新

| 功能 | 状态 | 说明 |
|------|------|------|
| **更快的 UnrealCV 捕获** | ✅ 增强 | 标准相机捕获吞吐达 **2K 下 53.46 FPS**、**4K 下 29.59 FPS**（最高 6.31×）；序列化端到端采集平均 **2K 下 22.40 FPS**、**4K 下 16.25 FPS** |
| **LiDAR 观测** | ✅ 新增 | XYZI 点云观测，附带操控者控制的街景建图示例 |
| **占用体素观测** | ✅ 新增 | LINGO 兼容的布尔占用网格，支持边界与网格两种模式 |
| **扩展全景观测** | ✅ 新增 | 扩展的全景模态，用于具身感知与数据集采集 |
| **[共享内存观测传输](https://docs.unrealcv.org/en/latest/reference/unrealzoo_capture_transport.html)** | ✅ 新增 | 低延迟访问原始相机与占用观测 |
| **[运行时反射](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/runtime-reflection.html)** | ✅ 新增 | 基于 JSON 的检查、属性访问与函数调用（针对支持的 Unreal 对象） |
| **[电影相机控制](https://docs.unrealcv.org/en/latest/reference/cine_camera.html)** | ✅ 新增 | 物理相机设置、手动对焦控制与派生内参 |
| **[MQRC 捕获](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/mqrc-rendering.html)** | ✅ 新增 | 高质量光照捕获，支持显式渲染与后处理控制 |
| **MuJoCo 机器人物理** | ✅ 新增 | Go1 运动与视觉跑酷，以及预训练 Micro Duck 双足控制 |
| **运行时无人机视觉定制** | ✅ 新增 | 在五个可直接使用的内建模型间切换（带动画螺旋桨）、使用模板外观，或加载兼容外部 Static Mesh（无需重生） |
| **[三维无人机导航](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/new_features/README.md)** | v3.1.4 | 目标导向飞行，支持避障、平滑路径、自动朝向，以及缩放后的碰撞包络更新；**必须使用包含该功能的更新版 v3.1.4 环境包** |
| **社交动画** | ✅ 新增 | 运行时选择新打包的派对、日常与车内角色动画 |
| **外部 3DGS 环境** | ✅ 新增 | 动态加载用户打包的 3DGS 资产，复用 UnrealZoo 智能体、相机与任务 API |
| **Runtime MCP** | ✅ 新增 | 将 MCP 兼容智能体连接到运行中的 UnrealZoo 环境，用于场景检查与任务控制 |

[v3.1 更新日志](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/doc/CHANGELOG_v3.1.md) · [v3.1 新功能指南](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/new_features/README.md) · [UnrealCV+ 文档](https://docs.unrealcv.org/en/latest/unrealcv_plus/index.html)

> **指令参考：** 完整指令列表见 [UnrealCV+ 指令参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html)。Python 方法存在不代表所连接二进制包具备相应能力。

## v3.0 核心更新

> **UnrealZoo v3.0 已发布。** 该版本带来异构多智能体协同、开箱即用的交互系统和 UnrealCV+ 插件的全面升级。

| 功能 | 状态 | 说明 |
|------|------|------|
| **异构多智能体协同** | ✅ 发布 | 地面 + 无人机编队跟随（UE 内置导航 / Python 外部导航 API 示例） |
| **模板化智能体生成** | ✅ 发布 | 运行时动态智能体生成，支持混合类别 |
| **增强交互系统** | ✅ 发布 | 开门 / 车辆进出 / 拾取 / 蹲伏 / 跳跃 / 攀爬，带 API-键盘映射 |
| **NavMesh 路径规划** | ✅ 发布 | 通过 API 计算最短路径航点，支持自主智能体导航控制与航点导出 |
| **VLN 基线示例** | ✅ 新增 | 集成 Uni-NaVid、ViNT/NoMaD、StreamVLN，通过共享 `env.step()` 示例接入，详见 [VLN 基线说明](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/VLN_Baseline/README.md) |

## 版本与环境包兼容性

| 代码分支 | 二进制包 | UE 版本 | 状态 | 推荐用途 | 下载 |
|---|---|---|---|---|---|
| **v3.1** | 最新 UE5.7 完整包 | 5.7 | **当前 / 推荐** | 最新感知、Go1、Runtime MCP、定制与外部 3DGS 功能 | [ModelScope](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files) · [Hugging Face](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5) |
| **v3.0** | UE5.6 完整包 | 5.6 | 上一稳定版 | 多智能体任务与既有 v3.0 工作流 | [ModelScope](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/tree/master/UnrealZoo_UE5_6_v3.0.0) |
| **v2.0** | UE5 / UE4 演示包 | UE5 / UE4 | 遗留 | 兼容旧教程与演示场景 | [UE5 包](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files) · [UE4 包](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/files) |

推荐的 v3.1 UE5.7 完整包约 **70 GB**；以实际平台包和所包含功能为准。

## 开发历史

### 2024-12：论文发布
- 论文：[UnrealZoo: Enriching Photo-realistic Virtual Worlds for Embodied AI](https://arxiv.org/abs/2412.20977)
- 网站：[unrealzoo.github.io](https://unrealzoo.github.io/)
- 场景文档：[场景画廊](scene-gallery.md)，已从 Notion 迁移。

### 2025-01：UE5.6 完整环境包
- 100+ 场景、67GB 完整包
- Chaos 物理系统（车辆、碰撞、爆炸、火焰）
- 物体交互系统（拾取/放下）
- 外观切换系统（操控者/动物类别合并）
- 跨平台二进制支持（Win/Mac/Linux 自动配置）
- ModelScope 中国镜像（高速下载通道）

### 2026-04：v3.0 正式发布
- 异构多智能体协同
- 模板化智能体生成
- 完整增强交互系统演示代码（API-键盘映射）
- NavMesh 路径规划与任务应用演示代码
- UnrealCV+ 插件全面升级

### 2026：v3.1 功能更新
- 更快的 UnrealCV 视觉观测与录制工作流
- LiDAR 与占用体素观测
- MuJoCo 机器人仿真示例（Go1 与 Micro Duck）
- 用户打包 3DGS 环境支持
- 运行时无人机视觉定制，支持带动画螺旋桨的内建模型与外部 Static Mesh
- 扩展角色社交动画

[查看 v3.1 更新日志](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/doc/CHANGELOG_v3.1.md)
