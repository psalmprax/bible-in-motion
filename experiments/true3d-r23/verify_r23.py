import bpy,json,hashlib
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
P=Path(__file__).resolve().parent
s=bpy.context.scene
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'));root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'));rig=next(o for o in col.objects if o.type=='ARMATURE')
rig_names={o.name for o in col.objects}
frames=[]
for f in range(1,49):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();coords=[]
 for o in col.objects:
  if o.type!='MESH':continue
  e=o.evaluated_get(dg);mesh=e.to_mesh()
  step=max(1,len(mesh.vertices)//80)
  for i in range(0,len(mesh.vertices),step):coords.append(world_to_camera_view(s,s.camera,e.matrix_world@mesh.vertices[i].co))
  e.to_mesh_clear()
 xs=[p.x for p in coords];ys=[p.y for p in coords];zs=[p.z for p in coords]
 delta=root.matrix_world.translation-s.camera.matrix_world.translation
 hit,loc,normal,index,obj,matrix=s.ray_cast(dg,s.camera.matrix_world.translation,delta.normalized(),distance=delta.length+.02)
 blocked=bool(hit and obj.name not in rig_names)
 assert not blocked,(f,obj.name if hit else '')
 assert min(zs)>0 and min(xs)>0 and min(ys)>0 and max(xs)<1 and max(ys)<1,(f,min(xs),max(xs),min(ys),max(ys))
 frames.append({'frame':f,'bounds':[min(xs),min(ys),max(xs),max(ys)],'camera_to_body_clear':not blocked})
def snap(f):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 objects={o.name:tuple(v for row in o.matrix_world for v in row) for o in s.objects if o.name.startswith(('Carved layered coastal','Continuous moss','Modeled distant island','Lagoon shoreline'))}
 roots={o.name:tuple(o.location) for o in s.objects if o.name.startswith(('Rooted living canopy','Rooted bank plant','Foreground rooted broadleaf'))}
 moving={}
 for o in s.objects:
  if o.name.startswith(('Lagoon actual moving','Animated waterfall ribbon')):
   e=o.evaluated_get(dg);m=e.to_mesh();step=max(1,len(m.vertices)//200);moving[o.name]=[tuple(e.matrix_world@v.co) for v in list(m.vertices)[::step]];e.to_mesh_clear()
 poses={b.name:tuple(x for row in b.matrix for x in row) for b in rig.pose.bones}
 clouds={o.name:tuple(o.location) for o in s.objects if o.name.startswith('Animated sculpted cumulus')}
 return objects,roots,moving,poses,clouds
samples=[snap(f) for f in (1,17,33,48)];a=samples[0]
assert all(a[0]==q[0] and a[1]==q[1] for q in samples[1:])
assert len(rig.data.bones)==31
moving={}
for n,v in a[2].items():
 dis=max((Vector(x)-Vector(y)).length for q in samples[1:] for x,y in zip(v,q[2][n]));assert dis>0,n;moving[n]=dis
pose_count=sum(any(a[3][n]!=q[3][n] for q in samples[1:]) for n in a[3]);assert pose_count>10
clouds=sum(any(a[4][n]!=q[4][n] for q in samples[1:]) for n in a[4]);assert clouds==len(a[4])
receipt={'frame_count':48,'fixed_rock_and_land_transforms':len(a[0]),'plant_root_positions_unchanged':len(a[1]),'moving_water_meshes':len(moving),'max_mesh_displacements':moving,'rig_bones':31,'animated_bones':pose_count,'moving_clouds':clouds,'frames':frames,'no_image_backplate':not any(o.type=='EMPTY' and o.empty_display_type=='IMAGE' for o in s.objects)}
(P/'r23-geometry-receipt.json').write_text(json.dumps(receipt,indent=2));print(receipt)
