"""Render two exact high-resolution garment trajectories in a matched studio."""
import sys,pathlib,math
import bpy,numpy as np
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:];root=pathlib.Path(args[0]);out=root/'comparison-frames';out.mkdir(exist_ok=True);data=np.load(root/'highres-transfer.npz');candidate=data['candidate'];control=data['control'];scene=bpy.context.scene
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE');body=bpy.data.objects['body'];garment=bpy.data.objects['robe'];belt=bpy.data.objects['belt']
for o in bpy.data.objects:o.hide_render=True
for o in [body,belt]:
 for m in o.modifiers:
  if m.type=='ARMATURE':m.object=rig;m.show_viewport=True;m.show_render=True;m.use_deform_preserve_volume=True
# Eliminate physics re-evaluation; actual simulation is already cached in the verified trajectory.
for o in bpy.data.objects:
 for m in o.modifiers:
  if m.type=='CLOTH':m.show_viewport=False;m.show_render=False

def mat(name,c,rough):
 m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough;return m
linen=mat('Natural woven linen',(.43,.34,.23),.83);nt=linen.node_tree;p=nt.nodes.get('Principled BSDF');noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=170;noise.inputs['Detail'].default_value=2;bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.014;nt.links.new(noise.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],p.inputs['Normal']);skin=mat('Warm skin',(.34,.18,.10),.65);leather=mat('Natural leather',(.12,.06,.025),.72);floor_m=mat('Studio floor',(.11,.12,.13),.88)

def create(name,source,material,offset):
 m=bpy.data.meshes.new(name);m.from_pydata([x.co[:] for x in source.data.vertices],[],[list(p.vertices) for p in source.data.polygons]);m.update();m.materials.append(material);m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));o=bpy.data.objects.new(name,m);scene.collection.objects.link(o);o.location.x=offset;return o
actors=[]
for index,shift in enumerate([-.65,.65]):
 actors.append((create('body '+str(index),body,skin,shift),create('belt '+str(index),belt,leather,shift),create('cloth '+str(index),garment,linen,shift)))

def light(name,location,power,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=location;o.rotation_euler=(Vector((0,0,.8))-o.location).to_track_quat('-Z','Y').to_euler()
light('Broad warm key',(-2,-3,3),500,3,(1,.85,.66));light('Soft fill',(2,-2,2),220,2.5,(.72,.84,1));light('Edge',(0,2,2.4),300,2,(1,.78,.55))
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.001));o=bpy.context.object;o.data.materials.append(floor_m)
cam=bpy.data.cameras.new('Matched camera');cam.type='ORTHO';cam.ortho_scale=2.85;o=bpy.data.objects.new('Matched camera',cam);scene.collection.objects.link(o);o.location=(0,-6,1.52);o.rotation_euler=(Vector((0,0,.64))-o.location).to_track_quat('-Z','Y').to_euler();scene.camera=o
world=bpy.data.worlds.new('Studio ambience');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.27,.32,1);world.node_tree.nodes['Background'].inputs[1].default_value=.18;scene.world=world
scene.render.engine='CYCLES';scene.cycles.samples=20;scene.cycles.use_denoising=False;scene.render.resolution_x=720;scene.render.resolution_y=480;scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX';scene.render.film_transparent=False;scene.render.threads_mode='FIXED';scene.render.threads=8

def evaluate(obj,dg):
 x=obj.evaluated_get(dg);m=x.to_mesh();a=np.array([tuple(x.matrix_world@v.co) for v in m.vertices]);x.to_mesh_clear();return a
selection=[int(x) for x in args[1].split(',')] if len(args)>1 else [*range(0,len(candidate),3),len(candidate)-1]
for i in selection:
 scene.frame_set(i+1);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();b=evaluate(body,dg);bt=evaluate(belt,dg)
 for (bod,be,cl),v in zip(actors,[control[i],candidate[i]]):
  for obj,vals in [(bod,b),(be,bt),(cl,v)]:obj.data.vertices.foreach_set('co',np.asarray(vals,np.float32).ravel());obj.data.update()
 scene.render.filepath=str(out/f'frame-{i:03d}.png');bpy.ops.render.render(write_still=True);print('COMPLETE',i,flush=True)
