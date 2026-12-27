import sys,os,time;sys.path[:0]=['/home/claude/rv','/home/claude/rv/hq']
from act3 import *
import act3,hum
def shot(path,cx,cz,size,W,H,sam=24,sun=3.2,rough=False):
    s=bpy.context.scene;camera(cx,cz,size,64);R=s.render;R.resolution_x,R.resolution_y=W,H;light(.55,.25)
    for m in bpy.data.materials:
        if m.users and m.name!='LM':real(m,2.,True)
    l=bpy.data.lights.new('k','SUN');l.energy=sun;l.color=(1,.90,.76);l.angle=.12;o=bpy.data.objects.new('k',l);s.collection.objects.link(o);o.rotation_euler=Vector((-.75,-.75,.75)).to_track_quat('Z','Y').to_euler()
    l=bpy.data.lights.new('r','SUN');l.energy=1.6;l.color=(.7,.82,1);o=bpy.data.objects.new('r',l);s.collection.objects.link(o);o.rotation_euler=Vector((.8,.9,.5)).to_track_quat('Z','Y').to_euler()
    C=s.cycles;C.samples=sam;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=4;C.transparent_max_bounces=6;R.hair_type='STRIP' if hasattr(R,'hair_type') else 0;R.filepath=path;s.view_settings.view_transform='AgX';R.threads_mode='AUTO'
    t=time.time();bpy.ops.render.render(write_still=True);print('shot',path,round(time.time()-t,1),flush=True)
