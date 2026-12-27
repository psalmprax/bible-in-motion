import sys,bpy,math,pathlib,numpy as np
from mathutils import Vector
out=pathlib.Path(sys.argv[-1]);out.mkdir(exist_ok=True)
s=bpy.context.scene
# Keep asset geometry, remove all existing scene objects from render by hiding.
for o in bpy.data.objects:o.hide_render=True
m=bpy.data.materials.new('Neutral clay');m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.42,.34,.29,1);p.inputs['Roughness'].default_value=.55
ms=bpy.data.materials.new('Sclera');ms.use_nodes=True;p=ms.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.55,.47,.42,1);p.inputs['Roughness'].default_value=.24
mi=bpy.data.materials.new('Iris');mi.use_nodes=True;p=mi.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.071,.026,.008,1);p.inputs['Roughness'].default_value=.34

def area(name,loc,power,size,col):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=col;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,.01))-o.location).to_track_quat('-Z','Y').to_euler()
area('Soft key',(-.4,-.65,.55),20,.5,(1,.89,.76));area('Fill',(.45,-.5,.15),10,.44,(.8,.89,1));area('Rim',(.18,.35,.30),25,.3,(1,.83,.62));w=bpy.data.worlds.new('Studio');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.08,.08,.08,1);w.node_tree.nodes['Background'].inputs[1].default_value=.3;s.world=w
camd=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',camd);s.collection.objects.link(cam);s.camera=cam;cam.location=(.22,-.76,.04);cam.rotation_euler=(Vector((0,0,-.055))-cam.location).to_track_quat('-Z','Y').to_euler();camd.lens=83;camd.sensor_fit='HORIZONTAL';s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=400;s.render.resolution_y=480;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=8;s.view_settings.view_transform='AgX';s.render.image_settings.file_format='PNG'
for name in ['Head (Animation) - Realistic','Head (Sculpting) - Realistic']:
 c=bpy.data.collections[name];eyes=[o for o in c.objects if 'sclera' in o.name];center=sum((o.matrix_world.translation for o in eyes),Vector())/2;sep=(eyes[0].matrix_world.translation-eyes[1].matrix_world.translation).length;scale=.062/sep
 copied=[]
 for o in c.objects:
  if o.type!='MESH':continue
  q=o.copy();q.data=o.data.copy();q.parent=None;M=o.matrix_world.copy();M.translation=(M.translation-center)*scale;M=__import__('mathutils').Matrix.Diagonal((scale,scale,scale,1))@M if False else M
  for i in range(3):
   for j in range(3):M[i][j]*=scale
  s.collection.objects.link(q);q.matrix_world=M;q.hide_render=False;q.hide_viewport=False;q.data.materials.clear();q.data.materials.append(mi if 'iris' in q.name else ms if 'sclera' in q.name else m);q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons));copied.append(q)
 s.render.filepath=str(out/('anim.png' if 'Animation' in name else 'sculpt.png'));bpy.ops.render.render(write_still=True)
 for o in copied:bpy.data.objects.remove(o,do_unlink=True)
