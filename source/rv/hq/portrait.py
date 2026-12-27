import sys;sys.argv=sys.argv[:1]+sys.argv[1:]
from auto import *
import act3,face3,time
which=sys.argv[1];out=sys.argv[2];new='-n' in sys.argv
s=act3.reset();fn={'joseph':lambda:New('man',{'E:scale-incr':.4,'head/head-oval':.6},(.085,9500,.7,(.03,.016,.008)),None,cols={'robe':'white'},sc=.95,seed=7),'isaiah':lambda:New('man',{'head/head-oval':.6,'nose/nose-hump-incr':.3},(.17,13000,.5,(.03,.016,.008)),(.09,1.2,(.03,.016,.008),.6),brow=(.03,.018,.01),cols={'robe':'white'},skin='olive',age=.35,seed=202),'moses':lambda:New('man',{'nose/nose-hump-incr':.5,'C:inner-decr':.4,'head/head-age-incr':.4},(.20,13000,.6,(.55,.53,.50)),(.20,1.4,(.55,.53,.50),.7),brow=(.3,.29,.27),cols={'robe':'linen'},skin='tan',age=.75,seed=201),'mary':lambda:New('lady',{},(.2,9000,.5,(.03,.016,.008)),None,cols={'robe':'blue','veil':'cream'},skin='olive',seed=30),'dark':lambda:New('man',{'nose/nose-hump-incr':.2},(.06,11000,.9,(.012,.008,.006)),(.05,1.2,(.012,.008,.006),.9),cols={'robe':'ochre'},skin='dark',age=.2,seed=204)}[which]
a=fn();st(a,0,0,18);look(a,-2,-6);say(a,1,{'awe':.3},.5);bpy.context.view_layer.update()
H=a.r.matrix_world@a.r.pose.bones['head'].tail;E_=(a.r.matrix_world@a.r.pose.bones['eye.L'].head+a.r.matrix_world@a.r.pose.bones['eye.R'].head)/2
for o in bpy.data.objects:
    if o.type=='LIGHT':o.hide_render=True
cd=bpy.data.cameras.new('p');c=bpy.data.objects.new('p',cd);bpy.context.scene.collection.objects.link(c);cd.lens=85;c.location=(E_.x,E_.y-1.15,E_.z-.02);c.rotation_euler=(math.radians(90),0,0);s.camera=c
w=bpy.data.worlds.new('W');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.19,.25,1)
def ar(p,e,sz,col):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=sz;l.color=col;o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=E_+Vector(p);o.rotation_euler=(E_-o.location).to_track_quat('-Z','Y').to_euler()
ar((-1.,-1.0,.7),16,.6,(1,.86,.7));ar((1.0,.9,.5),20,.5,(.8,.88,1));ar((1.2,-1.2,0),2.5,1.2,(.8,.88,1))
R_=s.render;R_.engine='CYCLES';R_.resolution_x,R_.resolution_y=560,640;R_.film_transparent=False;C=s.cycles;C.samples=48;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=5;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.6;R_.image_settings.file_format='PNG';R_.filepath=out;t=time.time();bpy.ops.render.render(write_still=True);print('PORT',which,round(time.time()-t))
