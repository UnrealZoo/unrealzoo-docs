# Playable Entities

> **Build-dependent Blueprint reference.** The tables and demo actor/class names below preserve the original UnrealZoo examples; they are not a universal UnrealCV command contract. Use exact actor names from `vget /objects` and class/asset paths from your matching map JSON. The generic `vbp` dispatcher does not enumerate each actor’s Blueprint functions. Check the packaged Blueprint (or `vreflect <actor> functions` only when that reflection command is supported). Current Python mappings: [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py); [open-source vs development commands](unrealcv.md). Do not run raw `vbp` lines as Python: enter them in the UE console or send the string with `api.client.request(...)`.

## Interactive embodied agents

We've created a range of interactive agents to address different training needs, like object tracking, autonomous driving, indoor/outdoor navigation, and drone tasks. Researchers can easily choose the agent types and environments they need for training. Our platform covers six main types of agents: virtual humans, animals, cars, motorcycles, and drones.

Each agent type shares most API interfaces, including control of movement, navigation, and texture adjustments. Plus, we are developing interaction features among agents.

## Showcase of different agents

### Human Character 🚶🏻‍♂️🚶🏻‍♀️

 A diverse range of mesh bodies for virtual characters are used to construct rich and highly realistic environments. These virtual characters can be employed to create dense crowds and simulate real urban scenes, and each character can be controlled and randomly change appearance through our API interfaces.

<figure class="uz-doc-figure"><img src="../assets/8053ac76164eb85556855d05dacea84.png" alt="" width="1400" height="498" loading="lazy" decoding="async"></figure>


### Animals 🐘 🐕 🐎 🐧 🐢 🐖 🐏 🐂


<figure class="uz-doc-figure"><img src="../assets/bbf0fa8c2237b1140eb85a8bcd25fcb.png" alt="" width="1400" height="546" loading="lazy" decoding="async"></figure>

### Vehicle 🏍️ 🚗

We also have developed various types of vehicles including cars and motorcycles. These can be utilized for additional tasks such as autonomous driving and simulating dynamic traffic scenes.

#### UE4

<figure class="uz-doc-figure"><img src="../assets/e2b28bdef79dd1988b8a29621e91b8c.png" alt="" width="1400" height="500" loading="lazy" decoding="async"></figure>

#### UE5

💡Please note that, in the latest UE5 version, to support more realistic chaos system, each vehicle has its own class name, set_app cannot change the appearance anymore. If you want to use another vehicle, please spawn a new instance vehicle.

<figure class="uz-doc-figure"><img src="../assets/image.png" alt="" width="424" height="366" loading="lazy" decoding="async"></figure>

### Drone 🛩️

The drone can be controlled like vehicles through our APIs. It can be used for multi-agent collaboration or anomaly detection tasks, etc.

<figure class="uz-doc-figure"><img src="../assets/6bb42da16d76f3d2235b7176c6acb4a.png" alt="" width="1400" height="730" loading="lazy" decoding="async"></figure>


### Mobile Robot 🤖


<figure class="uz-doc-figure"><img src="../assets/Untitled.png" alt="" width="1400" height="750" loading="lazy" decoding="async"></figure>


### Pickable Object 🧸

human character could use set_pickup to pick/drop the item, researchers could use api to set them anywhere in the map and use set_app to change its appearance.

<figure class="uz-doc-figure"><img src="../assets/image.png" alt="" width="424" height="366" loading="lazy" decoding="async"></figure>

## APIs:

We utilize the Blueprint Function in Unreal Engine to construct these APIs for controlling the agent. Developers could directly call them via UnrealCV in the built-in console or Python code, following the UnrealCV command system:

```text
vbp [obj_name] [func_name] [arg1] [arg2] …
```

obj_name is the name of the instance of the entity, such as bp_character_2

func_name is the name of the blueprint function, such as nav_to_object

arg  is the input parameter for the blueprint function, such as the goal location coordinates.


> 💡The following linked pages detail the Blueprint APIs for each type of playable entity

[Human](human.md) · [Animal](animal.md) · [Drivable Vehicles](drivable-vehicles.md) · [Drone](drone.md) · [Mobile Robots](mobile-robots.md) · [Pickable Object](pickable-object.md)


Class Name：BP_Character_C

New added animation (lie down, climb, crouch, slide, etc)

vbp {instance_name} {bp_function} {args 1} {args2}…


Class Name: BP_animal_C


| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| set_move | {angular} {velocity} |  | control the object for a single step with angle and linear velocity: |
| nav_to_goal | {x} {y} {z} |  | Assign the agent a navigation goal, and use NavMesh and AI-controller built-in plugin to automatically control its movement to reach the goal via the shortest path. (The goal has to be reachable in the environment.) |
| nav_random |  |  | control agent randomly wandering around |
| set_speed | {speed} |  | set the max velocity of the agent object |
| set_interval | {value} |  | set the interval of the time to simulate animation. value: 1 ~ 1000 |
| set_acc | {acceleration} |  | set the max acceleration of the agent object |
| set_phy  | {value} |  | simulate physics, 0: turn off, 1 :turn on |
| set_app  | {id} |  | set the appearance of the agent object, id: 0~27 |
Mobile Rbots share the same class with human characters (BP_character_C), developers could directly use set_app to change the mesh into robotdog(id:20~33).


| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| set_move | {angular} {velocity} |  | control the object for a single step with angle and linear velocity: |
| nav_to_goal | {x} {y} {z} |  | Assign the agent a navigation goal, and use NavMesh and AI-controller built-in plugin to automatically control its movement to reach the goal via the shortest path. (The goal has to be reachable in the environment.) |
| nav_to_target | {target_object} {distance} |  | Assign the current agent to a target_object, utilize NavMesh and AI controller to dynamically follow the target_object, stopping at a specified distance from it |
| nav_random |  |  | control agent randomly wandering around |
| set_speed | {speed} |  | set the max velocity of the agent object |
| set_interval | {value} |  | set the interval of the time to simulate animation. value: 1 ~ 1000 |
| set_acc | {acceleration} |  | set the max acceleration of the agent object |
| set_phy  | {value} |  | simulate physics, 0: turn off, 1 :turn on |
| set_cam  | {x} {y} {z} {row} {pitch} {yaw}  |  | set the camera pose relative to the actor |
| set_app  | {id} |  | set the appearance of the agent object, id: 20~33 |
| set_photo_mode |  |  | Switch the perspective to the first-person view of the agent. Change it back to the third-person view while executing the command a second time. |
| generate_nav_goal |  | { ”nav_goal”: “X=0.00 Y=0.00 Z=0.00” } | generate a reachable goal location around the agent, return the location. |
| get_hit |  | { ”hitresult”: “true(or false)” } | get the hit flag(with other target or static object) of the agent object, return true or false. |
| get_speed |  | { ”speed”: “0.000” } | get the agent’s linear velocity, return value |
| get_angle |  | { ”angle”: “0.000” } | get the agent’s angular velocity, return value |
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
This interactive must be incorporated with a human character

vbp {character name} set_pickup


Class Name： BP_GrabMoveDrop_C

vbp {instance_name} {bp_function} {args1} {args2} ...

| BP_function | input  | output  | help |
| --- | --- | --- | --- |
| is_picked |  | { “is_picked”：“0” } | return the object state, is picked or not (0/1) |
| set_app  | {id} |  | set the appearance of the agent object, id: 0~20 |

### 💡Hint

You could manually spawn pickable objects and set their location by calling the unrealcv api:

self.unrealcv.set_new_obj(class_name, obj_name)

self.unrealcv.set_obj_location(obj, loc)

Example:

self.unrealcv.set_new_obj('BP_GrabMoveDrop_C', 'pickable_object_1')

self.unrealcv.set_obj_location('pickable_object_1', [0, 0, 100])

## Examples

### 1. Basic movement control

```text
vbp bp_character_2 set_move 0 100
vbp bp_character_2 set_move 20 100
# Control the movement of the agent step by step,
# specifying the movement speed and direction through given angle and speed parameters.
# The interval time for single-step execution can be customized and adjusted using "set_interval"
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 704">
  <div class="uz-media-frame"><video width="1280" height="704" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-22_10-29-14_set_move_2.mp4" style="max-width:100%"></video></div>
</figure>


### 2. Advanced movement control

```text
# For further complex environment exploration task

vbp bp_character_2 set_crouch
vbp bp_character_2 set_move 0 100
# Set crouch and walk across some narrow obstacles
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 704">
  <div class="uz-media-frame"><video width="1280" height="704" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-22_11-12-05_set_crouch.mp4" style="max-width:100%"></video></div>
</figure>

```text
vbp bp_character_2 set_move 45 100
vbp bp_character_2 set_jump
# while agent faces some low obstacles, the agent could jump and climb over the obstacles
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 704">
  <div class="uz-media-frame"><video width="1280" height="704" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-22_11-25-50_jump.mp4" style="max-width:100%"></video></div>
</figure>

```text
vbp bp_character_2 set_liedown 100 0
vbp bp_character_2 set_standup
# Simulate the actions of falling down， given the direction of falling,
# as well as the recovery animation.
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 704">
  <div class="uz-media-frame"><video width="1280" height="704" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-22_10-35-27_liedown.mp4" style="max-width:100%"></video></div>
</figure>

### 3. Control movement via navigation system

```text
vbp bp_character_2 nav_to_target bp_animal_2 200
# using navigation system control the bp_character move to a specific object (bp_animal_2),
# and stop when reaching a radius range of 200
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 706">
  <div class="uz-media-frame"><video width="1280" height="706" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-23_15-29-46_nav_to_object_natrue.mp4" style="max-width:100%"></video></div>
</figure>

```text
vbp Sport_2 set_viewport
vbp bp_basecar_2 nav_to_goal -1620 -3071 487
vbp Sport_2 set_viewport
# Display the first-person view of motorbike agent.
# Using navigation system control the motorbike agent navigates to a given location in the environment, following the shortest path
# Display the free-roaming perspective
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 706">
  <div class="uz-media-frame"><video width="1280" height="706" controls playsinline preload="metadata" src="../assets/Collection_-_虚幻编辑器_2024-04-23_18-13-10_motorbike_nav_to_goal.mp4" style="max-width:100%"></video></div>
</figure>


### 4. Pick/Drop up an object

```text
vbp bp_character_2 set_pickup
# Display the Third-person view of human agent.
# When the human agent reached in the range of interactive object,
#'set_pickup' command or press keyboard 'E' will trigger the object interaction animation.
# call set_pickup again, the agent will drop the object.

```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 768">
  <div class="uz-media-frame"><video width="1280" height="768" controls playsinline preload="metadata" src="../assets/85ea109a40109f68a5b11bab3ec51734.mp4" style="max-width:100%"></video></div>
</figure>


### 5. Open a door

```text
# open door
vbp bp_character_2 set_open_door 1
# close door
vbp bp_character_2 set_open_door 0

# Display the First-person view of human agent.
# When the human agent reached in the range of interactive door,
#'set_open_door' command or press keyboard 'E' will trigger the door interaction animation.
```

<figure class="uz-media-single" style="--uz-media-ratio: 1280 / 720">
  <div class="uz-media-frame"><video width="1280" height="720" controls playsinline preload="metadata" src="../assets/Open_Door.mp4" style="max-width:100%"></video></div>
</figure>
