import bpy,pathlib,json,sys,numpy as np
root=pathlib.Path(sys.argv[sys.argv.index('--')+1]);rows=[]
for p in sorted(root.rglob('*.gltf')):
 before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(p));objects=[x for x in bpy.data.objects if x not in before and x.type=='MESH'];bpy.context.view_layer.update();r=[]
 for o in objects:
  a=np.array([tuple(o.matrix_world@__import__('mathutils').Vector(x)) for x in o.bound_box]);r.append({'object':o.name,'vertices':len(o.data.vertices),'faces':len(o.data.polygons),'bbox_min':a.min(0).tolist(),'bbox_max':a.max(0).tolist(),'dims':(a.max(0)-a.min(0)).tolist(),'materials':[m.name for m in o.data.materials]})
 rows.append({'asset':p.parent.name,'objects':r});print(p.parent.name,[(x['object'],x['vertices'],[round(z,3) for z in x['dims']]) for x in r],flush=True)
 for o in list(bpy.data.objects):
  if o not in before:bpy.data.objects.remove(o,do_unlink=True)
(root.parent/'asset-inventory.json').write_text(json.dumps(rows,indent=2)+'\n')
