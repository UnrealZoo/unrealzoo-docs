# Environment Naming Convention

> **v3.1 source contract:** Python >=3.9; the project pins **Gym 0.10.9** and **unrealcv 1.3.2**. This is the legacy four-return Gym API, not Gymnasium: `reset()` returns observations and `step()` returns `(obs, reward, done, info)`. The task environments expose a **list of per-agent action spaces**; pass one action per controlled agent. Naming alone does not select an animal: set `env.unwrapped.agents_category` before the first reset. Registration is not a guarantee that every map/modality combination runs. See [registration source](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/__init__.py), [agent observation implementation](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py), and [setup](getting-started.md). Prefer Color/Mask/Depth for a first run; other modalities need validation with the chosen task/build.

This page describes the naming convention for creating environment instances in UnrealZoo-Gym. Understanding this format is essential for correctly initializing your training environments.

## 📝 Naming Format

```plain text
Unreal{task}-{MapName}-{ActionSpace}{ObservationType}-v{version}
```

## 📊 Parameter Reference

### {task} - Task Type

- Track - Visual tracking task (follow a moving target)
- Navigation - Navigation task (reach a destination)
- Rendezvous - Multi-agent rendezvous task
- Rescue - Search and rescue task
### {ActionSpace} - Action Space

- Discrete - Discrete action space (predefined actions)
- Continuous - Continuous action space (direct control values)
- Mixed - Mixed action space (supports interactive actions: pick, drop, climb, etc.)
### {ObservationType} - Observation Type

- Color - RGB color image
- Depth - Depth map
- Rgbd - RGB + Depth combined
- Gray - Grayscale image
- CG - Computer graphics rendering
- Mask - Object segmentation mask
- MaskDepth - Mask + Depth combined
- ColorMask - Color + Mask combined
- Pose - Agent pose (position + rotation)
## 💡 Usage Examples

Here are some common environment configurations:

### Example 1: Basic Visual Tracking

```python
import gym
import gym_unrealcv

# Visual tracking with continuous control, RGB observation
env = gym.make('UnrealTrack-track_train-ContinuousColor-v0')

# Same task with discrete actions
env = gym.make('UnrealTrack-track_train-DiscreteColor-v0')
```

### Example 2: Navigation with Interactive Actions

```python
# Navigation with mixed action space (supports pick/drop/climb)
env = gym.make('UnrealNavigation-Demo_Roof-MixedColor-v0')

# Navigation with RGB-D observation
env = gym.make('UnrealNavigation-Old_Town-MixedRgbd-v0')
```

### Example 3: Animal Tracking with Pose

```python
# Track an animal with pose observation instead of images
env = gym.make('UnrealTrack-Greek_Island-ContinuousPose-v0')
env.unwrapped.agents_category = ['animal']
# Registered Pose example only; verify observation support for this task/build.
```

## 🗺️ Available Map Names

See [Scene Gallery](scene-gallery.md) for the complete list of available maps and their supported tasks.

> 📌 Tip: Use Mixed action space if you need interactive actions like picking up objects, climbing, or entering vehicles. Only Mixed supports these advanced interactions.

## 🔄 Version Numbers

The v3.1 registration source emits `v0`–`v6` for task maps. Start with `v0`. `RandomPopulationWrapper` configures the augmentation actor/light/texture lists for `track_train` **and** `FlexibleRoom`; higher reset variants on other maps may lack the required assets. A registered ID does not prove runtime augmentation support.

