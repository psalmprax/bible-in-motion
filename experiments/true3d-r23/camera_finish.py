import bpy
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
cam=s.camera;cam.animation_data_clear();cam.data.lens=47;cam.data.dof.aperture_fstop=3.0
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'));root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
for fr in (1,24,48):
 s.frame_set(fr);v=root.location.copy();cam.location=(v.x+.8,v.y-5.8,v.z+.20);target=Vector((v.x+.28,v.y+.1,v.z+.17));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
s.frame_set(24);s.render.filepath=str(P/'r23-kept-hero.png');s.cycles.samples=96
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Flight-Final.blend'),compress=True)
