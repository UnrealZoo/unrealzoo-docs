# Animal

> **Build-dependent Blueprint reference.** The tables and demo actor/class names below preserve the original UnrealZoo examples; they are not a universal UnrealCV command contract. Use exact actor names from `vget /objects` and class/asset paths from your matching map JSON. The generic `vbp` dispatcher does not enumerate each actor’s Blueprint functions. Check the packaged Blueprint (or `vreflect <actor> functions` only when that reflection command is supported). Current Python mappings: [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py); [open-source vs development commands](unrealcv.md). Do not run raw `vbp` lines as Python: enter them in the UE console or send the string with `api.client.request(...)`.

Class Name: BP_animal_C


| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| set_move | {angular} {velocity} |  | control the object for a single step with angle and linear velocity: |
| nav_to_goal | {x} {y} {z} |  | Assign the agent a navigation goal, and use Navmesh and AI-controller built-in plugin to automatically control its movement to reach the goal via the shortest path. (The goal has to be reachable in the environment.) |
| nav_random |  |  | control agent randomly wandering around |
| set_speed | {speed} |  | set the max velocity of the agent object |
| set_interval | {value} |  | set the interval of the time to simulate animation. value: 1 ~ 1000 |
| set_acc | {acceleration} |  | set the max acceleration of the agent object |
| set_phy  | {value} |  | simulate physics, 0: turn off, 1 :turn on |
| set_app  | {id} |  | set the appearance of the agent object, id: 0~27 |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |



