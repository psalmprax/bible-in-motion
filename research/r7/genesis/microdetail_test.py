"""Small matched Blender material render (not a face study)."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from skin_microdetail import add_skin_microdetail
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
m=bpy.data.materials.new('Control skin-like material');m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.38,.18,.09,1);p.inputs['Roughness'].default_value=.48;p.inputs['Subsurface Weight'].default_value=.12
n=m.copy();n.name='R7 CC0 pores';b=add_skin_microdetail(n,scale=90,height=.000075,strength=.75)
for j,mat in enumerate((m,n)):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.022,location=((j-.5)*.056,0,0));o=bpy.context.object;o.data.materials.append(mat);o.data.shade_smooth()
cam=bpy.data.cameras.new('macro');o=bpy.data.objects.new('macro',cam);s.collection.objects.link(o);s.camera=o;cam.type='ORTHO';cam.ortho_scale=.122;o.location=(0,-.18,.025);o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
for name,pos,energy,size in [('Key',(-.045,-.05,.05),3,.035),('Fill',(.07,-.04,.02),.7,.06)]:
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
s.world.color=(.035,.035,.035);s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=400;s.render.resolution_y=220;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX';s.render.filepath=str(Path(__file__).parent/'microdetail-test.png');bpy.ops.render.render(write_still=True)
print('SKIN_MICRODETAIL_PASS',b.inputs['Distance'].default_value,flush=True)
