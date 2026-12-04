# MuJoCo 机器人控制

使用 UnrealZoo 内部的 MuJoCo 物理仿真控制 Go1、G1 和 MicroDuck，由 Unreal Engine 提供场景几何与渲染。本指南依据 [unrealzoo-gym v3.1](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/README.md)，核对的提交为 `01f56d4180c8dba2f5ca65430a61cb59e76b2ba0`。上游示例要求兼容的 **UnrealZoo v3.1.1 打包程序**或启用 UnrealCV 的编辑器项目；Python 源码标签与打包程序版本不能混为一谈。

## 架构与适用范围

- MuJoCo 在 UE 运行时内部计算机器人动力学并执行关节控制，而不是在独立的 Python MuJoCo 仿真器中运行。UE 提供渲染、相机以及地形与碰撞查询。安装 Python MuJoCo 软件包不会为旧版打包程序添加这些能力。
- 运行时环境负责地形与碰撞查询；共享协调器负责同步批量步进和共享道具；各机器人适配器负责关节、执行器、观测及可视组件映射。详见[架构说明](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/docs/ARCHITECTURE.md)。
- `UnrealCvMujocoBase` 负责进程启动、UnrealCV 连接和仿真启动前的物理配置，`UnrealCvMujocoEnv` 提供单机器人生命周期管理。这条路径与图像观测及导航的基础环境相互独立。
- 基础 Gym 桥接环境返回**零奖励，且不触发终止**。运动演示不等于完整的强化学习任务：需要自行添加任务奖励、重置与回合规则。

## 支持的机器人与策略

<!-- feature-media:robots -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_microduck.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_microduck.gif" alt="Micro Duck 预训练运动控制" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>Micro Duck 预训练运动控制</figcaption></figure>
<!-- /feature-media:robots -->

| 使用方式 | 实际策略与接口 |
| --- | --- |
| Go1 运动控制 | ONNX 速度策略，输出 12 个关节动作。下载工具提供 `go1_velocity` 和 `go1_rough_velocity`；统一演示默认使用速度策略。 |
| G1 运动控制 | Unitree G1 29 自由度速度策略，策略输入维度为 480，动作维度为 29。 |
| MicroDuck 运动控制 | 官方策略使用 61 维观测、14 维动作。统一演示根据指令在行走与站立策略之间切换。 |
| Go1 视觉跑酷 | 独立的循环策略检查点：48 维本体感知、48×64 深度图与循环状态。策略以 50 Hz 控制，带延迟的深度观测以 10 Hz 提供。 |
| MicroDuck 技能与混合场景 | 行走、站立／身体姿态、坐下／起立、地面拾取、左／右踢球和前滚翻；使用专门的批量脚本，不是单机器人演示的模式选项。 |

### 检查点与许可

源码树中的默认策略路径位于 `example/mujoco/policies/`；运行示例需要源码检出，不能仅安装发行包。请确认实际检查点文件已就位。Go1 下载工具从 Hugging Face 的 `robomotic/mjlab-policies` 获取文件，默认跳过已存在的文件，除非指定 `--force`。它使用远端 `main`，并未固定不可变的模型版本；下载操作既不授予使用许可，也不校验文件完整性。复用前请审查模型发布者的条款，并记录实际下载的文件，以便复现实验。

- [G1 策略来源](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/policies/g1/velocity/README.md)：Unitree `unitree_rl_lab` 提交 `4960b84732b0c2ec593dccbfe963fda1bcd7b1e3`，采用 Apache-2.0 许可。
- [跑酷策略来源](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/policies/parkour/go1/README.md)：Robot Parkour Learning 提交 `5e1f4136f7fec9dac2741add63ca58d32090666f`，采用 MIT 许可；包含 `model_674000.pt`、配置、来源哈希以及独立隔离的上游推理运行时。
- [MicroDuck 策略来源](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/policies/microduck/README.md)：Pollen Robotics `daemon-v0.10.0`，代码与策略采用 Apache-2.0 许可。机器人三维模型另有 `microduck_rl` 所述的 Creative Commons BY-SA-NC 条款，重新分发打包程序前必须审查。

只加载可信检查点，尤其是 PyTorch `.pt` 文件。替换策略必须匹配机器人的观测／动作约定、关节顺序、归一化方式与控制频率；任意 ONNX 模型不能直接替换使用。

## 前置条件与安装

1. 按[快速开始](getting-started.md)获取兼容的打包环境或编辑器项目，其中必须包含机器人蓝图与 MuJoCo 指令支持。连接配置见 [UnrealCV](unrealcv.md)。
2. 使用独立环境中的 **Python 3.9 或更新版本**。上游基础依赖包括 `gym==0.10.9`、`unrealcv==1.3.2`、`onnxruntime`、`numpy`、`opencv-python` 和 `pynput`。本指南使用现有 Gym 的四返回值接口，不是 Gymnasium 的五返回值接口。
3. 在 `unrealzoo-gym` 仓库根目录安装基础包。跑酷所需的 PyTorch 运行时通过可选依赖安装：

```bash
python -m pip install -e .
python -m pip install -e '.[mujoco-training]'
python -m pip check
```

第二条命令用于跑酷，普通 ONNX 策略回放不需要它。可选依赖声明为 `torch>=1.12`；必要时请自行选择适合本机的 PyTorch 构建。统一 ONNX 辅助类明确使用 `CPUExecutionProvider`；跑酷默认使用 `--device cpu`，在兼容的 PyTorch/CUDA 环境中可选择 `--device cuda:0`。UE 渲染仍需要合适的图形运行环境。键盘控制需要输入权限，可选的深度面板需要图形显示会话。

如果缺少 Go1 默认检查点，请在连接前下载：

```bash
python example/mujoco/tools/download_go1_policy.py --name go1_velocity
```

如需可选的粗糙地形检查点，请下载并显式选择：

```bash
python example/mujoco/tools/download_go1_policy.py --name go1_rough_velocity
python example/mujoco/mujoco_robot_demo.py go1 checkpoint --policy example/mujoco/policies/go1/rough_velocity/policy.onnx --command-vx 0.5 --duration 20
```

第二条命令需要下文所述的 UE 会话已经运行。源码核对并不能证明下载服务可用、策略效果良好或硬件性能达标。

## 启动与单机器人控制

<!-- feature-media:control -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_keyboard.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_keyboard.gif" alt="UnrealZoo 中的 Go1 键盘控制" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>UnrealZoo 中的 Go1 键盘控制</figcaption></figure>
<!-- /feature-media:control -->

### 连接手动启动的环境

启动 **v3.1.1** 打包程序，加载具有可用碰撞几何的地图，并等待 UnrealCV 在 `127.0.0.1:9000` 监听。也可以在兼容项目中启动编辑器内运行（PIE）。将 Camera 0 放在合适的地面上方：演示默认在其前方生成所选机器人，并将机器人安置到碰撞几何上。**每次只运行一个控制器**，在仓库根目录执行：

```bash
python example/mujoco/mujoco_robot_demo.py go1 keyboard --host 127.0.0.1 --port 9000
```

I/K 前进／后退，J/L 转向，Space 停止，X/Esc 退出。将 `go1` 替换为 `g1` 或 `microduck`，即可使用对应策略：

```bash
python example/mujoco/mujoco_robot_demo.py g1 keyboard --host 127.0.0.1 --port 9000
python example/mujoco/mujoco_robot_demo.py microduck keyboard --host 127.0.0.1 --port 9000
```

以上命令是不同选择，不应同时运行。若要使用固定速度指令而非键盘输入：

```bash
python example/mujoco/mujoco_robot_demo.py go1 checkpoint --host 127.0.0.1 --port 9000 --command-vx 0.5 --command-vy 0.0 --command-yaw 0.0 --duration 20
```

`checkpoint` 表示持续回放预训练策略，不是训练。`--duration 0` 表示一直运行到主动停止；默认 `--warmup 1.0` 会在开始时发送零指令。使用 `--actor NAME` 复用已有机器人，或用 `--keep-actor` 保留演示生成的机器人。清理时只删除该演示拥有的机器人；连接编辑器不会取得编辑器进程的所有权。

### 自动启动打包环境

上述命令行只负责连接。若要启动并管理进程，请通过 Python 接口传入 `setting_file` 与 `launch=True`。自带的 `Mujoco/SuburbNeighborhood_Day.json` 当前填写了 **Windows v3.1.1** 可执行文件、**Linux v3.0.0** 可执行文件，以及 macOS 占位路径。不能将此配置理解为已经验证的跨平台 MuJoCo 发行支持。在 Linux/macOS 上，应提供指向真实兼容可执行文件的配置；安装 Python 依赖无法补齐缺失的打包版本。

对于自带的 Windows 目录结构，在 PowerShell 中将 `UnrealEnv` 设为包含解压后环境文件夹的目录（请替换示例路径）：

```powershell
$env:UnrealEnv = 'I:/UnrealProject/UnrealZoo_UE5_7/Binaries'
```

在同一环境中运行以下 Python 示例。它在 `reset()` 时启动程序，在模型编译前配置 G1，并在结束时关闭自己启动的进程：

```python
import gym_unrealcv

env = gym_unrealcv.make_mujoco_env(
    "g1",
    setting_file="Mujoco/SuburbNeighborhood_Day.json",
    launch=True,
    physics_config={"timestep": 0.002, "control_decimation": 10},
)
try:
    observation = env.reset()
    print(env.observation_space, env.action_space)
finally:
    env.close()
```

此初始化检查不执行学习得到的策略。不提供配置文件时，接口默认连接已有服务；显式设置 `launch=False` 也会选择连接模式。详见[实际配置文件](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/setting/Mujoco/SuburbNeighborhood_Day.json)与[物理配置指南](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/docs/PHYSICS.md)。

## Gym 接口与物理配置

基础接口使用 `observation = env.reset()` 和 `observation, reward, done, info = env.step(action)`。请用兼容策略生成动作；随机采样动作只能检查接口，不能证明运动稳定。编写策略循环时，可通过 `env.unwrapped.set_command([vx, vy, yaw_rate])` 设置速度指令。

物理参数在**机器人生成之后、MuJoCo 模型编译之前**应用。重新配置需要停止并重新创建仿真。运行时 `physics_config` 的优先级高于机器人专属配置，后者又高于公共配置与默认值。支持的参数包括 `timestep`、`control_decimation`、`gravity`、`solver_iterations`、关节阻尼／转子惯量／摩擦损耗缩放、几何摩擦缩放与执行器力限缩放。

控制周期为 `timestep * control_decimation`：Go1 和 MicroDuck 默认为 `0.005 * 4`，G1 为 `0.002 * 10`，均为 20 ms。单独修改其中一个参数会改变策略时序；修改命令行 `--hz` 只会改变循环节奏，不会修改已编译的物理配置。调整前请阅读[物理配置细节](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/docs/PHYSICS.md)，不要凭假定的策略频率调参。

## Go1 视觉跑酷

<!-- feature-media:parkour -->
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour.gif" alt="Go1 跑酷：第三人称与深度视图" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>Go1 跑酷：第三人称与深度视图</figcaption></figure>
<div class="uz-media-grid" data-columns="2">
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour_third_person.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour_third_person.gif" alt="Go1 跑酷：第三人称视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Go1 跑酷：第三人称视图</figcaption></figure>
<figure class="uz-demo uz-media-card"><a class="uz-media-frame" href="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour_depth.gif"><img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-gym/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/doc/figs/new_features/mujoco_go1_parkour_depth.gif" alt="Go1 跑酷：深度观测" width="480" height="270" loading="lazy" decoding="async"></a><figcaption>Go1 跑酷：深度观测</figcaption></figure>
</div>
<!-- /feature-media:parkour -->

先安装 PyTorch 可选依赖。以下离线检查会加载检查点并进行推理，不需要运行 UE 服务：

```bash
python example/mujoco/parkour/demo.py --self-test --device cpu
```

随后启动兼容、启用渲染的 UE 会话，并运行：

```bash
python example/mujoco/parkour/demo.py --host 127.0.0.1 --port 9000 --camera-id auto --vx 1.0 --command-ramp 0 --device cpu
```

相机选择器优先使用所控制 Go1 的 FusionCamSensor，仅在必要时创建临时后备相机。`--preserve-attached-camera-pose` 会保留蓝图设置的外参。I/K、J/L、Space 与 X/Esc 分别用于移动、转向、停止和退出。**Windows 下**默认按住按键才移动，`--keyboard-mode latch` 会保持上一次指令，R 可重置循环状态。**Linux/macOS（POSIX）下**，终端按键指令会持续生效，直到输入新指令或按 Space 停止；松开按键不会停止运动，R 重置尚未实现，指定 `--keyboard-mode hold` 也不会提供 Windows 式的松键检测。

使用 `--no-visualize-observation` 可关闭原始／处理后深度的实时面板。诊断图像保存到 `artifacts/mujoco/parkour_observation_debug`。仍然需要渲染与深度输出：关闭面板不代表支持 NullRHI。参数解析器要求 `--policy-hz 50`，不要通过修改它来补偿渲染速度不足。

该检查点针对离散跑酷障碍训练，**并非针对任意连续楼梯训练**。实际效果取决于相机外参、深度比例与延迟、碰撞保真度、关节顺序和训练分布。台阶可能需要细致的 StaticMesh/Box 碰撞，粗糙的 Landscape 高度场可能抹去踏步。详见[跑酷指南](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/docs/PARKOUR.md)与[检查点说明](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/policies/parkour/go1/README.md)。

## 多机器人场景

这些脚本直接使用通用批量协议；上游架构仍将迁移到 `UnrealCvMujocoBatchEnv` 列为后续工作。它们并不是单一、完整的多机器人物理世界。

运行 MicroDuck 技能演示前，在 PIE 或对应打包地图中打开 `/Game/SchoolGym/Maps/SchoolGymDay`，保留场景中预先放置的四个球：

```bash
python example/mujoco/scenarios/schoolgym.py --host 127.0.0.1 --port 9000 --ducks 7 --vx 0.36 --duration 0
```

七个策略演示前文所列技能。脚本复用这些球，只删除自己生成的机器人。DowntownWest 展示要求球的名称分别为 `StaticMeshActor_4`、`StaticMeshActor_6` 和 `StaticMeshActor_8`：

```bash
python example/mujoco/scenarios/downtown_showcase.py --host 127.0.0.1 --port 9000 --duration 0
```

它运行五个 MicroDuck 和两个 Go1，通过同步独立世界、共享动态球状态与跨世界运动学代理实现互动。也可以运行领航跟随演示，其中包含一个 Go1 和三个 MicroDuck：

```bash
python example/mujoco/scenarios/downtown_follow.py --host 127.0.0.1 --port 9000 --duration 0
```

X、Esc 或 Ctrl+C 可结束场景并清理生成的机器人。修改地图或机器人名称前，请阅读[场景配置说明](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/mujoco/docs/SCENARIOS.md)。

## 训练与运行时限制

若需训练而不是回放，请使用独立的 [Go1 PPO 指南](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/example/rl/locomotion/README.md)。`train_go1_ue.py` 使用 UE 内部 MuJoCo 产生的状态转移进行学习，全新训练会随机初始化策略网络与价值网络。它要求单独固定的 Python 3.11、PyTorch、RSL-RL 环境及 MJLab 源码；基础包的可选依赖**不能替代**这一运行时。

UE 训练器在 CPU 上步进各自独立的 MuJoCo 模型，神经网络策略可在 CPU 或 CUDA 上运行。NullRHI 只移除渲染，不会将物理计算移出 CPU。第二版任务要求匹配的插件端点，且仅面向静态场景，不包含共享动态道具、机器人之间的碰撞或视觉强化学习。独立的 `train_go1.py` 原生 MJLab/MuJoCo Warp 基线不是 UE 训练，其吞吐量或检查点兼容性不能推及 UE。扩容前请实测步进与重置能力；本指南不承诺通用实时速率或固定 GPU 数量。

## 故障排查

| 现象 | 检查方法 |
| --- | --- |
| 连接被拒绝或超时 | 启动正确的打包程序／PIE，等待地图加载，核对主机与端口以及 UnrealCV 可用性，停止其他控制器。 |
| 缺少蓝图或 MuJoCo 指令不受支持 | 核对打包资产与内嵌插件版本。更新 Python 中的 `gym_unrealcv` 或 `unrealcv` 不会更新打包的 UE 插件。 |
| 检查点缺失或维度不兼容 | 检查源码树中的策略路径、下载结果、观测／动作布局和策略来源。Go1/G1 使用 `--policy`，MicroDuck 使用 `--walking` 与 `--standing`。 |
| 机器人摔倒或生成位置异常 | 将 Camera 0 放在碰撞几何上方，或同时提供 `--spawn-x`、`--spawn-y`、`--spawn-z` 三个坐标（UE 厘米）；修改策略增益前先核对关节映射与物理／控制频率。 |
| 跑酷深度异常或无法上楼梯 | 检查原始／处理后深度、相机姿态、`--depth-scale`、延迟和碰撞保真度。可用 `--self-test` 区分检查点加载问题与 UE 集成问题，但它不验证相机或地形。 |
| 自动启动失败 | 检查 `UnrealEnv`、配置中的平台专属可执行文件、权限与实际版本。自带 Linux/macOS 路径不代表兼容版本已发布。 |
| 键盘或面板不可用 | 使用具备输入／显示权限的会话；统一演示可选择固定指令的 `checkpoint` 模式，跑酷可用 `--no-visualize-observation` 关闭面板。 |

源码兼容性并不代表运行成功。请在目标环境中验证检查点推理、相机观测、碰撞与硬件性能；具体配置和诊断方法见相应上游指南。
