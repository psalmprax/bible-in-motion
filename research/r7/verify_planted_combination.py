import sys,bpy,json,pathlib,numpy as np
out=pathlib.Path(sys.argv[sys.argv.index('--')+1]);s=bpy.context.scene;r=next(o for o in bpy.data.objects if o.type=='ARMATURE');b=bpy.data.objects['body'];
for m in b.modifiers:
 if m.type=='ARMATURE':m.object=r;m.show_viewport=True;m.show_render=True
for o in bpy.data.objects:
 for m in o.modifiers:
  if m.type=='CLOTH':m.show_viewport=False;m.show_render=False
ids=[v.index for v in b.data.vertices if v.co.z<.012]
def state(i):
 s.frame_set(i);bpy.context.view_layer.update();ankle=np.array([tuple(r.matrix_world@r.pose.bones['foot.'+k].head) for k in ('L','R')]);dg=bpy.context.evaluated_depsgraph_get();o=b.evaluated_get(dg);mesh=o.to_mesh();a=np.array([tuple(o.matrix_world@mesh.vertices[j].co) for j in ids]);o.to_mesh_clear();return ankle,a
base,sole=state(1);rows=[]
for f in range(1,37):
 a,m=state(f);rows.append({'frame':f,'ankle_max_m':float(np.linalg.norm(a-base,axis=1).max()),'sole_max_m':float(np.linalg.norm(m-sole,axis=1).max())})
r={'status':'PASS' if max(x['ankle_max_m'] for x in rows)<.002 and max(x['sole_max_m'] for x in rows)<.004 else 'FAIL','frames':36,'sole_vertices':len(ids),'max_ankle_drift_m':max(x['ankle_max_m'] for x in rows),'max_sole_drift_m':max(x['sole_max_m'] for x in rows),'rows':rows};out.write_text(json.dumps(r,indent=2)+'\n');print({k:v for k,v in r.items() if k!='rows'});assert r['status']=='PASS'
