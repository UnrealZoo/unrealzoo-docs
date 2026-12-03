# Drone

> **Blueprint 接口依赖具体构建。** 下方表格及演示 Actor/类名保留原始 UnrealZoo 用法，不是通用 UnrealCV 指令契约。请从 `vget /objects` 获取准确 Actor 名，从匹配的地图 JSON 获取类名/资源路径。通用 `vbp` 分发器不会列出各 Actor 的 Blueprint 函数；需检查实际包的 Blueprint（仅在支持反射指令时可用 `vreflect <actor> functions`）。当前 Python 映射见 [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)，[开源与开发指令区别](unrealcv.md)。原始 `vbp` 行不是 Python，应在 UE 控制台输入或作为字符串传入 `api.client.request(...)`。

类名：BP_Drone01_C

| BP_function | 输入 | 输出 | 说明 |
| --- | --- | --- | --- |
| set_move | {x} {y} {z} {yaw} |  | 通过各轴（x、y、z、yaw）的力控制物体，取值范围为 -1 到 1 |
| set_rotation | {yaw} |  | 设置无人机在世界坐标系中的绝对旋转位置 |
| set_speed | {speed} |  | 设置智能体对象的最大速度 |
| set_interval | {value} |  | 设置模拟动画的时间间隔。value：1 ~ 1000 |
| set_acc | {acceleration} |  | 设置智能体对象的最大加速度 |
| set_phy  | {value} |  | 模拟物理，0：关闭，1：开启 |
| set_cam | {x} {y} {z} {row} {pitch} {yaw}  |  | 设置相机相对于 actor 的位姿 |
| set_viewport |  |  | 执行此命令后，Game 窗口将显示智能体的第一人称视角；再次输入该命令可将窗口切换为自由漫游视角 |
