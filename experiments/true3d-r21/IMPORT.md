# Append the self-contained native dove
Blender 4.3.2. The collection **DOVE_NATIVE_RIG** includes exactly the placement empty, animated armature and 100 weighted bird meshes, no environment or lighting. Origin near body center, +X forward, +Z up, lateral Y; nominal wingspan ~2.3 local units. Action keyed frames 1–48 at 24 FPS (2 seconds). The parent empty remains identity in standalone source. All child mesh origins are already correct; DO NOT separately apply transforms to skinned children or replace the armature animation.
```python
with bpy.data.libraries.load("/path/Dove-Articulated-R21.blend", link=False) as (src, dst):
    assert "DOVE_NATIVE_RIG" in src.collections
    dst.collections = ["DOVE_NATIVE_RIG"]
col = dst.collections[0]
scene.collection.children.link(col)
root = next(o for o in col.objects if o.name.startswith("DOVE_PLACEMENT_ROOT"))
root.location = (x,y,z)
root.rotation_euler = (0,0,yaw_radians)
root.scale = (scale,scale,scale)
```
Only transform root (uniform scale). If using multiple copies, append separately or duplicate whole rig hierarchy and animation data; don't instance only individual meshes. This transform convention verified all 14,660 world-space evaluated vertices against independently transformed coordinates. The root rig's own animation already provides slight flight bob and banking; setting parent position/yaw does not alter wing articulation.
