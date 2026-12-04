# 导航系统

> **Blueprint 接口依赖具体构建。** 下方表格及演示 Actor/类名保留原始 UnrealZoo 用法，不是通用 UnrealCV 指令契约。请从 `vget /objects` 获取准确 Actor 名，从匹配的地图 JSON 获取类名/资源路径。通用 `vbp` 分发器不会列出各 Actor 的 Blueprint 函数；需检查实际包的 Blueprint（仅在支持反射指令时可用 `vreflect <actor> functions`）。当前 Python 映射见 [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)，[开源与开发指令区别](unrealcv.md)。原始 `vbp` 行不是 Python，应在 UE 控制台输入或作为字符串传入 `api.client.request(...)`。

环境中提供两种控制智能体移动的方式。其一，通过 `set_move` 函数对智能体进行逐步控制，该方式不依赖额外插件，但需要开发者通过外部代码自行管理移动策略；其二，利用 UE 引擎内置的导航网格构建导航系统，实现智能体的自主移动。环境已集成这两种控制方式。将 BP 函数调用进行逐步控制与导航系统控制相结合，可有效利用导航系统控制次级智能体，同时对主控智能体采用逐步控制。这种组合方式具有诸多优势，例如在多智能体场景中提升环境帧率，以及对主控智能体实现更高精度的控制。

## 带导航系统的 BP_functions

| BP_function | input | output | help |
| --- | --- | --- | --- |
| nav_to_goal | {x} {y} {z} |  | 为智能体分配导航目标，利用 NavMesh 和 AI-controller 内置插件自动控制其移动，通过最短路径到达目标。（目标在环境中必须可达。） |
| nav_to_target | {target_object} {distance} |  | 将当前智能体分配到 target_object，利用 NavMesh 和 AI controller 动态跟随 target_object，并在距其指定距离处停下 |
| nav_random |  |  | 控制智能体随机游走 |
| generate_nav_goal |  | { "nav_goal": "X=0.00 Y=0.00 Z=0.00" } | 在智能体周围生成可达的目标位置，并返回该位置。 |

## 示例

<figure class="uz-doc-figure"><img src="../assets/2bc5a3e693fc.png" alt="导航系统示例" width="1400" height="998" loading="lazy" decoding="async"></figure>

<figure class="uz-doc-figure"><img src="../assets/578bc19e9113.png" alt="地面被 Nav mesh 覆盖（绿色区域），进一步利用 navmesh modifier 将该区域分割成不同颜色（仅在道路清晰可见的场景中）：智能体将优先使用粉色区域执行行人导航任务，而蓝色区域将优先用于驾驶导航任务。" width="1400" height="1006" loading="lazy" decoding="async"><figcaption>地面被 Nav mesh 覆盖（绿色区域），进一步利用 navmesh modifier 将该区域分割成不同颜色（仅在道路清晰可见的场景中）：智能体将优先使用粉色区域执行行人导航任务，而蓝色区域将优先用于驾驶导航任务。</figcaption></figure>
