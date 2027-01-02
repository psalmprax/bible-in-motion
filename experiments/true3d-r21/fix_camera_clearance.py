"""Avoid the rejected canopy-camera intersection without altering the rig."""
import bpy
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
sc=bpy.context.scene
root=next(o for o in sc.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
cam=sc.camera;cam.animation_data_clear();cam.data.lens=54
for f in (1,24,48):
 sc.frame_set(f);v=root.location.copy()
 cam.location=(.55*v.x+1.12,-4.0+.12*(f-1)/47,5.25+.22*(f-1)/47)
 target=v+Vector((.03,0,-.08));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
sc.frame_set(24)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-Flight-R21-Final-Clearance.blend'),compress=True)
