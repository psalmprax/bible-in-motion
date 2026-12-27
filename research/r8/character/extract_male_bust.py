"""Extract a mature male bust from the separate official CC0 full body sculpt.
Only geometry is derived here; source license and exact extraction retained.
"""
import bpy,bmesh,json,pathlib,sys,numpy as np,hashlib
from mathutils import Matrix,Vector
args=sys.argv[sys.argv.index('--')+1:];source=pathlib.Path(args[0]);out=pathlib.Path(args[1]);names=['GEO-body_male_realistic','GEO-body_male_realistic.eye.L','GEO-body_male_realistic.eye.R','GEO-head_animation_realistic.iris.L','GEO-head_animation_realistic.iris.R']
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
with bpy.data.libraries.load(str(source),link=False) as(a,b):assert all(x in a.objects for x in names);b.objects=names
body,L,R,IL,IR=b.objects
for o in b.objects:bpy.context.scene.collection.objects.link(o);o.hide_viewport=False;o.hide_render=False
bpy.context.view_layer.update();m=body.modifiers[0];m.levels=2;m.render_levels=2;bpy.context.view_layer.update();ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get());body.data=mesh
for md in list(body.modifiers):body.modifiers.remove(md)
bm=bmesh.new();bm.from_mesh(mesh);remove=[v for v in bm.verts if v.co.z<1.38];bmesh.ops.delete(bm,geom=remove,context='VERTS');bm.to_mesh(mesh);bm.free();mesh.update();assert len(mesh.vertices)>3000
# Names follow the same interface as the CC0 bust; native body eyes set their own alignment.
body.name='GEO-head_animation_realistic';L.name=body.name+'.sclera.L';R.name=body.name+'.sclera.R'
for eye,ir,side in [(L,IL,'L'),(R,IR,'R')]:
  # Align the inner iris object with the source male eye center; an outer radial material is used in render.
  W=ir.matrix_world.copy();W.translation=eye.matrix_world.translation;ir.matrix_world=W;ir.name=body.name+'.iris.'+side
for t in list(bpy.data.texts):bpy.data.texts.remove(t)
bpy.context.view_layer.update();rows=[]
for o in [body,L,R,IL,IR]:
 v=np.array([v.co[:] for v in o.data.vertices],np.float32);rows.append({'name':o.name,'vertices':len(v),'faces':len(o.data.polygons),'sha256':hashlib.sha256(v.tobytes()).hexdigest(),'matrix_world':[list(r) for r in o.matrix_world]})
bpy.ops.wm.save_as_mainfile(filepath=str(out));r={'status':'PASS','license':'CC0','source_url':'https://mirror.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip','source_archive_sha256':'811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515','derived_asset_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'edits':'Level-2 multires evaluated full-body mature male sculpt; cropped at local z=1.38 and renamed interface, retained eye geometry and aligned independent inner iris. Original CC0 source preserved separately.','objects':rows};out.with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n');print(rows)
