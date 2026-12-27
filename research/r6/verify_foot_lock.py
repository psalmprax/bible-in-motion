import sys,json,math,pathlib
from mathutils import Vector
import bpy,numpy as np
sys.path.insert(0,str(pathlib.Path(__file__).parent));from foot_lock import plant_feet,set_plant_weight
r=next(o for o in bpy.data.objects if o.type=='ARMATURE');root=r.pose.bones['root'];scene=bpy.context.scene
# Test root motion under two stationary foot contacts; a real ground height must be authored separately.
rest=root.matrix.copy();ankles={s:(r.matrix_world@r.pose.bones['foot.'+s].head).copy() for s in ('L','R')};orient={s:(r.matrix_world@r.pose.bones['foot.'+s].matrix).to_quaternion() for s in ('L','R')};ctl=plant_feet(r)
body=bpy.data.objects['body'];
for m in body.modifiers:
 if m.type=='ARMATURE':m.object=r;m.show_viewport=True;m.show_render=True
bpy.context.view_layer.update();sole_ids=[v.index for v in body.data.vertices if v.co.z<.012]
assert sole_ids
def sole_positions():
 dg=bpy.context.evaluated_depsgraph_get();obj=body.evaluated_get(dg);mesh=obj.to_mesh();a=np.array([tuple(obj.matrix_world@mesh.vertices[i].co) for i in sole_ids]);obj.to_mesh_clear();return a
sole_rest=sole_positions()
def sample(locked):
 for s in ctl:set_plant_weight(ctl,s,float(locked))
 rows=[]
 for i in range(61):
  t=i/60;M=rest.copy();M.translation+=Vector((.040*math.sin(2*math.pi*t),.020*math.sin(4*math.pi*t),-.055*math.sin(math.pi*t)**2));root.matrix=M;bpy.context.view_layer.update()
  q={s:(r.matrix_world@r.pose.bones['foot.'+s].head) for s in ctl};ang={s:(r.matrix_world@r.pose.bones['foot.'+s].matrix).to_quaternion().rotation_difference(orient[s]).angle for s in ctl}
  sole=sole_positions();rows.append({'t':t,'sole_max_vertex_drift_m':float(np.linalg.norm(sole-sole_rest,axis=1).max()),'sole_min_z_m':float(sole[:,2].min()),'ankle_displacement_m':{s:float((v-ankles[s]).length) for s,v in q.items()},'foot_angular_error_rad':{s:min(float(v),2*math.pi-float(v)) for s,v in ang.items()}})
 root.matrix=rest;bpy.context.view_layer.update();return rows
base=sample(False);candidate=sample(True); maximum=lambda rows,k:max(v for row in rows for v in row[k].values());u=maximum(base,'ankle_displacement_m');v=maximum(candidate,'ankle_displacement_m');angular=maximum(candidate,'foot_angular_error_rad');report={'status':'PASS' if v<.002 and angular<.015 and max(x['sole_max_vertex_drift_m'] for x in base)>.03 and max(x['sole_max_vertex_drift_m'] for x in candidate)<.004 else 'FAIL','frames':61,'sole_vertices':len(sole_ids),'baseline_max_sole_vertex_drift_m':max(x['sole_max_vertex_drift_m'] for x in base),'candidate_max_sole_vertex_drift_m':max(x['sole_max_vertex_drift_m'] for x in candidate),'candidate_max_sole_penetration_m':max(0,-min(x['sole_min_z_m'] for x in candidate)),'baseline_max_ankle_displacement_m':u,'candidate_max_ankle_displacement_m':v,'candidate_max_orientation_error_rad':angular,'rows':{'baseline':base,'candidate':candidate},'limitations':['ankle and near-sole mesh sampled on flat rest ground; not full collision or terrain','planted phase only; no gait or cloth dynamics','one restored male rig tested']};print({k:v for k,v in report.items() if k!='rows'});out=pathlib.Path(sys.argv[sys.argv.index('--')+1]);out.write_text(json.dumps(report,indent=2)+'\n');assert report['status']=='PASS'
