---
search:
  exclude: true
---

# FlexibleRoom

> **Historical source, not current validated instructions.** Original English content is retained for completeness. For execution use the [current Getting Started](../getting-started.md) and [current UnrealCV command guide](../unrealcv.md); do not copy historical commands without checking current compatibility.

> **英文历史原文补充，尚未翻译；本地视频为保留内容的网页播放版。**

[Original source](https://unrealzoo.notion.site/beecf355e71a49c6a8467d5e6decef6a)

- **Source**: []()

- **Task Tags**: Tracking,Navigation

- **Spatial Structure**: Flat,Topological

- **Cost**: 0

- **Dynamics**: Interactive Object

- **Agent Tags **: Human,Animal,Drone,Car,Moterbike

- **Scale**: Indoor

- **Scene Categories**: Interior

- **Style**: Synthesis

This environment is a manually built, simple, and expandable abstract training setup where all agents and obstacles are placed in an empty room. Users can randomize obstacles (such as cubes, cones, etc.), the floor, agent textures, sizes, and the lighting conditions of the environment.

- **image**: 屏幕截图 2024-12-01 170435.png — [view original media](https://unrealzoo.notion.site/beecf355e71a49c6a8467d5e6decef6a#798e0a8812de4b09b83aae96646b6689)

![屏幕截图 2024-12-01 170435.png](assets/798e0a88-12de-4b09-b83a-ae96646b6689.png)

- **video**: environment_aug.mp4 — [view original media](https://unrealzoo.notion.site/beecf355e71a49c6a8467d5e6decef6a#1552621c4d8a802e8629c62b142784d0)

[Open playback video](assets/1552621c-4d8a-802e-8629-c62b142784d0.mp4)

<video controls playsinline preload="none" width="1920" height="1080" poster="../../../notion/assets/posters/1552621c-4d8a-802e-8629-c62b142784d0.jpg" src="../../../notion/assets/1552621c-4d8a-802e-8629-c62b142784d0.mp4"></video>


## Basic

| Name | track_train |
| --- | --- |
| UE Version | 4.27 |
| Platform | Windows, Linux |
| Interior | √ |
| Exterior | √ |
| Multi-Level | √ |
| map size(m*m) | 50*50 |
## Agent

| Category | Human | Animal | Drone | Car | Motorbike |  |
| --- | --- | --- | --- | --- | --- | --- |
| Name | bp_character_2 | BP_animal_2 | bp_drone01_2 | bp_basecar_2 | sport_2 |  |
## Tasks

- Tracking

- Navigation

