"""Use the project's original reconstructed dressed rig and facial pipeline."""
import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import bpy,math,json,numpy as np
from mathutils import Vector
import actor,face3
actor.HS=(1.03,1.02,1.02);actor.NW=(1.,1.)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
a=actor.Actor('man',{'head/head-oval':.50,'nose/nose-hump-incr':.33,'C:inner-decr':.17,'E:height2-incr':0.},hair=(.14,24000,.6,(.023,.014,.008)),beard=(.025,1.,(.024,.012,.007)),brow=(.023,.014,.008),skin='olive',cols={'robe':'linen'},age=.30,seed=17)
face3.photo(a,actor.SKIN['olive'],'olive',.30,False);face3.eyes(a)
bpy.context.view_layer.update()
# Actual skeleton pose, not a rescaled flat cutout.
for name,axis,deg in [('head','Z',4),('neck01','Y',3)]:
 if name in a.r.pose.bones:a.R(name,axis,deg)
bpy.context.view_layer.update()
E_=(a.r.matrix_world@a.r.pose.bones['eye.L'].head+a.r.matrix_world@a.r.pose.bones['eye.R'].head)/2
cam=bpy.data.cameras.new('Portrait');o=bpy.data.objects.new('Portrait',cam);s.collection.objects.link(o);s.camera=o;cam.lens=83;cam.sensor_fit='HORIZONTAL';o.location=E_+Vector((.14,-1.03,.005));o.rotation_euler=(E_+Vector((0,0,-.078))-o.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(E_-o.location).length;cam.dof.aperture_fstop=4.5
w=bpy.data.worlds.new('W');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.13,.17,.22,1);w.node_tree.nodes['Background'].inputs[1].default_value=.4
def ar(p,e,sz,col):
 l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=sz;l.color=col;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=E_+Vector(p);o.rotation_euler=(E_-o.location).to_track_quat('-Z','Y').to_euler()
ar((-1.,-1.,.55),32,.6,(1,.82,.62));ar((.6,.8,.5),23,.55,(.8,.89,1));ar((.8,-1.,.09),9,.9,(.70,.81,1))
s.render.engine='CYCLES';s.render.resolution_x=540;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.film_transparent=False;s.cycles.samples=88;s.cycles.use_denoising=False;s.cycles.max_bounces=5;s.render.threads_mode='FIXED';s.render.threads=8;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.15
s.render.image_settings.file_format='PNG';s.render.filepath=sys.argv[sys.argv.index('--')+1];bpy.ops.render.render(write_still=True)
print('SOURCE RIG PORTRAIT RENDERED',flush=True)
