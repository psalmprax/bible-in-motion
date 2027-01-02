import bpy,math
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'));root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'));cam=s.camera;cam.animation_data_clear();cam.data.lens=42;cam.data.dof.aperture_fstop=5.6
for f in (1,24,48):
 s.frame_set(f);v=root.location.copy();cam.location=(v.x+.6,v.y-7.3,v.z+.50);target=Vector((v.x+.25,v.y+.1,v.z-.32));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
# Sun's real horizon reflection aligned near center, rich blue water.
m=bpy.data.materials['Deep cinematic water - physical microfacet'];b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(.005,.13,.15,1);b.inputs['Roughness'].default_value=.15;b.inputs['Coat Weight'].default_value=.58
for n in s.world.node_tree.nodes:
 if n.type=='TEX_SKY':n.sun_elevation=math.radians(13);n.sun_rotation=math.radians(86);n.sun_size=math.radians(2.5)
s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.08
s.frame_set(24);s.render.filepath=str(P/'r23-golden-ocean-hero.png');s.cycles.samples=64
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Golden-Ocean.blend'),compress=True);bpy.ops.render.render(write_still=True)
