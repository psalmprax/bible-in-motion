import bpy,math,os,sys,time,random
import numpy as np
from mathutils import Vector,noise,Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
import shot
from shot import N,mat,fabric
R=math.radians;W,H=720,1280
def link(o,S=None):bpy.context.scene.collection.objects.link(o);return o
def mesh(name,V,F,m=None,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.update()
    if smooth:me.shade_smooth()
    if m:me.materials.append(m)
    return link(bpy.data.objects.new(name,me))
_P=np.random.default_rng(7).permutation(256);_P=np.concatenate([_P,_P,_P])
def vn(x,y,z=0.):
    x,y=np.asarray(x,float),np.asarray(y,float);xi,yi=np.floor(x).astype(int),np.floor(y).astype(int);xf,yf=x-xi,y-yi;u,v=xf*xf*xf*(xf*(xf*6-15)+10),yf*yf*yf*(yf*(yf*6-15)+10);zi=int(z*13)%256
    h=lambda a,b:_P[(_P[(a%256)]+b%256+zi)%256]/255.
    return(h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v
def fbm(x,y,o=6,z=0.,ridge=False,g=.5):
    a,s,t=1.,0.,0.
    for i in range(o):
        n=vn(x*2**i+i*17.3,y*2**i-i*9.1,z);n=1-abs(2*n-1) if ridge else n;s=s+a*n;t+=a;a*=g
    return s/t
def ground(c1,c2,rough=.95,bump=.5,sc=1.,wet=0.,grass=None,name='ground'):
    m,t,b=mat(name,Roughness=rough);L=t.links.new;b.inputs['Specular IOR Level'].default_value=.25+wet;tc=N(t,'ShaderNodeTexCoord')
    n=N(t,'ShaderNodeTexNoise',i={'Scale':.35*sc,'Detail':12,'Roughness':.62});n2=N(t,'ShaderNodeTexNoise',i={'Scale':9*sc,'Detail':12,'Roughness':.7});v=N(t,'ShaderNodeTexVoronoi',i={'Scale':22*sc})
    for q in(n,n2,v):L(tc.outputs['Object'],q.inputs['Vector'])
    ad=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:.5});L(n2.outputs[0],ad.inputs[0]);hf=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:.6});L(n.outputs[0],hf.inputs[0]);L(hf.outputs[0],ad.inputs[2])
    mr=N(t,'ShaderNodeMapRange',i={1:.36,2:.74});L(ad.outputs[0],mr.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);L(mr.outputs[0],mx.inputs[0]);L(mx.outputs[2],b.inputs['Base Color'])
    h=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:.35});L(v.outputs[0],h.inputs[0]);L(n2.outputs[0],h.inputs[2]);bp=N(t,'ShaderNodeBump',i={'Strength':bump,'Distance':.05/sc});L(h.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def terrain(fn,m,xr=60,y0=7,y1=-160,nx=420,ny=520,cx=0):
    u=np.linspace(-1,1,nx);x=cx+np.sinh(u*3.2)/math.sinh(3.2)*xr;v=np.linspace(0,1,ny);y=y0+(np.sinh(v*3.6)/math.sinh(3.6))*(y1-y0);X,Y=np.meshgrid(x,y);Z=fn(X,Y);V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None];F=np.stack([i,i+nx,i+nx+1,i+1],-1).reshape(-1,4)
    me=bpy.data.meshes.new('terrain');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.update(calc_edges=True);me.shade_smooth();me.materials.append(m);o=link(bpy.data.objects.new('terrain',me));o['f']=0;return o
def rocks(fn,m,n,area,smin,smax,seed=1,flat=.7):
    rg=np.random.default_rng(seed);ms=[]
    for k in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object
        cuts=[(Vector(rg.normal(0,1,3)).normalized(),rg.uniform(.50,.82)) for _ in range(13)]
        for v in o.data.vertices:
            p=v.co.copy()
            for d,h in cuts:
                e=p.dot(d)-h
                if e>0:p-=d*e*.95
            v.co=p*(1.05+.16*noise.fractal(p*1.8+Vector((k*9,0,0)),1.,2.,6)+.03*noise.noise(p*9))
        o.data.materials.append(m);o.data.shade_smooth();ms.append(o.data);bpy.data.objects.remove(o)
    for i in range(n):
        x=rg.uniform(area[0],area[1]);y=rg.uniform(area[2],area[3]);s=smin*(smax/smin)**(rg.random()**2.2);o=link(bpy.data.objects.new('rock',ms[i%5]));o.location=(x,y,float(fn(np.array([x]),np.array([y]))[0])+s*.12);o.scale=(s,s*rg.uniform(.7,1.2),s*flat);o.rotation_euler=(rg.uniform(-.3,.3),rg.uniform(-.3,.3),rg.uniform(0,6.3))
def curves(name,strands,rad,m):
    h=bpy.data.hair_curves.new(name);h.add_curves([len(s) for s in strands]);h.position_data.foreach_set('vector',np.concatenate(strands).astype(np.float32).ravel());a=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.concatenate([np.linspace(rad,rad*.3,len(s)) for s in strands]).astype(np.float32));h.materials.append(m);return link(bpy.data.objects.new(name,h))
def grass(fn,n,area,hh,c1,c2,seed=2,wind=(.25,.1),dens=None):
    rg=np.random.default_rng(seed);x=rg.uniform(area[0],area[1],n);y=area[2]+(area[3]-area[2])*rg.random(n)**1.7
    k=fbm(x*.6,y*.6,3)>.44;x,y=x[k],y[k];z=fn(x,y);S=[]
    for a,b,c in zip(x,y,z):
        l=hh*rg.uniform(.5,1.3);d=np.array([wind[0]+rg.normal(0,.28),wind[1]+rg.normal(0,.28)]);t=np.linspace(0,1,5)[:,None];S.append(np.concatenate([np.array([[a,b]])+d*l*t**2,c+l*t*(1-.25*t)],1))
    m,t,bs=mat('grass',Roughness=.7);hi=N(t,'ShaderNodeHairInfo');mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*c1,1);mx.inputs[7].default_value=(*c2,1);t.links.new(hi.outputs['Random'],mx.inputs[0]);t.links.new(mx.outputs[2],bs.inputs['Base Color']);g=curves('grass',S,.0028*(hh/.25)**.5,m);g.pass_index=2;return g
_FC={}
def fab(c,sc=900):
    k=(tuple(c),sc)
    if k not in _FC:_FC[k]=fabric('cloth',c,tuple(min(1,x*1.35+.01) for x in c),sc,.94,.13)
    return _FC[k]
_SK=[None]
def skinm():
    if _SK[0]:return _SK[0]
    skin,t,bs=mat('skin',Roughness=.46);bs.inputs['Subsurface Weight'].default_value=.2;bs.inputs['Subsurface Radius'].default_value=(.012,.004,.0022);bs.inputs['Subsurface Scale'].default_value=1;tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',i={'Scale':22,'Detail':9});t.links.new(tc.outputs['Object'],n.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.24,.12,.065,1);mx.inputs[7].default_value=(.36,.195,.115,1);t.links.new(n.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],bs.inputs['Base Color']);_SK[0]=skin;return skin
_LB={}
ANIM=[];NS=24
def anim(fn,*obs):ANIM.append((fn,[o for o in obs if o]))
_MS={}
def person(c,loc,rz=0,robe=(.55,.48,.36),man=(.25,.05,.035),hair=None,sc=1.,hi=True,frame=None,nomantle=False,tilt=(0,0)):
    z=dict(np.load(f'cast2/{c}.npz'));path=f'cast2/{c}.blend';fc=z['face'][0];fl=float(z['floor']);ph=0 if hair is not None and hi and frame is None else int(abs(loc[0]*7.3+loc[1]*3.1)*5)%NS
    fresh=c not in _LB or hi
    if fresh:
        with bpy.data.libraries.load(os.path.abspath(path)) as (a,b):b.objects=a.objects
        D={o.name[2:].split('.')[0]:o for o in b.objects}
        if not hi:_LB[c]={k:o.data for k,o in D.items()}
        for o in D.values():o.data.shade_smooth()
    else:D={k:bpy.data.objects.new('F_'+k,m) for k,m in _LB[c].items()}
    if fl is None:fl=min(v.co.z for v in D['collider'].data.vertices)
    root=link(bpy.data.objects.new('person',None));root.location=(loc[0],loc[1],loc[2]-fl*sc);root.rotation_euler=(R(tilt[0]),R(tilt[1]),R(rz));root.scale=(sc,)*3;out={}
    for k,o in D.items():
        if k=='mantle' and nomantle:continue
        link(o);o.parent=root;out[k]=o;m=skinm() if k=='collider' else fab(robe) if k=='robe' else fab(man,700)
        if len(o.material_slots)==0:o.data.materials.append(None)
        o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
        if hi:
            if k!='collider':q=o.modifiers.new('t','SOLIDIFY');q.thickness=.004 if k=='robe' else .007
            q=o.modifiers.new('s','SUBSURF');q.render_levels=2 if k!='collider' else 1;q.levels=0
    P=dict(root=root,parts=out,loop=z,hair=hair,face=fc,c=c,ph=ph,hi=hi,cache={});pose(P,0)
    if hair is not None:growhair(P)
    bpy.context.view_layer.update()
    def step(i,P=P):
        pose(P,i)
        if P['hair'] is not None:a=P['i']/NS*2*math.pi;growhair(P,1+.35*math.sin(2*a)+.18*math.sin(5*a+1))
    ANIM.append((step,[P]));return P
def pose(P,i):
    i=(int(i)+P['ph'])%NS;P['i']=i
    for n,o in P['parts'].items():
        if n not in P['loop']:continue
        if P['hi']:o.data.vertices.foreach_set('co',P['loop'][n][i].ravel());o.data.update()
        else:
            k=(P['c'],n,i)
            if k not in _MS:me=_LB[P['c']][n].copy();me.vertices.foreach_set('co',P['loop'][n][i].ravel());me.update();_MS[k]=me
            m=o.material_slots[0].material;o.data=_MS[k]
            if len(o.material_slots)==0:o.data.materials.append(None)
            o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    P['face']=P['loop']['face'][i]
def growhair(P,GU=1.):
    if P.get('ho'):bpy.data.objects.remove(P['ho'],do_unlink=True)
    h=P['hair'];S=bpy.context.scene;P['ho']=shot.hair(S,P['parts']['collider'],P['root'],n=h.get('n',14000),GU=GU,f=P['face'],L0=h.get('L',.34),W0=h.get('w',(.2,.1,-.02)),mel=h.get('mel',(.86,.6)),man=P['parts'].get('mantle'),rr=h.get('rr',1.),cache=P['cache']);P['ho'].visible_camera=P['parts']['robe'].visible_camera
def allp(P):return[P['root']]+list(P['parts'].values())+([P['ho']] if P.get('ho') else [])
def rod(p,q,r,m,r2=None,parent=None,n=16):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=(q-p).length,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();o.data.materials.append(m);o.data.shade_smooth()
    if parent:o.parent=parent
    return o
def wood(c1=(.03,.014,.006),c2=(.20,.11,.055),sc=(5,5,.6),bs_=.5):
    wd,t,bs=mat('wood',Roughness=.68);tc=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping',i={'Scale':sc});t.links.new(tc.outputs['Object'],mp.inputs[0]);n=N(t,'ShaderNodeTexNoise',i={'Scale':2.2,'Detail':10,'Roughness':.65});t.links.new(mp.outputs[0],n.inputs[0]);cr=N(t,'ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*c1,1);cr.color_ramp.elements[1].color=(*c2,1);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;t.links.new(n.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],bs.inputs['Base Color']);bp=N(t,'ShaderNodeBump',i={'Strength':bs_,'Distance':.02});t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],bs.inputs['Normal']);return wd
def follow(o,P,what,k=1.,plant=False):
    # keeps a prop with a hand or head as the body moves; a planted staff only tilts about its foot
    T=P['loop'][what];b=o.location.copy();e=o.rotation_euler.copy();h0=Vector(T[P['ph']%NS]);inp=o.parent is P['root'];sc=P['root'].scale[0];M=P['root'].matrix_world.to_3x3()
    def f(i):
        d=Vector(T[(int(i)+P['ph'])%NS])-h0;d=d if inp else M@d
        if plant:o.location=b+Vector((d.x*.5,d.y*.5,0));o.rotation_euler=(e.x-d.y*.6,e.y+d.x*.6,e.z)
        else:o.location=b+d*k
    anim(f,o);return o
def staff(P,hand='R',L=1.75,m=None,plant=False):
    h=Vector(P['loop']['hand'+hand][P['ph']%NS]);m=m or wood();return follow(rod((h.x,h.y-.02,h.z-L*.62),(h.x+.03,h.y-.05,h.z+L*.38),.016,m,.012,P['root']),P,'hand'+hand,1.,plant)
def emis(c,e):
    m=bpy.data.materials.new('em');m.use_nodes=True;t=m.node_tree;t.nodes.clear();q=N(t,'ShaderNodeEmission',i={'Color':(*c,1),'Strength':e});o=N(t,'ShaderNodeOutputMaterial');t.links.new(q.outputs[0],o.inputs[0]);return m
def glow(loc,e,c=(1,.42,.12),r=.12):
    l=bpy.data.lights.new('glow','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=link(bpy.data.objects.new('glow',l));o.location=loc;o.visible_camera=False;return o
def area(loc,to,e,size,c=(1,1,1),name='fill'):
    l=bpy.data.lights.new(name,'AREA');l.energy=e;l.size=size;l.color=c;o=link(bpy.data.objects.new(name,l));o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=False;o.visible_camera=False;return o
def water_mat(base=(.004,.022,.028),bump=.22,sc=2.4,foam=True,rough=.035):
    m,t,b=mat('water',Roughness=rough,IOR=1.333);b.inputs['Specular IOR Level'].default_value=.6;tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',i={'Scale':sc,'Detail':10,'Roughness':.62});t.links.new(tc.outputs['Object'],n.inputs[0]);bp=N(t,'ShaderNodeBump',i={'Strength':bump,'Distance':.05});t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Base Color'].default_value=(*base,1)
    if foam:
        at=N(t,'ShaderNodeAttribute',attribute_name='foam');n2=N(t,'ShaderNodeTexNoise',i={'Scale':14,'Detail':10,'Roughness':.7});t.links.new(tc.outputs['Object'],n2.inputs[0]);mu=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(at.outputs['Fac'],mu.inputs[0]);t.links.new(n2.outputs[0],mu.inputs[1]);rp=N(t,'ShaderNodeMapRange',i={1:.16,2:.5});t.links.new(mu.outputs[0],rp.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*base,1);mx.inputs[7].default_value=(.7,.75,.76,1);t.links.new(rp.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],b.inputs['Base Color']);mr=N(t,'ShaderNodeMapRange',i={3:rough,4:.6});t.links.new(rp.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Roughness'])
    return m
def sea(ws=.5,wind=7.5,size=38,t=1.,seed=4,base=(.004,.022,.028),cov=.06,chop=1.15,rep=9,res=18):
    me=bpy.data.meshes.new('sea');o=link(bpy.data.objects.new('sea',me));q=o.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.resolution=q.viewport_resolution=res;q.spatial_size=size;q.size=1;q.repeat_x=q.repeat_y=rep;q.wave_scale=ws;q.choppiness=chop;q.wind_velocity=wind;q.wave_alignment=.35;q.wave_direction=R(150);q.wave_scale_min=.01;q.time=t;q.use_foam=True;q.foam_layer_name='foam';q.foam_coverage=cov;q.random_seed=seed;o.location=(-size*(rep//2),-size*(rep-2),0);me.materials.append(water_mat(base));o.pass_index=1
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);mw=o.matrix_world;bv=BVHTree.FromPolygons([mw@v.co for v in e.data.vertices],[p.vertices for p in e.data.polygons])
    def ht(x,y):h=bv.ray_cast(Vector((x,y,60)),Vector((0,0,-1)))[0];return h.z if h else 0.
    anim(lambda i:setattr(q,'time',t+i*.17),o);return o,ht
def sky(stops,sun=(-.2,-1,.1),sc=(1,.58,.3),se=4.6,lit=(2.1,.7,.27),dk=(.085,.065,.095),cov=(.44,.63),halo=((1,.45,.18),14,.75),disc=((1,.7,.4),260,2.6),st=1.,ang=1.2,cs=.62,dome=0.13):
    S=bpy.context.scene;w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;L=t.links.new;bg=t.nodes['Background'];tc=N(t,'ShaderNodeTexCoord');sp=N(t,'ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0]);sun=Vector(sun).normalized()
    hz=N(t,'ShaderNodeMath',operation='MAXIMUM',i={1:0.});L(sp.outputs[2],hz.inputs[0]);cr=N(t,'ShaderNodeValToRGB');E=cr.color_ramp.elements
    while len(E)<len(stops):E.new(.5)
    for e,(p,c) in zip(E,stops):e.position=p;e.color=(*c,1)
    L(hz.outputs[0],cr.inputs[0]);nv=N(t,'ShaderNodeVectorMath',operation='NORMALIZE');L(tc.outputs['Generated'],nv.inputs[0]);dt=N(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT',i={1:sun});L(nv.outputs[0],dt.inputs[0]);dv=dt.outputs['Value']
    def pw(e,m):a=N(t,'ShaderNodeMath',operation='MAXIMUM',i={1:0.});L(dv,a.inputs[0]);p=N(t,'ShaderNodeMath',operation='POWER',i={1:e});L(a.outputs[0],p.inputs[0]);q=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:m});L(p.outputs[0],q.inputs[0]);return q.outputs[0]
    dz=N(t,'ShaderNodeMath',operation='ADD',i={1:dome});L(hz.outputs[0],dz.inputs[0]);pr=N(t,'ShaderNodeVectorMath',operation='DIVIDE');L(tc.outputs['Generated'],pr.inputs[0]);L(dz.outputs[0],pr.inputs[1])
    def cloud(off):a=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD',i={1:(.85,1.5,0),2:off});L(pr.outputs[0],a.inputs[0]);n=N(t,'ShaderNodeTexNoise',i={'Scale':cs,'Detail':14,'Roughness':.57,'Distortion':.35});L(a.outputs[0],n.inputs[0]);r=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',i={1:cov[0],2:cov[1]});L(n.outputs[0],r.inputs[0]);return r.outputs[0]
    c0=cloud((3.1,1.7,0));c1=cloud((3.1-.3*sun.x,1.7-.3*sun.y,0));ed=N(t,'ShaderNodeMath',operation='SUBTRACT',use_clamp=True);L(c0,ed.inputs[0]);L(c1,ed.inputs[1]);g=pw(5,1.);am=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:1.6});L(ed.outputs[0],am.inputs[0]);g3=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:.45});L(g,g3.inputs[0]);L(g3.outputs[0],am.inputs[2]);cm=N(t,'ShaderNodeMix',data_type='RGBA');cm.inputs[6].default_value=(*dk,1);cm.inputs[7].default_value=(*lit,1);L(am.outputs[0],cm.inputs[0]);al=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:.9});L(c0,al.inputs[0]);sm=N(t,'ShaderNodeMix',data_type='RGBA');L(al.outputs[0],sm.inputs[0]);L(cr.outputs[0],sm.inputs[6]);L(cm.outputs[2],sm.inputs[7]);o=sm.outputs[2]
    for col,e,m in(halo,disc):q=pw(e,m);r=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='ADD');r.inputs[0].default_value=1;L(o,r.inputs[6]);c=N(t,'ShaderNodeVectorMath',operation='SCALE',i={0:col});L(q,c.inputs['Scale']);L(c.outputs[0],r.inputs[7]);o=r.outputs[2]
    L(o,bg.inputs[0]);bg.inputs[1].default_value=st
    if se:l=bpy.data.lights.new('sun','SUN');l.energy=se;l.color=sc;l.angle=R(ang);lo=link(bpy.data.objects.new('sun',l));lo.rotation_euler=sun.to_track_quat('Z','Y').to_euler()
def dark(c=(.01,.012,.02),st=1.):S=bpy.context.scene;w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=st
def camera(loc,to,lens=46,fd=None,fs=2.8):
    S=bpy.context.scene;cd=bpy.data.cameras.new('c');cam=link(bpy.data.objects.new('c',cd));S.camera=cam;cd.lens=lens;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam.location=loc;cam.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cd.clip_end=2000
    if fd:cd.dof.use_dof=True;cd.dof.focus_distance=fd;cd.dof.aperture_fstop=fs
    return cam
def proj(p):S=bpy.context.scene;bpy.context.view_layer.update();v=world_to_camera_view(S,S.camera,Vector(p));return(round(v.x,4),round(1-v.y,4),round(v.z,3))
def start():
    bpy.ops.wm.read_factory_settings(use_empty=True);_FC.clear();_LB.clear();_MS.clear();ANIM.clear();_SK[0]=None;S=bpy.context.scene;S.render.engine='CYCLES';C=S.cycles;C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=5;C.diffuse_bounces=2;C.glossy_bounces=2;C.transmission_bounces=2;C.sample_clamp_indirect=4;C.caustics_reflective=False;C.caustics_refractive=False;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.render.use_persistent_data=True;return S
