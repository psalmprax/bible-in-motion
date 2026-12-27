import sys,time,json,traceback
from sets import *
import OpenEXR
W,H=720,1280
def shoot(path,sx,sy,spp,passes=False):
    S=bpy.context.scene;S.render.resolution_x=sx;S.render.resolution_y=sy;S.cycles.samples=spp;I=S.render.image_settings
    if passes:I.media_type='MULTI_LAYER_IMAGE';I.file_format='OPEN_EXR_MULTILAYER'
    else:I.media_type='IMAGE';I.file_format='OPEN_EXR'
    I.color_depth='32' if passes else '16';p=os.path.abspath(path);S.render.filepath=p;t=time.time();bpy.ops.render.render(write_still=True);return time.time()-t
def rd(path):
    c=OpenEXR.File(os.path.abspath(path)).channels();o={}
    for k,v in c.items():o[k]=v.pixels
    return o
for k in sys.argv[1:]:
    if os.path.exists(f'out/{k}/meta.json'):continue
    try:
        os.makedirs(f'out/{k}',exist_ok=True);t0=time.time();S=start();r=SETS[k]();
        if S.world is None:dark()
        vl=S.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;P=r.pop('strip',None);G=[o for o in S.objects if o.name.startswith('glow')];M=dict(fx=r.get('fx',[]),amp=r.get('amp',1),flick=r.get('flick',0) if G else 0)
        S.render.resolution_x=W;S.render.resolution_y=H;M['px']=1;M['fire']=[]
        for x,y,z,h in r.get('fire',[]):a=proj((x,y,z));b=proj((x,y,z+h));M['fire'].append([a[0],a[1],round(a[1]-b[1],4),a[2]])
        if 'shaft' in r:M['shaft']=[proj(q)[:2] for q in r['shaft']]
        if 'dust' in r:M['dust']=proj(r['dust'])
        if 'fog' in r:M['fog']=r['fog']
        c=S.camera;d=(c.matrix_world.to_3x3()@Vector((0,0,-1)));f=c.matrix_world.translation+Vector((d.x,d.y,0)).normalized()*4000;M['hy']=proj(f)[1]
        if P:
            for o in allp(P)+[P.get('staff'),P.get('x')]:
                if o:o.visible_camera=False
        if not os.path.exists(f'out/{k}/bg.exr'):
            for g in G:g.hide_render=M['flick']==1
            print('BG',k,round(shoot(f'out/{k}/bg.exr',W,H,110,True)),flush=True)
            if M['flick']:
                w=S.world.node_tree.nodes['Background'];st=w.inputs[1].default_value;w.inputs[1].default_value=0;L=[o for o in S.objects if o.type=='LIGHT' and not o.name.startswith('glow') and not o.hide_render]
                for o in L:o.hide_render=True
                for g in G:g.hide_render=False
                vl.use_pass_z=vl.use_pass_object_index=False
                # glowing materials belong to the scenery plate, not to the flicker
                print('GLOW',k,round(shoot(f'out/{k}/glow.exr',W,H,110)),flush=True);w.inputs[1].default_value=st
                for o in L:o.hide_render=False
        for g in G:g.hide_render=False
        if P:
            vl.use_pass_z=vl.use_pass_object_index=False;x=[];rt=P['root'].matrix_world;bpy.context.view_layer.update();hd=1.95
            for n in P['loop']:
                if n in('robe','mantle'):
                    a=P['loop'][n][::6].reshape(-1,3)[::41];x+=[proj(rt@Vector(q))[:2] for q in a]
            cv=P['parts']['collider'].data.vertices;x+=[proj(rt@cv[i].co)[:2] for i in range(0,len(cv),37)]
            for o in(P.get('staff'),P.get('x')):
                if o:
                    pts=[v.co for v in o.data.vertices] if o.type=='MESH' else [Vector(q.vector) for q in o.data.position_data];x+=[proj(o.matrix_world@Vector(q))[:2] for q in pts]
            x=np.array(x);b=[max(0,x[:,0].min()-.045),min(1,x[:,0].max()+.045),max(0,x[:,1].min()-.03),min(1,x[:,1].max()+.012)];M['box']=[round(float(v),4) for v in b]
            S.render.film_transparent=True;S.render.use_border=S.render.use_crop_to_border=True;S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=b[0],b[1],1-b[3],1-b[2];mine=set(allp(P)+[P.get('staff'),P.get('x')])
            for o in S.objects:
                if o in mine:o.visible_camera=True
                elif o.type in('MESH','CURVES'):o.is_holdout=True
            t=time.time()
            for i in range(16):
                if os.path.exists(f'out/{k}/f{i:02d}.exr'):continue
                pose(P,i*3);a=i/16*2*math.pi;(growhair(P,1+.35*math.sin(a)+.18*math.sin(2*a+1)),setattr(P['ho'],'visible_camera',True)) if P.get('hair') else 0;shoot(f'out/{k}/f{i:02d}.exr',540,960,40)
            print('STRIP',k,round(time.time()-t),M['box'],flush=True)
        json.dump(M,open(f'out/{k}/meta.json','w'));print('SET',k,'all',round(time.time()-t0),flush=True)
    except Exception:print('FAIL',k,traceback.format_exc()[-900:],flush=True)
