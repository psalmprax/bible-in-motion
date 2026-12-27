import bpy,sys,math,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=16;S.cycles.use_denoising=True;S.render.resolution_x=1500;S.render.resolution_y=640
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.42,.55,1);C={'robe':(.75,.68,.55),'mantle':(.3,.05,.04),'collider':(.5,.3,.2)}
for i,n in enumerate(sys.argv[1:]):
    for j,r in enumerate((0,160)):
        with bpy.data.libraries.load(os.path.abspath(f'cast/{n}.blend')) as (a,b):b.objects=a.objects
        for o in b.objects:
            S.collection.objects.link(o);o.data.shade_smooth();o.location=((i*2+j)*1.35,0,0);o.rotation_euler=(0,0,math.radians(r));m=bpy.data.materials.new('m');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*C[o.name.split('_')[1].split('.')[0]],1);o.data.materials.clear();o.data.materials.append(m)
l=bpy.data.lights.new('k','SUN');l.energy=3;lo=bpy.data.objects.new('k',l);lo.rotation_euler=(.9,.2,.6);S.collection.objects.link(lo);n=len(sys.argv)-1
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.type='ORTHO';cd.ortho_scale=1.35*2*n+.6;cam.location=((2*n-1)*1.35/2,-20,1.4);cam.rotation_euler=(math.radians(88),0,0);S.render.filepath=os.path.abspath('l.png');bpy.ops.render.render(write_still=True)
