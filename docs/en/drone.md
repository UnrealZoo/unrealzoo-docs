# Drone

> **Build-dependent Blueprint reference.** The tables and demo actor/class names below preserve the original UnrealZoo examples; they are not a universal UnrealCV command contract. Use exact actor names from `vget /objects` and class/asset paths from your matching map JSON. The generic `vbp` dispatcher does not enumerate each actor’s Blueprint functions. Check the packaged Blueprint (or `vreflect <actor> functions` only when that reflection command is supported). Current Python mappings: [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py); [open-source vs development commands](unrealcv.md). Do not run raw `vbp` lines as Python: enter them in the UE console or send the string with `api.client.request(...)`.

Class Name: BP_Drone01_C

| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| set_move | {x} {y} {z} {yaw} |  | control the object with force of each axis(x,y,z, yaw), between -1 and 1 |
| set_rotation | {yaw} |  | Set the absolute rotation position of the drone in the world coordinate system. |
| set_speed | {speed} |  | set the max velocity of the agent object |
| set_interval | {value} |  | set the interval of the time to simulate animation. value: 1 ~ 1000 |
| set_acc | {acceleration} |  | set the max acceleration of the agent object |
| set_phy  | {value} |  | simulate physics, 0: turn off, 1 :turn on |
| set_cam | {x} {y} {z} {row} {pitch} {yaw}  |  | set the camera pose relative to the actor |
| set_viewport |  |  | After executing this command, the Game window will display the agent's first-person perspective. Enter the command again to switch the window to display the free-roaming perspective. |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |




