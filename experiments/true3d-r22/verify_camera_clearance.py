import bpy,json
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
P=Path(__file__).resolve().parent
sc=bpy.context.scene
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'))
root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
rig_names={o.name for o in col.objects}
frames=[]
for f in range(1,49):
 sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();coords=[]
 for o in col.objects:
  if o.type!='MESH':continue
  e=o.evaluated_get(dg);mesh=e.to_mesh()
  step=max(1,len(mesh.vertices)//80)
  for i in range(0,len(mesh.vertices),step):coords.append(world_to_camera_view(sc,sc.camera,e.matrix_world@mesh.vertices[i].co))
  e.to_mesh_clear()
 xs=[p.x for p in coords];ys=[p.y for p in coords];zs=[p.z for p in coords]
 bound=[min(xs),min(ys),max(xs),max(ys)]
 point=root.matrix_world.translation;cam=sc.camera.matrix_world.translation;delta=point-cam
 hit,loc,normal,index,obj,matrix=sc.ray_cast(dg,cam,delta.normalized(),distance=delta.length+.02)
 blocked=bool(hit and obj.name not in rig_names)
 assert not blocked,(f,obj.name if hit else '')
 assert min(zs)>0 and min(xs)>0 and min(ys)>0 and max(xs)<1 and max(ys)<1,(f,bound)
 frames.append({'frame':f,'sampled_projected_vertices':len(coords),'bounds':bound,'camera_to_body_clear':not blocked})
(P/'camera-clearance-receipt.json').write_text(json.dumps({'actual_blender_camera':True,'frames':frames,'all_body_rays_clear':True,'all_projected_bounds_inside':True},indent=2))
