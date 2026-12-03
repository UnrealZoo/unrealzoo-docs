# 环境命名规范

> **v3.1 源码契约：** Python >=3.9，项目固定 **Gym 0.10.9** 和 **unrealcv 1.3.2**。采用旧版四返回值 Gym API，并非 Gymnasium：`reset()` 返回观测，`step()` 返回 `(obs, reward, done, info)`。任务环境提供**按智能体排列的动作空间列表**，每个受控智能体应传入一个动作。环境名不会自动选择动物；须在首次 reset 前设置 `env.unwrapped.agents_category`。已注册不代表所有地图/模态组合均能运行。参阅[注册源码](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/__init__.py)、[智能体观测实现](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)和[安装指南](getting-started.md)。初次运行优先用 Color/Mask/Depth；其他模态需按任务和构建验证。

本页介绍 UnrealZoo-Gym 中环境实例的命名规范。理解该格式对于正确初始化训练环境至关重要。

## 📝 命名格式

```plain text
Unreal{task}-{MapName}-{ActionSpace}{ObservationType}-v{version}
```

## 📊 参数说明

### {task} - 任务类型

- Track - 视觉跟踪任务（跟随移动目标）
- Navigation - 导航任务（到达目的地）
- Rendezvous - 多智能体会合任务
- Rescue - 搜索与救援任务

### {ActionSpace} - 动作空间

- Discrete - 离散动作空间（预定义动作）
- Continuous - 连续动作空间（直接控制值）
- Mixed - 混合动作空间（支持交互动作：拾取、放下、攀爬等）

### {ObservationType} - 观测类型

- Color - RGB 彩色图像
- Depth - 深度图
- Rgbd - RGB + 深度组合
- Gray - 灰度图像
- CG - 计算机图形渲染
- Mask - 对象分割掩码
- MaskDepth - 掩码 + 深度组合
- ColorMask - 颜色 + 掩码组合
- Pose - 智能体位姿（位置 + 旋转）

## 💡 使用示例

以下是一些常见的环境配置：

### 示例 1：基础视觉跟踪

```python
import gym
import gym_unrealcv

# 连续控制的视觉跟踪，RGB 观测
env = gym.make('UnrealTrack-track_train-ContinuousColor-v0')

# 相同任务，离散动作
env = gym.make('UnrealTrack-track_train-DiscreteColor-v0')
```

### 示例 2：带交互动作的导航

```python
# 混合动作空间的导航（支持拾取/放下/攀爬）
env = gym.make('UnrealNavigation-Demo_Roof-MixedColor-v0')

# RGB-D 观测的导航
env = gym.make('UnrealNavigation-Old_Town-MixedRgbd-v0')
```

### 示例 3：带位姿的动物跟踪

```python
# 使用位姿观测而非图像来跟踪动物
env = gym.make('UnrealTrack-Greek_Island-ContinuousPose-v0')
env.unwrapped.agents_category = ['animal']
# Registered Pose example only; verify observation support for this task/build.
```

## 🗺️ 可用地图名称

请参阅[场景画廊](scene-gallery.md) 获取可用地图及其支持任务的完整列表。

> 📌 提示：如需拾取物体、攀爬或进入载具等交互动作，请使用 Mixed 动作空间。只有 Mixed 支持这些高级交互。

## 🔄 版本号

v3.1 为任务地图注册 `v0`–`v6`，初次运行使用 `v0`。`RandomPopulationWrapper` 为 `track_train` **和** `FlexibleRoom` 配置增强所需的 Actor、光源及纹理列表；其他地图的高 reset 变体可能缺少所需资源。已注册 ID 不代表实际增强功能可用。
