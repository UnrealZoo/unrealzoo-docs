# Navigation System

> **Build-dependent Blueprint reference.** The tables and demo actor/class names below preserve the original UnrealZoo examples; they are not a universal UnrealCV command contract. Use exact actor names from `vget /objects` and class/asset paths from your matching map JSON. The generic `vbp` dispatcher does not enumerate each actor’s Blueprint functions. Check the packaged Blueprint (or `vreflect <actor> functions` only when that reflection command is supported). Current Python mappings: [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py); [open-source vs development commands](unrealcv.md). Do not run raw `vbp` lines as Python: enter them in the UE console or send the string with `api.client.request(...)`.

In our environment, developers primarily have two ways to control agents' movements. Firstly, they can utilize the "set_move" function for step-by-step control of agents, which doesn't rely on additional plugins but requires developers to autonomously manage movement strategies through external code. Secondly, developers can construct a navigation system using the built-in navigation mesh in the UE engine to enable the autonomous movement of agents. Our environment integrates these two control methods. By combining BP function calls for step-by-step control with navigation system control, we can effectively utilize the navigation system to control secondary agents while employing step-by-step control for primary controlled agents. This combined approach offers advantages such as improved environment frame rates in multi-agent scenarios and higher precision control over primary agents.


BP_functions with Navigation system

| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| nav_to_goal | {x} {y} {z} |  | Assign the agent a navigation goal, and use NavMesh and AI-controller built-in plugin to automatically control its movement to reach the goal via the shortest path. (The goal has to be reachable in the environment.) |
| nav_to_target | {target_object} {distance} |  | Assign the current agent to a target_object, utilize NavMesh and AI controller to dynamically follow the target_object, stopping at a specified distance from it |
| nav_random |  |  | control agent randomly wandering around |
| generate_nav_goal |  | { ”nav_goal”: “X=0.00 Y=0.00 Z=0.00” } | generate a reachable goal location around the agent, return the location. |

Example:

<figure class="uz-doc-figure"><img src="../assets/b97282fe1bda.png" alt="Navigation system example" width="1400" height="998" loading="lazy" decoding="async"></figure>

<figure class="uz-doc-figure"><img src="../assets/2ba74938f65c.png" alt="The ground is covered by Nav mesh(Green area), we further utilize the navmesh modifier to segment the area into different colors(only in the scene with clear roads): The agents will prioritize using the pink area for pedestrian navigation tasks, while the blue area will be prioritized for driving navigation tasks." width="1400" height="1006" loading="lazy" decoding="async"><figcaption>The ground is covered by Nav mesh(Green area), we further utilize the navmesh modifier to segment the area into different colors(only in the scene with clear roads): The agents will prioritize using the pink area for pedestrian navigation tasks, while the blue area will be prioritized for driving navigation tasks.</figcaption></figure>
