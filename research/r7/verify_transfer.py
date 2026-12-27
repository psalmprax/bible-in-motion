import sys,json,time,pathlib,math
import numpy as np,bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(pathlib.Path(__file__).parent));from cloth_transfer import bind,secondary_motion,clearance_repair,interior_votes
args=sys.argv[sys.argv.index('--')+1:];out=pathlib.Path(args[0]);full='all' in args[1:];repair='repair' in args[1:];parity='parity' in args[1:];v=np.load(out/'cloth-trajectory.npz');candidate=v['candidate'];control=v['control'];rest=v['rest'];scene=bpy.context.scene
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE');garment=bpy.data.objects['robe'];body=bpy.data.objects['body'];proxy=bpy.data.objects['R7 simulated skirt proxy'];proxy.data.calc_loop_triangles();tris=np.array([p.vertices[:] for p in proxy.data.loop_triangles]);high=np.array([x.co[:] for x in garment.data.vertices]);indices,weights,distance=bind(high,rest,tris);assert np.max(np.abs(weights.sum(axis=1)-1))<1e-6
# Verify exact zero effect when candidate and control are identical, and exact weighted translation.
assert np.array_equal(secondary_motion(high,control[0],control[0],indices,weights),high)
shift=np.array([.003,-.002,.001]);assert np.max(np.abs(secondary_motion(high,control[0]+shift,control[0],indices,weights)-high-shift))<1e-8
# Avoid double skeletal deformation on the source garment. Its original vertex order is intact.
garment.hide_viewport=False;garment.hide_render=True
for m in garment.modifiers:
 if m.type=='ARMATURE':m.object=rig;m.show_viewport=True;m.show_render=True;m.use_deform_preserve_volume=True
# Disable heavy cloth dependency after loading the saved trajectory.
for o in bpy.data.objects:
 for m in o.modifiers:
  if m.type=='CLOTH':m.show_viewport=False;m.show_render=False
free=np.where(high[:,2]<.83)[0];pinned=np.where(high[:,2]>.99)[0];edges=np.array([e.vertices[:] for e in garment.data.edges]);rest_len=np.linalg.norm(high[edges[:,0]]-high[edges[:,1]],axis=1);valid=rest_len>1e-5

def evaluate(obj,dg,faces=False):
 o=obj.evaluated_get(dg);m=o.to_mesh();a=np.array([tuple(o.matrix_world@x.co) for x in m.vertices]);f=[tuple(p.vertices) for p in m.polygons] if faces else None;o.to_mesh_clear();return a,f

def deep_count(verts,tree):
 count=0;alarms=0;ambiguous=0
 for x in verts:
  p,n,i,d=tree.find_nearest(Vector(x));suspect=bool(p is not None and (Vector(x)-p).dot(n)<-.006)
  if not suspect:continue
  alarms+=1
  if parity:
   votes=sum(interior_votes(x,tree));count+=int(votes>=2);ambiguous+=int(votes in (1,2))
  else:count+=1
 return count,alarms,ambiguous
adj=[[] for _ in high]
for i,j in edges:adj[int(i)].append(int(j));adj[int(j)].append(int(i))
rows=[];baked=[];fk_all=[]
for i in range(len(candidate)):
 scene.frame_set(i+1);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();fk,_=evaluate(garment,dg);assert fk.shape==high.shape
 a=secondary_motion(fk,candidate[i],control[i],indices,weights);repair_metrics=None;tree=None
 if repair:
  B,F=evaluate(body,dg,True);tree=BVHTree.FromPolygons([Vector(x) for x in B],F,all_triangles=False);a,repair_metrics=clearance_repair(a,tree,free,adj)
 delta=np.linalg.norm(a-fk,axis=1);rel=np.linalg.norm(a[edges[:,0]]-a[edges[:,1]],axis=1)[valid]/np.maximum(np.linalg.norm(fk[edges[:,0]]-fk[edges[:,1]],axis=1)[valid],1e-5)
 # Signed nearest body distance independently checked for every free vertex at six fixed frames.
 check=full or i in {0,7,14,21,28,len(candidate)-1};dc=dbc=upper_a=upper_b=None;alarms=ambiguous=upper_alarms=upper_ambiguous=None
 if check:
  if tree is None:
   B,F=evaluate(body,dg,True);tree=BVHTree.FromPolygons([Vector(x) for x in B],F,all_triangles=False)
  dc,alarms,ambiguous=deep_count(a[free],tree);dbc,_,_=deep_count(fk[free],tree);upper_a,upper_alarms,upper_ambiguous=deep_count(a[high[:,2]>=.83],tree);upper_b,_,_=deep_count(fk[high[:,2]>=.83],tree)
 rows.append({'frame':i+1,'free_rms_m':float(np.sqrt(np.mean(delta[free]**2))),'pinned_max_m':float(delta[pinned].max()),'relative_edge_stretch_p95':float(np.quantile(rel,.95)),'relative_edge_stretch_p99':float(np.quantile(rel,.99)),'min_z':float(a[:,2].min()),'candidate_deep_body_intersections':dc,'control_deep_body_intersections':dbc,'clearance_repair':repair_metrics,'candidate_signed_distance_alarms':alarms,'candidate_ambiguous_ray_votes':ambiguous,'candidate_upper_signed_distance_alarms':upper_alarms,'candidate_upper_ambiguous_ray_votes':upper_ambiguous,'candidate_upper_deep_intersections':upper_a,'control_upper_deep_intersections':upper_b});baked.append(a.astype(np.float32));fk_all.append(fk.astype(np.float32));print('TRANSFER',rows[-1],flush=True)
np.savez_compressed(out/'highres-transfer.npz',candidate=np.stack(baked),control=np.stack(fk_all),indices=indices,weights=weights,distance=distance)
report={'status':'MEASURED','source_vertices':len(high),'proxy_vertices':len(rest),'frames':len(rows),'max_bind_distance_m':float(distance.max()),'p95_bind_distance_m':float(np.quantile(distance,.95)),'max_pinned_displacement_m':max(r['pinned_max_m'] for r in rows),'max_free_rms_m':max(r['free_rms_m'] for r in rows),'max_p95_edge_stretch':max(r['relative_edge_stretch_p95'] for r in rows),'max_p99_edge_stretch':max(r['relative_edge_stretch_p99'] for r in rows),'min_z':min(r['min_z'] for r in rows),'clearance_repair_enabled':repair,'max_clearance_repair_m':max((r['clearance_repair'] or {}).get('max_total_displacement_m',0) for r in rows),'corrected_frame_count':sum(bool((r['clearance_repair'] or {}).get('directly_repaired_vertices')) for r in rows),'ray_parity_enabled':parity,'signed_distance_alarms_total':sum(r['candidate_signed_distance_alarms'] or 0 for r in rows),'ambiguous_ray_votes_total':sum((r['candidate_ambiguous_ray_votes'] or 0)+(r['candidate_upper_ambiguous_ray_votes'] or 0) for r in rows),'collision_frames':sum(r['candidate_deep_body_intersections'] is not None for r in rows),'upper_candidate_intersection_sum':sum(r['candidate_upper_deep_intersections'] or 0 for r in rows),'upper_control_intersection_sum':sum(r['control_upper_deep_intersections'] or 0 for r in rows),'candidate_intersection_sum':sum(r['candidate_deep_body_intersections'] or 0 for r in rows),'control_intersection_sum':sum(r['control_deep_body_intersections'] or 0 for r in rows),'zero_transfer_exact':True,'translation_test':True,'rows':rows,'limitations':['Barycentric delta interpolation; no high-resolution physics solve','nearest-surface alarms with optional majority ray-parity validation; not exhaustive triangle collision proof','one dressed rig and shot motion; sleeves remain guided']};(out/'transfer-receipt.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='rows'},flush=True)
