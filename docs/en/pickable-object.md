# Pickable Object

> **Build-dependent Blueprint reference.** The tables and demo actor/class names below preserve the original UnrealZoo examples; they are not a universal UnrealCV command contract. Use exact actor names from `vget /objects` and class/asset paths from your matching map JSON. The generic `vbp` dispatcher does not enumerate each actor’s Blueprint functions. Check the packaged Blueprint (or `vreflect <actor> functions` only when that reflection command is supported). Current Python mappings: [Character_API](https://github.com/UnrealZoo/unrealzoo-gym/blob/v3.1/gym_unrealcv/envs/agent/character.py); [open-source vs development commands](unrealcv.md). Do not run raw `vbp` lines as Python: enter them in the UE console or send the string with `api.client.request(...)`.

Pickable objects can be grabbed and carried by a human character. This interactive function must be used together with a human character.

```
vbp {character name} set_pickup
```

## Class

```
Class Name: BP_GrabMoveDrop_C
```

Command form:

```
vbp {instance_name} {bp_function} {args1} {args2} ...
```

## Blueprint Functions

| BP_function | input | output | help |
|---|---|---|---|
| `is_picked` | — | `{"is_picked":"0"}` | Return the object state, picked or not (0/1) |
| `set_app` | `{id}` | — | Set the appearance of the agent object, id: 0~20 |

## 💡 Hint

You can manually spawn pickable objects and set their location by calling the UnrealCV API:

```python
self.unrealcv.set_new_obj( class_name, obj_name)
self.unrealcv.set_obj_location( obj, loc)
```

Example:

```python
self.unrealcv.set_new_obj( 'BP_GrabMoveDrop_C', 'pickable_object_1')
self.unrealcv.set_obj_location( 'pickable_object_1', [0, 0, 100])
```
