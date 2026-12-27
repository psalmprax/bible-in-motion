import bpy,json,sys,numpy as np
out=[]
for cname in ['Head (Animation) - Realistic','Head (Sculpting) - Realistic','Body Male - Realistic']:
 c=bpy.data.collections[cname];rows=[]
 for o in c.objects:
  if o.type!='MESH':continue
  a=np.array([v.co[:] for v in o.data.vertices]);rows.append({'name':o.name,'vertices':len(a),'faces':len(o.data.polygons),'uv':list(o.data.uv_layers.keys()),'shape_keys':list(o.data.shape_keys.key_blocks.keys()) if o.data.shape_keys else [],'modifiers':[{ 'type':m.type,'levels':getattr(m,'levels',None),'render_levels':getattr(m,'render_levels',None),'sculpt_levels':getattr(m,'sculpt_levels',None),'total_levels':getattr(m,'total_levels',None)} for m in o.modifiers], 'bounds':[a.min(0).tolist(),a.max(0).tolist()],'matrix':[list(r) for r in o.matrix_world],'asset':o.asset_data.description if o.asset_data else None})
 out.append({'collection':cname,'objects':rows})
print(json.dumps(out,indent=2));open(sys.argv[-1],'w').write(json.dumps(out,indent=2))
