# Toolkits for Gym Envs

Apply launch/population wrappers before the first `reset()`, and keep the returned wrapper (`env = ...`). `num_max` is exclusive when it differs from `num_min`: 5/10 samples 5–9. `EarlyDoneWrapper` expects tracking metrics (`info["metrics"]["target_viewed"]`), so it is not a generic episode-length limit for all tasks. `nullrhi=True` disables image rendering. See [wrapper source](https://github.com/UnrealZoo/unrealzoo-gym/tree/v3.1/gym_unrealcv/envs/wrappers) for the build-matched contract.

## Wrappers:

We also provide several wrappers that you can use to modify the environment in various ways. 

### ConfigUE

- The ConfigUEWrapper is used to configure the launching settings of Unreal Engine Binaries. It can be used to set various parameters of the Unreal Engine environment such as offscreen rendering, observation resolution, communication protocol, docker, etc. 
```python
from gym_unrealcv.envs.wrappers import configUE 
env = configUE.ConfigUEWrapper(env, docker=False, resolution=(160, 160), display=None,
                         offscreen=False, use_opengl=False, nullrhi=False, 
                         gpu_id=None, sleep_time=5, comm_mode='tcp')
```

### TimeDilation

- The TimeDilationWrapper is used to control the speed of the simulation in the Unreal Engine environment. This can be useful for simulating various FPS situations for different tasks.
```python
from gym_unrealcv.envs.wrappers import time_dilation
env = time_dilation.TimeDilationWrapper(env, reference_fps=30, update_steps=60) 
```

### EarlyDone

- The EarlyDoneWrapper is used to end the episode early based on certain conditions. Users could modify the source code for different tasks. This can be useful for preventing episodes from running for too long.
```python
from gym_unrealcv.envs.wrappers import early_done
env = early_done.EarlyDoneWrapper(env, max_lost_steps=100)
```

### RandomPopulation

- The RandomPopulationWrapper randomly populates the environment with a specified number of agents:
```python
from gym_unrealcv.envs.wrappers import augmentation

env = augmentation.RandomPopulationWrapper(env, num_min=5, num_max=10, random_target=False)
```


