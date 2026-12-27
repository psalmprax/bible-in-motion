"""Audit restored dressed rig; independently verify articulated body/cloth response."""
import bpy,json,sys,numpy as np
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1]);o={v.name:v for v in bpy.data.objects};rig=next(v for v in o.values()if v.type=='ARMATURE')
meshes=[v for v in o.values()if v.type=='MESH']
for v in meshes:
 for m in v.modifiers:
  if m.type=='ARMATURE':assert m.object==rig;m.show_viewport=True;m.show_render=True
bpy.context.view_layer.update()
def coords(v):
 dg=bpy.context.evaluated_depsgraph_get();ev=v.evaluated_get(dg);me=ev.to_mesh();a=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);ev.to_mesh_clear();return a.reshape(-1,3)
before={v.name:coords(v)for v in meshes}
for name,axis,theta in [('upperarm01.L',1,.21),('head',2,.12)]:
 b=rig.pose.bones[name];b.rotation_mode='XYZ';b.rotation_euler[axis]+=theta
bpy.context.view_layer.update()
rows=[]
for v in meshes:
 f=before[v.name];g=coords(v);assert f.shape==g.shape;dist=np.linalg.norm(g-f,axis=1);rows.append({'mesh':v.name,'vertices':len(g),'moved_over_0_1mm':int((dist>.0001).sum()),'max_local_displacement_m':float(dist.max())})
assert next(x for x in rows if x['mesh']=='body')['moved_over_0_1mm']>100
assert next(x for x in rows if x['mesh']=='robe')['moved_over_0_1mm']>100
assert all(next(x for x in rows if x['mesh']==k)['moved_over_0_1mm']>0 for k in ('eyeL','eyeR'))
r={'bones':len(rig.data.bones),'mesh_count':len(rows),'pose_change':{'upperarm01.L_Y_radians':.21,'head_Z_radians':.12},'results':rows,'status':'PASS_ARTICULATED_MESH_RESPONSE'}
out.write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
