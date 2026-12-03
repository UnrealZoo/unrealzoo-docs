# Gym 接口

> **v3.1 源码契约：** Python >=3.9，项目固定 **Gym 0.10.9** 和 **unrealcv 1.3.2**。采用旧版四返回值 Gym API，并非 Gymnasium：`reset()` 返回观测，`step()` 返回 `(obs, reward, done, info)`。任务环境提供**按智能体排列的动作空间列表**，每个受控智能体应传入一个动作。环境名不会自动选择动物；须在首次 reset 前设置 `env.unwrapped.agents_category`。已注册不代表所有地图/模态组合均能运行。参阅[注册源码](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/__init__.py)、[智能体观测实现](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)和[安装指南](getting-started.md)。初次运行优先用 Color/Mask/Depth；其他模态需按任务和构建验证。

> 📌 Gym_unrealcv 是一个 Python 库，提供 Unreal Engine（UE4/UE5）与 OpenAI Gym 的集成接口，支持使用 Unreal Engine 和 UnrealCV 创建强化学习环境。

## 1. 安装

在源码文件夹中使用 pip 安装 gym_unrealcv：

```bash
python -m pip install -e .
```

## 2. 创建环境

使用 `gym.make()` 函数并传入目标环境的 ID 即可创建环境。例如：

```python
import gym 
import gym_unrealcv
env = gym.make('UnrealTrack-SuburbNeighborhood_Day-ContinuousMask-v0') # build an environment
from gym_unrealcv.envs.wrappers import configUE, augmentation
env = configUE.ConfigUEWrapper(env, resolution=(240, 240), comm_mode='tcp')
env = augmentation.RandomPopulationWrapper(env, num_min=2, num_max=2)
# Environment Name: Unreal{Task}-{Scene_Name}-{Action Space}{Observation Space}-{version}
```

本节介绍 UnrealZoo-Gym 中环境实例的命名约定。理解此格式对于正确初始化训练环境至关重要。

### 📝 命名格式

```plain text
Unreal{task}-{MapName}-{ActionSpace}{ObservationType}-v{version}
```

### 📊 参数参考

#### {task} - 任务类型

- Track - 视觉跟踪任务（跟随移动目标）
- Navigation - 导航任务（到达目的地）
- Rendezvous - 多智能体会合任务
- Rescue - 搜索与救援任务

#### {ActionSpace} - 动作空间

- Discrete - 离散动作空间（预定义动作）
- Continuous - 连续动作空间（直接控制值）
- Mixed - 混合动作空间（支持交互动作：拾取、放下、攀爬等）

#### {ObservationType} - 观测类型

- Color - RGB 彩色图像
- Depth - 深度图
- Rgbd - RGB + 深度组合
- Gray - 灰度图像
- CG - 计算机图形渲染
- Mask - 对象分割掩码
- MaskDepth - 掩码 + 深度组合
- ColorMask - 颜色 + 掩码组合
- Pose - 智能体位姿（位置 + 旋转）

### 💡 使用示例

以下是一些常见的环境配置：

#### 示例 1：基础视觉跟踪

```python
import gym
import gym_unrealcv

# Visual tracking with continuous control, RGB observation
env = gym.make('UnrealTrack-track_train-ContinuousColor-v0')

# Same task with discrete actions
env = gym.make('UnrealTrack-track_train-DiscreteColor-v0')
```

#### 示例 2：带交互动作的导航

```python
# Navigation with mixed action space (supports pick/drop/climb)
env = gym.make('UnrealNavigation-Demo_Roof-MixedColor-v0')

# Navigation with RGB-D observation
env = gym.make('UnrealNavigation-Old_Town-MixedRgbd-v0')
```

#### 示例 3：带位姿的动物跟踪

```python
# Track an animal with pose observation instead of images
env = gym.make('UnrealTrack-Greek_Island-ContinuousPose-v0')
env.unwrapped.agents_category = ['animal']
# Registered Pose example only; verify observation support for this task/build.
```

### 🗺️ 可用地图名称

请参阅[场景画廊](scene-gallery.md) 获取可用地图及其支持任务的完整列表。

> 📌 提示：如需拾取物体、攀爬或进入车辆等交互动作，请使用 Mixed 动作空间。只有 Mixed 支持这些高级交互。

### 🔄 版本号

v3.1 为任务地图注册 `v0`–`v6`，初次运行使用 `v0`。`RandomPopulationWrapper` 为 `track_train` **和** `FlexibleRoom` 配置增强所需的 Actor、光源及纹理列表；其他地图的高 reset 变体可能缺少所需资源。已注册 ID 不代表实际增强功能可用。

## 3. 与环境交互

使用 `step()` 和 `reset()` 方法与环境交互。`step()` 方法接收一个动作，返回观测、奖励、完成标志（指示回合是否结束）以及 info（额外信息，可用于调试）。`reset()` 方法将环境重置为初始状态并返回初始观测。

```python
obs = env.reset() # reset the environment and get the initial observation

actions = [space.sample() for space in env.action_space]  # one action per agent

# take the action and get the reward and new observation from the environment
obs, reward, done, info = env.step(actions)
```

## 4. 渲染环境

如需可视化环境，可使用 `render()` 方法，或使用 `cv2.imshow()` 方法可视化观测数据。

```python
import cv2

img = env.render(mode='rgb_array')
# OpenCV expects BGR; do not swap channels before cv2.imshow.
cv2.imshow('show', img)

obs, rewards, done, info = env.step(actions)
cv2.imshow('show', obs[0])
cv2.waitKey(1)
```

## 5. 关闭环境

完成环境使用后，使用 `close()` 方法关闭：

```python
env.close()
```

## 6. 工具包

此外还提供若干 wrapper，可用于以各种方式修改环境，包括在启动时配置 UE 二进制文件、控制模拟时间、设置提前结束条件、随机化种群。

### Wrappers

此外还提供若干 wrapper，可用于以各种方式修改环境。

#### ConfigUE

- ConfigUEWrapper 用于配置 Unreal Engine 二进制文件的启动设置，可设置 Unreal Engine 环境的各种参数，如离屏渲染、观测分辨率、通信协议、docker 等。

```python
from gym_unrealcv.envs.wrappers import configUE 
env = configUE.ConfigUEWrapper(env, docker=False, resolution=(160, 160), display=None,
                         offscreen=False, use_opengl=False, nullrhi=False, 
                         gpu_id=None, sleep_time=5, comm_mode='tcp')
```

#### TimeDilation

- TimeDilationWrapper 用于控制 Unreal Engine 环境中模拟的速度，适用于为不同任务模拟各种 FPS 情况。

```python
from gym_unrealcv.envs.wrappers import time_dilation
env = time_dilation.TimeDilationWrapper(env, reference_fps=30, update_steps=60) 
```

#### EarlyDone

- EarlyDoneWrapper 用于根据特定条件提前结束回合。用户可为不同任务修改源代码。该 wrapper 适用于防止回合运行时间过长。

#### RandomPopulation

- RandomPopulationWrapper 使用指定数量的智能体随机填充环境：
