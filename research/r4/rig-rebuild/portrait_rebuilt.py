"""Use the project's original reconstructed dressed rig and facial pipeline."""
import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import bpy,math,json,numpy as np
from mathutils import Vector
import actor,face3,hq
actor.HS=(1.03,1.02,1.02);actor.NW=(1.,1.)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
a=actor.Actor('man',{'head/head-oval':.50,'nose/nose-hump-incr':.33,'C:inner-decr':.17,'E:height2-incr':0.},hair=None,beard=None,brow=None,skin='olive',cols={'robe':'linen'},age=.30,seed=17)
B=a.O['body'];me=B.data;a.NN=np.empty(a.n*3,np.float32);me.vertices.foreach_get('normal',a.NN);a.NN=a.NN.reshape(-1,3);T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);a.T=T.reshape(-1,3);a.at_=lambda n,v:me.attributes[n].data.foreach_set('value',v.astype(np.float32))
me.materials.clear();me.materials.append(hq.skin2(actor.SKIN['olive'],.37,0))
face3.photo(a,actor.SKIN['olive'],'olive',.37,False);face3.eyes(a)
hq.hairs(a,.145,36000,(.016,.008,.0038),part=.52,wave=1.05,rad=.00013,seed=17,clump=420)
hq.beard2(a,.026,30000,(.015,.007,.003),wave=.60,rad=.00013,seed=18,grey=.065)
hq.brows(a,(.018,.010,.005),n=500,seed=19,thick=.9)
hq.mouth(a)
for k,o_ in a.O.items():
 if k not in ('robe','tunic','sheet'):continue
 me_=o_.data;P=np.empty(len(me_.vertices)*3,np.float32);me_.vertices.foreach_get('co',P);P=P.reshape(-1,3);Q=np.stack([P[:,0]+.7*P[:,1],P[:,2],0*P[:,0]],1);at=me_.attributes.get('flat') or me_.attributes.new('flat','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',Q.astype(np.float32).ravel());me_.materials.clear();me_.materials.append(hq.linen('Worn linen',(.43,.32,.20),dirt=.29))

bpy.context.view_layer.update()
# Actual skeleton pose, not a rescaled flat cutout.
for name,axis,deg in [('head','Z',4),('neck01','Y',3)]:
 if name in a.r.pose.bones:a.R(name,axis,deg)
bpy.context.view_layer.update()
E_=(a.r.matrix_world@a.r.pose.bones['eye.L'].head+a.r.matrix_world@a.r.pose.bones['eye.R'].head)/2
cam=bpy.data.cameras.new('Portrait');o=bpy.data.objects.new('Portrait',cam);s.collection.objects.link(o);s.camera=o;cam.lens=83;cam.sensor_fit='HORIZONTAL';o.location=E_+Vector((.25,-1.05,.015));o.rotation_euler=(E_+Vector((0,0,-.078))-o.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(E_-o.location).length;cam.dof.aperture_fstop=4.5
w=bpy.data.worlds.new('W');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.13,.17,.22,1);w.node_tree.nodes['Background'].inputs[1].default_value=.4
bpy.ops.mesh.primitive_cube_add(size=2,location=E_+Vector((0,.95,-.35)));wall=bpy.context.object;wall.scale=(2,.14,2);wall.data.materials.append(actor.mat('Clay plaster',(.18,.115,.07),.90,noise=(.32,.22,.14),bump=.24,scale=8))
def ar(p,e,sz,col):
 l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=sz;l.color=col;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=E_+Vector(p);o.rotation_euler=(E_-o.location).to_track_quat('-Z','Y').to_euler()
ar((-1.,-1.,.55),32,.6,(1,.82,.62));ar((.6,.8,.5),23,.55,(.8,.89,1));ar((.8,-1.,.09),9,.9,(.70,.81,1))
s.render.engine='CYCLES';s.render.resolution_x=540;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.film_transparent=False;s.cycles.samples=88;s.cycles.use_denoising=False;s.cycles.max_bounces=5;s.render.threads_mode='FIXED';s.render.threads=8;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.05
s.render.image_settings.file_format='PNG';s.render.filepath=sys.argv[sys.argv.index('--')+1];bpy.ops.render.render(write_still=True)
print('SOURCE RIG PORTRAIT RENDERED',flush=True)
