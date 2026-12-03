# Animal

> **Blueprint 接口依赖具体构建。** 下方表格及演示 Actor/类名保留原始 UnrealZoo 用法，不是通用 UnrealCV 指令契约。请从 `vget /objects` 获取准确 Actor 名，从匹配的地图 JSON 获取类名/资源路径。通用 `vbp` 分发器不会列出各 Actor 的 Blueprint 函数；需检查实际包的 Blueprint（仅在支持反射指令时可用 `vreflect <actor> functions`）。当前 Python 映射见 [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)，[开源与开发指令区别](unrealcv.md)。原始 `vbp` 行不是 Python，应在 UE 控制台输入或作为字符串传入 `api.client.request(...)`。

类名：BP_animal_C

| BP_function | input | output | help |
| --- | --- | --- | --- |
| set_move | {angular} {velocity} |  | 使用角度和线速度控制对象进行单步移动 |
| nav_to_goal | {x} {y} {z} |  | 为智能体分配导航目标，并借助 NavMesh 与 AI-controller 内置插件自动控制其沿最短路径到达目标（目标必须在环境中可达） |
| nav_random |  |  | 控制智能体随机游走 |
| set_speed | {speed} |  | 设置智能体对象的最大速度 |
| set_interval | {value} |  | 设置模拟动画的时间间隔，value：1 ~ 1000 |
| set_acc | {acceleration} |  | 设置智能体对象的最大加速度 |
| set_phy | {value} |  | 模拟物理，0：关闭，1：开启 |
| set_app | {id} |  | 设置智能体对象的外观，id：0~27 |
