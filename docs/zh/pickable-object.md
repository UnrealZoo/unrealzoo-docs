# 可拾取物体

> **Blueprint 接口依赖具体构建。** 下方表格及演示 Actor/类名保留原始 UnrealZoo 用法，不是通用 UnrealCV 指令契约。请从 `vget /objects` 获取准确 Actor 名，从匹配的地图 JSON 获取类名/资源路径。通用 `vbp` 分发器不会列出各 Actor 的 Blueprint 函数；需检查实际包的 Blueprint（仅在支持反射指令时可用 `vreflect <actor> functions`）。当前 Python 映射见 [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py)，[开源与开发指令区别](unrealcv.md)。原始 `vbp` 行不是 Python，应在 UE 控制台输入或作为字符串传入 `api.client.request(...)`。

可拾取物体可被人类角色抓取和搬运。此交互功能必须与人类角色配合使用。

```
vbp {character name} set_pickup
```

## 类

```
Class Name: BP_GrabMoveDrop_C
```

命令格式：

```
vbp {instance_name} {bp_function} {args1} {args2} ...
```

## 蓝图函数

| BP_function | input | output | help |
|---|---|---|---|
| `is_picked` | — | `{"is_picked":"0"}` | 返回物体状态，是否被拾取（0/1） |
| `set_app` | `{id}` | — | 设置 agent 物体的外观，id：0~20 |

## 💡 提示

可通过调用 UnrealCV API 手动生成可拾取物体并设置其位置：

```python
self.unrealcv.set_new_obj( class_name, obj_name)
self.unrealcv.set_obj_location( obj, loc)
```

示例：

```python
self.unrealcv.set_new_obj( 'BP_GrabMoveDrop_C', 'pickable_object_1')
self.unrealcv.set_obj_location( 'pickable_object_1', [0, 0, 100])
```
