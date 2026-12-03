# UnrealZoo

<div class="uz-lead" markdown>
面向具身智能研究的高真实感虚拟世界：从获取第一帧观测，到构建可交互的异构多智能体实验。
</div>

<div class="uz-actions" markdown>
[快速开始](getting-started.md){ .md-button .md-button--primary }
[浏览场景](scene-gallery.md){ .md-button }
[查看版本兼容性](version-compatibility.md){ .md-button }
</div>

UnrealZoo 是基于 Unreal Engine 构建的高真实感 3D 虚拟世界集合，旨在反映开放世界的复杂性与多样性。可操控对象包括人类角色、机器人、车辆和动物。

UnrealZoo 集成 [UnrealCV](https://unrealcv.org/)，提供 Python API 和工具，支持数据标注与采集、环境增强、分布式训练和智能体评测。本文档涵盖 UnrealZoo 与 UnrealZoo+ 的能力；选择环境包前，请先查看[版本兼容性指南](version-compatibility.md)。

<div class="uz-overview" markdown>
![UnrealZoo 虚拟世界与具身智能能力概览](assets/overview.png)
</div>

!!! note "我需要哪个组件？"
    **[UnrealCV+](unrealcv.md)** 负责连接 Python 与 Unreal Engine 环境；**[unrealzoo-gym](gym-interface.md)** 提供兼容 OpenAI Gym 的高层智能体—环境交互接口。本站介绍两者的使用方式，仿真代码位于 [unrealzoo-gym 仓库](https://github.com/UnrealZoo/unrealzoo-gym)。

## 先跑通一个环境

1. **选择环境包。** 确认[引擎与环境包兼容性](version-compatibility.md)，再按照[快速开始](getting-started.md)完成安装。
2. **验证交互。** 参照[用户指南](user-guide.md)运行基线与键盘控制示例。修改任务前，先核对二进制路径和环境 ID。
3. **设计实验。** 结合[场景画廊](scene-gallery.md)、[可操控对象](playable-entities.md)和 [Gym 接口](gym-interface.md)，选择世界、智能体与观测方式。

## 选择你的工作流

<div class="uz-workflows" markdown>

<section class="uz-workflow" markdown>
### 多智能体协同与追踪
研究异构团队协作与目标跟随行为。

[用户指南中的任务示例](user-guide.md) · [主动视觉追踪](active-visual-tracking.md)

**运行方式：** 基线示例自动启动环境二进制。
</section>

<section class="uz-workflow" markdown>
### 交互式导航
探索键盘控制、导航以及智能体与世界的交互。

[用户指南中的导航示例](user-guide.md) · [导航系统](navigation-system.md)

**运行方式：** 键盘控制示例自动启动环境二进制。
</section>

<section class="uz-workflow" markdown>
### RGB-D、LiDAR 与占用感知
连接环境，选择实验需要的观测模态。

[UnrealCV+ API](unrealcv.md) · [感知与运行时定制指南](perception-and-customization.md)

**运行方式：** 先确认环境包兼容性；启动方式取决于所选示例。
</section>

<section class="uz-workflow" markdown>
### MuJoCo 机器人物理
探索 Go1 与 Micro Duck 在 Unreal 渲染世界中的集成。

[MuJoCo 机器人指南](mujoco.md) · [环境包兼容性](version-compatibility.md)

**运行方式：** 此类示例需要手动启动环境二进制或 Unreal Editor。
</section>

<section class="uz-workflow" markdown>
### VLN 与 VLM 智能体
研究视觉导航、追踪，以及实时模型交互的局限。

[VLM 智能体演示](vlm-agent.md) · [VLN 基线更新](whats-new.md)

**运行方式：** 按链接资源中的模型要求完成配置。
</section>

<section class="uz-workflow" markdown>
### 运行时 MCP 智能体
连接兼容 MCP 的智能体，进行场景检查与任务控制。

[运行时 MCP 指南](runtime-mcp.md) · [支持的环境包](version-compatibility.md)

**运行方式：** 连接到已经运行的环境。
</section>

<section class="uz-workflow" markdown>
### 数据采集与标注
通过 Python 接口获取图像、掩码并控制环境，同时了解人类演示采集。

[UnrealCV+ 文档](unrealcv.md) · [人类演示](human-demonstration.md)

**运行方式：** 直接使用 API 采集时，手动启动环境二进制。
</section>

<section class="uz-workflow" markdown>
### 自定义世界与资产
选择现有场景，或根据实验需求扩展世界。

[场景画廊](scene-gallery.md) · [导入自定义资产](import-custom-assets.md) · [环境命名规范](environment-naming-convention.md)

**开始之前：** 确认场景与引擎要求。
</section>

</div>

## 为什么选择 UnrealZoo？

| 平台能力 | 研究价值 |
|---|---|
| **100+ 高真实感世界与异构智能体** | 在城市、自然、建筑与工业场景中，使用人、机器人、车辆和动物评测具身系统 |
| **具身感知** | 在同一个交互世界中组合 RGB-D、掩码、全景、LiDAR 与占用（occupancy）观测 |
| **交互式多智能体环境** | 研究导航、操作、车辆交互、追踪与异构协同 |
| **运行时可扩展性** | 加载外部 3DGS 环境、定制资产与外观，复用现有智能体与任务 API |
| **端到端智能体工作流** | 连接 Gym 策略、VLN/VLM 系统、Runtime MCP 智能体与数据采集流水线 |

具体能力取决于环境包与引擎版本。请通过[新特性](whats-new.md)了解功能背景，通过[版本兼容性](version-compatibility.md)选择环境包。

## 研究与参考

[系统架构](unrealzoo-architecture.md) · [性能指标](performance-metrics.md) · [应用](applications.md) · [更新日志](changelog.md) · [引用](citation.md)
