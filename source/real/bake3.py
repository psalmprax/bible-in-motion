import sys,time,json,traceback
from sets2 import *
import lib,OpenEXR
W,H=720,1280;SM='test' in sys.argv
def shoot(path,sx,sy,spp,passes=False):
    S=bpy.context.scene;S.render.resolution_x=sx;S.render.resolution_y=sy;S.cycles.samples=spp;I=S.render.image_settings
    if passes:I.media_type='MULTI_LAYER_IMAGE';I.file_format='OPEN_EXR_MULTILAYER'
    else:I.media_type='IMAGE';I.file_format='OPEN_EXR'
    I.color_depth='32' if passes else '16';p=os.path.abspath(path);S.render.filepath=p;t=time.time();bpy.ops.render.render(write_still=True);return time.time()-t
def rd(p):return {k:v.pixels for q in OpenEXR.File(p).parts for k,v in q.channels.items() if 'Noisy' not in k}
def frame(i):
    for f,_ in lib.ANIM:f(i)
    bpy.context.view_layer.update()
def movers():
    o=set()
    for _,b in lib.ANIM:
        for x in b:
            if isinstance(x,dict):o|=set(allp(x))
            else:o.add(x)
    return o
for k in sys.argv[1:]:
    if k=='test' or os.path.exists(f'out3/{k}/meta.json'):continue
    try:
        d=f'out3/{k}/';os.makedirs(d,exist_ok=True);t0=time.time();S=start();r=SETS[k]()
        if S.world is None:dark()
        S.render.resolution_x=W;S.render.resolution_y=H;vl=S.view_layers[0];vl.use_pass_z=vl.use_pass_object_index=True;G=[o for o in S.objects if o.name.startswith('glow')];M=dict(fx=r.get('fx',[]),flick=r.get('flick',0) if G else 0,fire=[],sea=r.get('sea',0))
        for x,y,z,h in r.get('fire',[]):a=proj((x,y,z));b=proj((x,y,z+h));M['fire'].append([a[0],a[1],round(a[1]-b[1],4),a[2]])
        if 'shaft' in r:M['shaft']=[proj(q)[:2] for q in r['shaft']]
        if 'dust' in r:M['dust']=proj(r['dust'])
        if 'fog' in r:M['fog']=r['fog']
        c=S.camera;v=(c.matrix_world.to_3x3()@Vector((0,0,-1)));M['hy']=proj(c.matrix_world.translation+Vector((v.x,v.y,0)).normalized()*4000)[1]
        if 'hand' in r:P=r['hand'];M['hand']=[proj(P['root'].matrix_world@Vector(q))[:2] for q in P['loop']['handR']]
        frame(0);mv=movers()
        if SM:
            for i in(0,8,16):
                frame(i);S.render.image_settings.file_format='PNG' if 0 else 'PNG';S.cycles.samples=12;S.render.resolution_x=270;S.render.resolution_y=480;S.render.filepath=os.path.abspath(f'q_{k}_{i}.png');vl.use_pass_z=False;bpy.ops.render.render(write_still=True)
            print('TEST',k,round(time.time()-t0),flush=True);continue
        CT=k=='redsea' or M['sea']
        for o in mv:
            if CT or o.name.startswith('flying'):o.hide_render=True
            else:o.visible_camera=False
        if not os.path.exists(d+'bg.exr'):
            for g in G:g.hide_render=M['flick']==1
            print('BG',k,round(shoot(d+'bg.exr',W,H,90,True)),flush=True)
            if M['flick']:
                w=S.world.node_tree.nodes['Background'];st=w.inputs[1].default_value;w.inputs[1].default_value=0;L=[o for o in S.objects if o.type=='LIGHT' and not o.name.startswith('glow')]
                for o in L:o.hide_render=True
                for g in G:g.hide_render=False
                vl.use_pass_z=vl.use_pass_object_index=False;print('GLOW',k,round(shoot(d+'glow.exr',W,H,80)),flush=True);w.inputs[1].default_value=st
                for o in L:o.hide_render=False
        for g in G:g.hide_render=False
        S.render.film_transparent=True;vl.use_pass_object_index=False;vl.use_pass_z=True
        for o in S.objects:
            if o in mv:o.hide_render=False;o.visible_camera=True
            elif o.type in('MESH','CURVES'):
                if CT and o.name.startswith(('terrain','rockwall')):o.is_shadow_catcher=True
                else:o.is_holdout=True
        # the union of everything that moves, found at small size
        if M['sea']:sx,sy=432,768;b=[0,1,0,1]
        else:
            sx,sy=540,960;u=None;S.cycles.use_denoising=False
            for i in(0,4,8,12,16,20):frame(i);shoot(d+'tmp.exr',135,240,2,True);a=next(v for q,v in rd(d+'tmp.exr').items() if 'Combined' in q)[...,3]>.12;u=a if u is None else u|a
            S.cycles.use_denoising=True;ys,xs=np.where(u);b=[max(0,xs.min()/135-.02),min(1,(xs.max()+1)/135+.02),max(0,ys.min()/240-.012),min(1,(ys.max()+1)/240+.012)]
        M['box']=[round(float(v),4) for v in b];S.render.use_border=S.render.use_crop_to_border=True;S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=b[0],b[1],1-b[3],1-b[2];t=time.time();n=NS+6 if M['sea'] else NS
        for i in range(n):
            if os.path.exists(d+f'f{i:02d}.exr'):continue
            frame(i);shoot(d+'part.exr',sx,sy,20 if M['sea'] else 14 if k=='den' else 22,True);os.rename(d+'part.exr',d+f'f{i:02d}.exr')
            if i in(0,1):print('STATE',k,i,round(time.time()-t),M['box'],flush=True)
        json.dump(M,open(d+'meta.json','w'));print('SET',k,'all',round(time.time()-t0),flush=True)
    except Exception:print('FAIL',k,traceback.format_exc()[-900:],flush=True)
