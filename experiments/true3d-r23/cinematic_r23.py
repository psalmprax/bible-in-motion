import bpy,math
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
# Repair waterfall key delta after composition remapping; independent motion.
for o in s.objects:
 if o.name.startswith('Animated waterfall ribbon'):
  i=int(o.name.split()[-1]);keys=o.data.shape_keys.key_blocks;base=keys[0];k=keys[1]
  for j,v in enumerate(k.data):
   q=base.data[j].co;v.co=q;v.co.y+=.04*math.sin(q.z*11+i)*math.sin(math.pi*(j//7)/50)
# Filmic framing: medium close profile on bird, flowing water and jungle softly
# out of focus. Geometry remains complete instead of composited backdrop.
cam=s.camera;cam.animation_data_clear();cam.data.lens=55;cam.data.dof.aperture_fstop=2.8
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'));root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
for fr in (1,24,48):
 s.frame_set(fr);v=root.location.copy();cam.location=(v.x+.8,v.y-5.3,v.z+.20);target=Vector((v.x+.28,v.y+.1,v.z-.04));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
# Soft cloud sculpting: use true bokeh background; clouds not hard white.
for m in bpy.data.materials:
 if m.name.startswith('Cloud softly'):
  b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Emission Strength'].default_value=.03;b.inputs['Base Color'].default_value=(.60,.69,.76,1)
  b.inputs['Subsurface Weight'].default_value=.18;b.inputs['Subsurface Radius'].default_value=(1,1,1)
# Color balance: shadows cool, rim warmly toned. Natural-light contrasts.
for o in s.objects:
 if o.name=='Golden dawn sun':o.data.energy=1.4;o.data.color=(1,.72,.44);o.data.angle=math.radians(13)
 if o.name=='Warm feather key':o.data.energy=350;o.data.color=(1,.73,.45)
 if o.name=='Soft cyan sky bounce':o.data.energy=420;o.data.color=(.48,.73,1)
 if o.name=='Water surface highlight':o.data.energy=280
# High dynamic range with saturated but not clipped film exposure.
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.12
s.cycles.samples=96;s.cycles.adaptive_threshold=.035;s.frame_set(24)
s.render.resolution_x=960;s.render.resolution_y=540;s.render.filepath=str(P/'r23-cinematic-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Cinematic-3D.blend'),compress=True);bpy.ops.render.render(write_still=True)
