import bpy,sys,math,os,time
import numpy as np
import shot
from shot import *
W,H=720,1280;what=sys.argv[1]
def enc(path,out,box=None):
    im=bpy.data.images.load(path);im.colorspace_settings.name='Non-Color' if 0 else im.colorspace_settings.name;w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);bpy.data.images.remove(im);np.save(out,a.reshape(h,w,4)[::-1].astype(np.float16))
def rend(S,out):
    S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';p=os.path.abspath('bake/tmp_%s.exr'%what);S.render.filepath=p;t=time.time();bpy.ops.render.render(write_still=True);enc(p,out);print('DONE',out,round(time.time()-t),flush=True)
BO=lambda S:[o for o in S.objects if o.name in('hull','sail') or o.parent and o.parent.name=='hull']
if what in('bg_dawn','bg_night','boat_dawn','boat_night'):
    kd,wd=what.split('_');S,O,root,sea,cam=build(W,H,150 if kd=='bg' else 90,world=wd)
    if wd=='night':S.objects['fill'].data.energy=8
    for o in S.objects:
        if o.name.startswith('F_') or o.name=='hair':o.visible_camera=False
    if kd=='bg':
        for o in BO(S):o.visible_camera=False
    else:
        S.render.film_transparent=True;sea.is_holdout=True;S.render.use_border=True;S.render.use_crop_to_border=True;S.render.border_min_x=.36;S.render.border_max_x=.86;S.render.border_min_y=1-.56;S.render.border_max_y=1-.22
    rend(S,f'bake/{what}.npy')
elif what in('dawn','night'):
    S,O,root,sea,cam=build(W,H,150,world=what)
    for o in S.objects:
        if o.name.startswith('F_') or o.name=='hair':o.visible_camera=False
    if what=='night':S.objects['fill'].data.energy=8
    rend(S,f'bake/plate_{what}.npy')
else:
    S,O,root,sea,cam=build(W,H,56);S.render.film_transparent=True;sea.is_holdout=True
    for o in S.objects:
        if o.name in('hull','sail') or o.parent and o.parent.name=='hull':o.visible_camera=False
    L=np.load('loop.npz');x0,x1,y0,y1=.03,.60,.20,.86;S.render.use_border=True;S.render.use_crop_to_border=True;S.render.border_min_x=x0;S.render.border_max_x=x1;S.render.border_min_y=1-y1;S.render.border_max_y=1-y0
    bg=S.world.node_tree.nodes['Background'];ks=[int(k) for k in sys.argv[2:]]
    for k in ks:
        for n in('robe','mantle'):O[n].data.vertices.foreach_set('co',L[n][k*2]);O[n].data.update()
        h=S.objects.get('hair')
        if h:bpy.data.objects.remove(h,do_unlink=True)
        a=k/24*2*math.pi;hair(S,O['collider'],root,GU=1+.35*math.sin(a)+.18*math.sin(2*a+1))
        for p in('sun','env'):
            S.objects['sun'].hide_render=p!='sun';S.objects['fill'].hide_render=p=='sun';bg.inputs[1].default_value=0. if p=='sun' else 1.;S.cycles.samples=24 if p=='sun' else 56
            rend(S,f'bake/fig_{p}_{k:02d}.npy')
