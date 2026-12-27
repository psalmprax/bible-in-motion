"""Extract exact selected CC0 source geometry; no source scripts executed."""
import sys,bpy,pathlib,hashlib,json,numpy as np
args=sys.argv[sys.argv.index('--')+1:];source=pathlib.Path(args[0]);out=pathlib.Path(args[1]);names=[]
for kind in ['animation','sculpting']:
 base='GEO-head_'+kind+'_realistic';names.extend([base,base+'.sclera.L',base+'.sclera.R',base+'.iris.L',base+'.iris.R'])
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
with bpy.data.libraries.load(str(source),link=False) as(a,b):
 assert all(x in a.objects for x in names);b.objects=names
for o in b.objects:bpy.context.scene.collection.objects.link(o);o.hide_viewport=False;o.hide_render=False
bpy.context.view_layer.update();rows=[]
for o in b.objects:
 v=np.array([v.co[:] for v in o.data.vertices],np.float32);f=[list(p.vertices) for p in o.data.polygons];rows.append({'name':o.name,'vertices':len(v),'faces':len(f),'mesh_vertices_sha256':hashlib.sha256(v.tobytes()).hexdigest(),'topology_sha256':hashlib.sha256(json.dumps(f,separators=(',',':')).encode()).hexdigest(),'matrix_world':[list(r) for r in o.matrix_world]})
for t in list(bpy.data.texts):bpy.data.texts.remove(t)
bpy.ops.wm.save_as_mainfile(filepath=str(out));r={'status':'PASS_EXACT_SELECTED_ASSETS','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'source_license':'CC0','source_url':'https://mirror.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip','source_archive_sha256':'811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515','objects':rows};out.with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n');print('SELECTED',len(rows))
