"""Non-rendering geometry oracle on the actual editable Blender scene."""
import bpy, json, math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
sc=bpy.context.scene
def collect(frame):
 sc.frame_set(frame);dg=bpy.context.evaluated_depsgraph_get()
 def matrix(o):return tuple(float(v) for row in o.matrix_world for v in row)
 def vertices(o):
  e=o.evaluated_get(dg);m=e.to_mesh();step=max(1,len(m.vertices)//2000)
  out=[tuple(e.matrix_world@v.co) for v in (m.vertices[i] for i in range(0,len(m.vertices),step))];e.to_mesh_clear();return out
 rigid=[o for o in sc.objects if o.name.startswith(('Bank boulder','Moss cap','Continuous 3D garden terrain','Distant actual terrain','Tapered twisting trunk','Layered waterfall ledge','Rocky waterfall banks','Ledge moss','Thousands of rooted'))]
 moving=[o for o in sc.objects if o.name.startswith(('Animated 3D water surface','Upper articulated cascade ribbon','Lower articulated cascade ribbon'))]
 anchored=[o for o in sc.objects if o.name.startswith(('Rooted fern frond pivot','Animated real canopy leaf shell'))]
 return ({o.name:matrix(o) for o in rigid},{o.name:vertices(o) for o in moving},{o.name:tuple(o.location) for o in anchored},matrix(sc.camera))
a=collect(1);b=collect(17);c=collect(33);d=collect(48)
assert a[0]==b[0]==c[0]==d[0] and len(a[0])>20
assert a[2]==b[2]==c[2]==d[2] and len(a[2])>20
assert a[3]!=d[3]
moves={}
for n,v in a[1].items():
 changes=[]
 for q in (b,c,d):
  w=q[1][n];assert len(v)==len(w)
  changes.append(max((Vector(x)-Vector(y)).length for x,y in zip(v,w)))
 assert max(changes)>0,n
 moves[n]=changes
# Bone data geometry stays the same as source (pose animation changes transforms).
rig=next(o for o in sc.objects if o.type=='ARMATURE')
assert len(rig.data.bones)==31
report={'actual_blender_scene':True,'rigid_object_transforms_unchanged':len(a[0]),'rooted_foliage_positions_unchanged':len(a[2]),'evaluated_water_mesh_displacements':moves,'camera_transform_changes':True,'articulated_dove_bones':len(rig.data.bones),'sample_frames':[1,17,33,48]}
(P/'final-scene-geometry-verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
