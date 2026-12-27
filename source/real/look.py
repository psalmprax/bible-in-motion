import bpy,sys,math,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
with bpy.data.libraries.load('frozen.blend') as (a,b):b.objects=a.objects
for o in b.objects:
    S.collection.objects.link(o)
    for p in o.data.polygons:p.use_smooth=True
C={'F_robe':(.75,.68,.55),'F_mantle':(.45,.05,.04),'F_collider':(.5,.3,.2)}
for o in S.objects:
    m=bpy.data.materials.new(o.name);m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*C[o.name],1);o.data.materials.clear();o.data.materials.append(m)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.42,.55,1)
l=bpy.data.lights.new('k','SUN');l.energy=3;l.angle=.05;lo=bpy.data.objects.new('k',l);lo.rotation_euler=(.9,.2,.6);S.collection.objects.link(lo)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.lens=60
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=360;S.render.resolution_y=560
for i,a in enumerate((0,150,215)):
    r=math.radians(a);cam.location=(5*math.sin(r),-5*math.cos(r),1.2);d=Vector((0,0,.92))-cam.location;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();S.render.filepath=os.path.abspath(f'l{i}.png');bpy.ops.render.render(write_still=True)
