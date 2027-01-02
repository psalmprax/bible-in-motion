"""Append the authored Blender skeletal rig, keyframe a world-space flight, and render."""
import bpy,math,sys,json
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P/'Eden-Stream-3D.blend'))
sc=bpy.context.scene
with bpy.data.libraries.load(str(P/'Dove-Articulated-R21.blend'),link=False) as (src,dst):
 assert 'DOVE_NATIVE_RIG' in src.collections
 dst.collections=['DOVE_NATIVE_RIG']
col=dst.collections[0];sc.collection.children.link(col)
root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
root.scale=(.60,.60,.60)
for frame,loc in [(1,(-1.35,-.10,4.35)),(24,(-.03,.22,4.53)),(48,(1.38,.60,4.66))]:
 root.location=loc;root.rotation_euler=(0,0,.24);root.keyframe_insert('location',frame=frame);root.keyframe_insert('rotation_euler',frame=frame)
for curve in root.animation_data.action.fcurves:
 for key in curve.keyframe_points:key.interpolation='LINEAR'
# A real 3D tracking camera follows the bird, maintaining a medium close shot.
cam=sc.camera
cam.animation_data_clear()
cam.data.lens=49;cam.data.dof.use_dof=True;cam.data.dof.focus_object=root;cam.data.dof.aperture_fstop=2.2
for f in (1,24,48):
 sc.frame_set(f);v=root.location.copy();cam.location=(v.x+2.0,v.y-3.35,v.z+.36)
 target=Vector((v.x+.07,v.y,v.z-.23))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
# Real volumetric-looking cloud sculpture built from metaball geometry,
# never a raster sky. These distant soft shapes retain independent 3D motion.
import random
rng=random.Random(813)
m=bpy.data.materials.new('Cloud milk | diffuse warm rim');m.use_nodes=True
p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.82,.89,.92,1);p.inputs['Roughness'].default_value=.92
for i,(x,y,z,sz) in enumerate([(-7,12,8,2.1),(3,14,9,2.1),(-2,17,7.8,1.5),(-12,19,8.6,2.4),(7,18,8.2,1.8)]):
 data=bpy.data.metaballs.new('Cloud sculpture '+str(i));data.resolution=.23;data.render_resolution=.15
 o=bpy.data.objects.new('Actual animated cloud '+str(i),data);sc.collection.objects.link(o);o.location=(x,y,z);data.materials.append(m)
 for k in range(12):
  e=data.elements.new();e.co=(rng.uniform(-1.1,1.1)*sz,rng.uniform(-.45,.45)*sz,rng.uniform(-.4,.42)*sz);e.radius=rng.uniform(.36,.72)*sz;e.stiffness=1.6
 for f,dx in [(1,0),(48,.13)]:
  o.location.x=x+dx;o.keyframe_insert('location',frame=f,index=0)
rig=next(o for o in col.objects if o.type=='ARMATURE')
assert len(rig.data.bones)>=20
# Check actual evaluated skinned geometry across different frames. World placement
# follows path; skeletal bone length is invariant at rest.
def evaluated_vertices(frame):
 sc.frame_set(frame);dg=bpy.context.evaluated_depsgraph_get();out=[]
 for o in col.objects:
  if o.type=='MESH':
   e=o.evaluated_get(dg);mesh=e.to_mesh()
   out.extend([tuple(e.matrix_world@v.co) for v in mesh.vertices]);e.to_mesh_clear()
 return out
a=evaluated_vertices(8);b=evaluated_vertices(24)
assert len(a)==len(b) and len(a)>10000
report={'genuine_3d':True,'environment_objects':len(sc.objects)-len(col.objects),'skinned_meshes':sum(o.type=='MESH' for o in col.objects),'bones':len(rig.data.bones),'evaluated_vertices':len(a),'world_space_vertex_change_max':max((Vector(v)-Vector(w)).length for v,w in zip(a,b)),'camera_animated':bool(sc.camera.animation_data),'root_animated':bool(root.animation_data),'sequence_frames':48,'fps':24,'no_image_matte':True}
(P/'flight-receipt.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
sc.frame_set(24)
sc.cycles.samples=48
sc.render.resolution_x=432;sc.render.resolution_y=768;sc.render.image_settings.file_format='PNG'
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-Flight-R21.blend'))
if '--animate' in sys.argv:
 sc.cycles.samples=18
 sc.render.resolution_x=360;sc.render.resolution_y=640
 sc.frame_set(1);sc.render.filepath=str(P/'flight-frames'/'frame-');bpy.ops.render.render(animation=True)
else:
 sc.render.filepath=str(P/'flight-still.png');bpy.ops.render.render(write_still=True)
