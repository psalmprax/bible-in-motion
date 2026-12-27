import sys,os,math
os.chdir('/home/claude/real');sys.path[:0]=['/home/claude/real']
from lib import *
import lib,inspect,OpenEXR,cv2
src=inspect.getsource(lib.sky)
def mk(off):ns=dict(lib.__dict__);exec(src.replace("(3.1,1.7,0)","(%f,%f,0)"%off).replace("3.1-.3*sun.x,1.7-.3*sun.y","%f-.3*sun.x,%f-.3*sun.y"%off),ns);return ns['sky']
SK=dict(
 dawn=dict(stops=[(0,(.95,.52,.27)),(.06,(.72,.43,.30)),(.18,(.34,.33,.42)),(.45,(.13,.19,.34)),(1,(.05,.09,.21))],sun=(.10,.075),lit=(1.5,.72,.42),dk=(.21,.17,.23),cov=(.45,.68),halo=((1,.52,.24),16,.55)),
 day=dict(stops=[(0,(.52,.66,.80)),(.08,(.36,.52,.74)),(.25,(.17,.33,.62)),(1,(.045,.13,.38))],sun=(.13,.27),lit=(1.25,1.22,1.16),dk=(.36,.41,.50),cov=(.47,.66),halo=((1,.94,.82),18,.35),off=(7.3,2.9)),
 day2=dict(stops=[(0,(.62,.72,.80)),(.10,(.42,.57,.74)),(.3,(.20,.36,.62)),(1,(.06,.15,.38))],sun=(.13,.27),lit=(1.2,1.18,1.12),dk=(.40,.44,.51),cov=(.40,.62),halo=((1,.94,.82),14,.4),off=(1.2,8.4),cs=.48),
 clear=dict(stops=[(0,(.78,.72,.62)),(.07,(.55,.60,.64)),(.25,(.22,.38,.60)),(1,(.05,.14,.38))],sun=(.13,.27),lit=(1.1,1.05,.98),dk=(.5,.5,.52),cov=(.56,.80),halo=((1,.92,.78),16,.45),off=(4.4,5.1),cs=.4),
 evening=dict(stops=[(0,(1.15,.46,.16)),(.05,(.85,.34,.17)),(.16,(.40,.22,.25)),(.42,(.13,.12,.25)),(1,(.03,.045,.14))],sun=(-.09,.045),lit=(1.9,.62,.24),dk=(.15,.10,.15),cov=(.43,.64),halo=((1,.45,.16),14,.75),off=(9.7,3.3)),
 evening2=dict(stops=[(0,(1.0,.50,.24)),(.06,(.74,.36,.27)),(.2,(.34,.23,.33)),(.45,(.12,.13,.28)),(1,(.03,.05,.15))],sun=(-.09,.045),lit=(1.6,.55,.34),dk=(.17,.12,.18),cov=(.38,.62),halo=((1,.5,.25),12,.6),off=(2.2,12.6),cs=.5),
 night=dict(stops=[(0,(.055,.085,.16)),(.10,(.030,.050,.115)),(.35,(.011,.021,.060)),(1,(.004,.008,.028))],sun=(-.13,.36),lit=(.14,.18,.28),dk=(.016,.022,.045),cov=(.47,.70),halo=((.5,.65,1),40,.10),off=(5.5,9.2)),
 storm=dict(stops=[(0,(.17,.20,.21)),(.12,(.10,.12,.135)),(.4,(.05,.06,.072)),(1,(.02,.026,.034))],sun=(.12,.13),lit=(.34,.37,.40),dk=(.022,.027,.034),cov=(.28,.62),halo=((.6,.72,.8),7,.12),off=(6.1,1.4),cs=.75),
 heaven=dict(stops=[(0,(1.5,1.05,.55)),(.10,(1.05,.78,.55)),(.3,(.48,.46,.58)),(1,(.16,.21,.42))],sun=(0,.10),lit=(1.9,1.35,.85),dk=(.55,.42,.42),cov=(.38,.62),halo=((1,.80,.45),9,1.1),off=(11.,6.),cs=.55))
for k,v in SK.items():
    if sys.argv[1:] and k not in sys.argv[1:]:continue
    S=start();u,w=v.pop('sun');off=v.pop('off',(3.1,1.7));mk(off)(v.pop('stops'),(-u,-1.3,w),se=0,disc=((0,0,0),200,0.),**v)
    cd=bpy.data.cameras.new('c');cam=link(bpy.data.objects.new('c',cd));S.camera=cam;cam.rotation_euler=(math.pi/2,0,math.pi);cd.sensor_width=36;cd.sensor_fit='HORIZONTAL';cd.lens=1.3/1.8*36;cd.shift_y=(-.02+.70)/2/1.8
    S.render.resolution_x,S.render.resolution_y=1800,720;S.cycles.samples=6;S.cycles.use_denoising=False;S.render.threads_mode='FIXED';S.render.threads=2;I=S.render.image_settings;I.file_format='OPEN_EXR';I.color_depth='16';S.render.filepath=f'/home/claude/rv/pl/sky_{k}.exr';bpy.ops.render.render(write_still=True)
    q=OpenEXR.File(S.render.filepath).parts[0].channels;a=next(iter(q.values())).pixels[...,:3].astype(np.float32);cv2.imwrite(f'/home/claude/rv/pl/sky_{k}.png',cv2.cvtColor((np.clip(a/4,0,1)**.5*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR));print('SKY',k,flush=True)
