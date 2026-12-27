"""heads.py names...: films again only the heads that wear a scarf, and lays them into the finished pictures; new clothing masks too
 for every filmed picture: closed mouth, open mouth (only the lower face), and which pixels are clothing"""
import sys,time
NM=sys.argv[1:];sys.argv=sys.argv[:1]
from auto import *
import act3,scenes3 as S3,json
from bpy_extras.object_utils import world_to_camera_view as wcv
MOUTH=[None];O='/home/claude/rv/fr7/'
def say2(a,i,f='talk',k=.62,**m):
    a.spk=1;a.face(f,(act3.MO[i%12] if MOUTH[0] is None else MOUTH[0])*k,1. if i==4 else 0,m or {})
S3.say=say2;act3.say=say2
def go(nm):
    n,way,fps,close,(cx,cz,w,h),fn=S3.Z[nm];n,way,fps,close,box,b=wrap(nm,n,way,fps,close,(cx,cz,w,h),fn);todo=[i for i in range(n)] if not os.path.exists(f'/home/claude/rv/fr9/{nm}.done') else []
    if not todo:return
    lk=f'{O}{nm}.lock'
    try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
    except FileExistsError:return
    t0=time.time();s=act3.reset();s.render.threads_mode='FIXED';s.render.threads=1;act3.MM.clear()
    if nm=='abelgift':
        import sheep;s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1
    if hasattr(hum,'_ST'):hum._ST.clear()
    random.seed(5);k=math.sqrt((820e3 if close else 640e3)/(w*h));W=int(w*k/8+.5)*8;H=int(h*k/8+.5)*8
    pose=b();size=max(w,h);act3.camera(cx,cz,size,64);R_=s.render;R_.resolution_x,R_.resolution_y=W,H;act3.light();s['rvres']=1
    for m in bpy.data.materials:
        if m.users and m.name!='LM':act3.real(m,2.,True)
    hum.stage(2.,0,0);C=s.cycles;C.use_adaptive_sampling=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_quality='BALANCED';C.denoising_prefilter='FAST';C.glossy_bounces=2;C.transparent_max_bounces=6;R_.use_persistent_data=True
    if hasattr(R_,'hair_type'):R_.hair_type='STRIP'
    I=R_.image_settings;I.file_format='PNG';I.color_mode='RGBA';I.color_depth='8';I.compression=10;bg=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND')
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':o.hide_render=True
    def sun(d,e,ang,col):
        l=bpy.data.lights.new('B','SUN');l.energy=e;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new('B',l);s.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
    sun((-.72,-1.1,.72),2.35,16,(1,.94,.86));sun((.9,-1.1,.25),.50,40,(.96,.97,1));sun((.95,1.0,.75),3.4,5,(.93,.97,1));sun((-.55,1.0,.9),1.5,5,(1,.97,.93))
    for q in(0,1):
        for l in list(bg.inputs[q].links):s.world.node_tree.links.remove(l)
    bg.inputs[0].default_value=(.80,.88,1.,1);bg.inputs[1].default_value=.24;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.62;C.max_bounces=5;C.diffuse_bounces=2;C.transmission_bounces=3;C.adaptive_threshold=.08
    A=[a for a in MADE if a.base=='head'];R_.use_border=True;R_.use_crop_to_border=False;import cv2
    for i in range(n):
        dst=f'/home/claude/rv/fr6/{nm}_{i:02d}_n.png';ok=f'/home/claude/rv/fr9/{nm}_{i:02d}.ok'
        if os.path.exists(ok):continue
        t1=time.time();pose(i/n if way=='L' else i/(n-1),i);bpy.context.view_layer.update()
        for a in A:
            e_=(a.r.matrix_world@a.r.pose.bones['eye.L'].head+a.r.matrix_world@a.r.pose.bones['eye.R'].head)/2;hd=a.r.matrix_world@a.r.pose.bones['head'].head;up=(e_-hd).normalized();q0=e_+up*.05*a.sc;c=wcv(s,s.camera,q0);px=.150*a.sc/size*max(W,H)
            bx=(max(0,c.x-px/W),min(1,c.x+px/W),max(0,c.y-px*.80/H),min(1,c.y+px*.95/H));R_.border_min_x,R_.border_max_x,R_.border_min_y,R_.border_max_y=bx;C.use_denoising=True;C.samples=13;R_.resolution_percentage=100;tmp=f'/tmp/hd_{nm}.png';R_.filepath=tmp;bpy.ops.render.render(write_still=True)
            old=cv2.imread(dst,-1).astype(np.float32);new=cv2.imread(tmp,-1).astype(np.float32);x0,x1=int(bx[0]*W)+2,int(bx[1]*W)-2;y0,y1=int((1-bx[3])*H)+2,int((1-bx[2])*H)-2
            if y1-y0<30 or x1-x0<30:continue
            m=np.zeros((H,W),np.float32);yy,xx=np.mgrid[y0:y1,x0:x1];m[y0:y1,x0:x1]=np.clip(np.minimum.reduce([xx-x0 if x0>4 else xx*0+99,x1-xx if x1<W-4 else xx*0+99,yy-y0 if y0>4 else yy*0+99,y1-yy if y1<H-4 else yy*0+99])/10.,0,1);m=m[...,None]
            pa=lambda q:np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]);z=pa(old)*(1-m)+pa(new)*m;al=z[...,3:];cv2.imwrite(dst,np.dstack([np.clip(z[...,:3]/np.maximum(al,1)*255,0,255),al[...,0]]).round().astype(np.uint8))
        open(ok,'w').close();print('H',nm,i,round(time.time()-t1,1),flush=True)
    R_.use_border=False;M=json.load(open(O+nm+'.json'))
    # clothing: every material becomes a flat light of its own
    def flat(m,c):
        t=m.node_tree
        out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL' and x.is_active_output);e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1)
        for l in list(out.inputs[0].links):t.links.remove(l)
        t.links.new(e.outputs[0],out.inputs[0])
        for l in list(out.inputs['Displacement'].links):t.links.remove(l)
    tun=[]
    for m in bpy.data.materials:
        if not m.use_nodes or not m.users or not any(x.type=='OUTPUT_MATERIAL' and x.is_active_output for x in m.node_tree.nodes):continue
        b_=m.name.split('.')[0]
        if b_=='tunic':tun.append(m)
    tun.sort(key=lambda m:m.name)
    for m in bpy.data.materials:
        if not m.use_nodes or not m.users or not any(x.type=='OUTPUT_MATERIAL' and x.is_active_output for x in m.node_tree.nodes):continue
        b_=m.name.split('.')[0];flat(m,(((1,0,0),(0,1,0))[tun.index(m)%2] if m in tun else (0,0,1) if b_ in('scarf','mantle') else (0,0,0)))
    M['tun']=len(tun);M['mats']=sorted({m.name for m in bpy.data.materials if m.users})
    s.view_settings.view_transform='Raw';s.view_settings.look='None';s.view_settings.exposure=0;C.use_denoising=False;C.use_adaptive_sampling=False;C.samples=4;C.max_bounces=1;R_.resolution_percentage=50
    for i in todo:
        t1=time.time();pose(i/n if way=='L' else i/(n-1),i);bpy.context.view_layer.update();t2=time.time();R_.filepath=f'{O}{nm}_{i:02d}_m.png';bpy.ops.render.render(write_still=True);print('C',nm,i,round(t2-t1,1),round(time.time()-t2,1),flush=True)
    json.dump(M,open(O+nm+'.json','w'));os.remove(lk);open(f'/home/claude/rv/fr9/{nm}.done','w').close();print('DONE',nm,round(time.time()-t0),flush=True)
for nm in NM:
    try:go(nm)
    except Exception:
        import traceback;print('FAILED',nm,traceback.format_exc()[-900:],flush=True)
        if os.path.exists(f'{O}{nm}.lock'):os.remove(f'{O}{nm}.lock')
