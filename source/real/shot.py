import bpy,sys,math,os,random
import numpy as np
from mathutils import Vector,noise,Euler
from mathutils.bvhtree import BVHTree
R=math.radians
def N(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items():
        if a=='i':
            for x,y in b.items():n.inputs[x].default_value=y
        else:setattr(n,a,b)
    return n
def mat(name,**p):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in p.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def fabric(name,col,col2,scale=900,rough=.9,sheen=.5):
    m,t,b=mat(name,Roughness=rough);b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Specular IOR Level'].default_value=.2;L=t.links.new
    tc=N(t,'ShaderNodeTexCoord');n1=N(t,'ShaderNodeTexNoise',i={'Scale':5,'Detail':8});L(tc.outputs['Object'],n1.inputs['Vector'])
    mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*col,1);mx.inputs[7].default_value=(*col2,1);L(n1.outputs[0],mx.inputs[0]);L(mx.outputs[2],b.inputs['Base Color'])
    w=[N(t,'ShaderNodeTexWave',bands_direction=d,i={'Scale':scale/6.28,'Distortion':1.5,'Detail':2}) for d in'XZ'];ad=N(t,'ShaderNodeMath',operation='ADD')
    for k,q in enumerate(w):L(tc.outputs['Object'],q.inputs['Vector']);L(q.outputs[1],ad.inputs[k])
    n2=N(t,'ShaderNodeTexNoise',i={'Scale':45,'Detail':6});L(tc.outputs['Object'],n2.inputs['Vector']);a2=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(n2.outputs[0],a2.inputs[0]);a2.inputs[1].default_value=3.;L(ad.outputs[0],a2.inputs[2])
    bp=N(t,'ShaderNodeBump',i={'Strength':.35,'Distance':.0016});L(a2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def build(SX=432,SY=768,spp=96,ocean_t=1.0,frozen='frozen.blend',world='dawn'):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
    with bpy.data.libraries.load(os.path.abspath(frozen)) as (a,b):b.objects=a.objects
    O={}
    root=bpy.data.objects.new('root',None);S.collection.objects.link(root)
    for o in b.objects:
        S.collection.objects.link(o);O[o.name[2:].split('.')[0]]=o;o.parent=root
        o.data.shade_smooth()
    skin,t,bs=mat('skin',Roughness=.46);bs.inputs['Subsurface Weight'].default_value=.22;bs.inputs['Subsurface Radius'].default_value=(.012,.004,.0022);bs.inputs['Subsurface Scale'].default_value=1
    tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',i={'Scale':22,'Detail':9});t.links.new(tc.outputs['Object'],n.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.30,.155,.085,1);mx.inputs[7].default_value=(.42,.235,.145,1);t.links.new(n.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],bs.inputs['Base Color'])
    v=N(t,'ShaderNodeTexVoronoi',i={'Scale':900});t.links.new(tc.outputs['Object'],v.inputs['Vector']);bp=N(t,'ShaderNodeBump',i={'Strength':.18,'Distance':.0006});t.links.new(v.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],bs.inputs['Normal'])
    for k,m in(('collider',skin),('robe',fabric('linen',(.70,.63,.50),(.80,.75,.64),900,.92,.15)),('mantle',fabric('wool',(.23,.018,.016),(.33,.030,.022),700,.97,.12))):
        o=O[k];o.data.materials.clear();o.data.materials.append(m)
        if k!='collider':
            q=o.modifiers.new('t','SOLIDIFY');q.thickness=.004 if k=='robe' else .007;q=o.modifiers.new('s','SUBSURF');q.render_levels=2;q.levels=0
        else:q=o.modifiers.new('s','SUBSURF');q.render_levels=1;q.levels=0
    hair(S,O['collider'],root)
    # ---- sea ----
    me=bpy.data.meshes.new('sea');sea=bpy.data.objects.new('sea',me);S.collection.objects.link(sea);q=sea.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.resolution=q.viewport_resolution=18;q.spatial_size=38;q.size=1;q.repeat_x=9;q.repeat_y=9;q.wave_scale=.50;q.choppiness=1.15;q.wind_velocity=7.5;q.wave_alignment=.35;q.wave_direction=R(150);q.wave_scale_min=.01;q.time=ocean_t;q.use_foam=True;q.foam_layer_name='foam';q.foam_coverage=.06;q.random_seed=4;sea.location=(-38*4,-38*7,0)
    m,t,b=mat('water',Roughness=.035,IOR=1.333);b.inputs['Base Color'].default_value=(.004,.022,.028,1);b.inputs['Specular IOR Level'].default_value=.6
    tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',i={'Scale':2.4,'Detail':10,'Roughness':.62});t.links.new(tc.outputs['Object'],n.inputs[0]);bp=N(t,'ShaderNodeBump',i={'Strength':.22,'Distance':.05});t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    at=N(t,'ShaderNodeAttribute',attribute_name='foam');n2=N(t,'ShaderNodeTexNoise',i={'Scale':14,'Detail':10,'Roughness':.7});t.links.new(tc.outputs['Object'],n2.inputs[0]);mu=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(at.outputs['Fac'],mu.inputs[0]);t.links.new(n2.outputs[0],mu.inputs[1]);rp=N(t,'ShaderNodeMapRange',i={1:.22,2:.6});t.links.new(mu.outputs[0],rp.inputs[0])
    mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.004,.022,.028,1);mx.inputs[7].default_value=(.75,.8,.8,1);t.links.new(rp.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],b.inputs['Base Color']);mr=N(t,'ShaderNodeMapRange',i={3:.035,4:.6});t.links.new(rp.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Roughness'])
    me.materials.append(m)
    dg=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=sea.evaluated_get(dg);mw=sea.matrix_world;Vv=[mw@v.co for v in e.data.vertices];print('SEA',[(min(v[i] for v in Vv),max(v[i] for v in Vv)) for i in range(3)]);bv=BVHTree.FromPolygons(Vv,[p.vertices for p in e.data.polygons])
    ht=lambda x,y:bv.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))[0].z if bv.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))[0] else 0.
    fz=max(ht(x,y) for x in(-.2,0,.2) for y in(-.2,0,.2));low=min((v.co.z for v in O['collider'].data.vertices));root.location=(0,0,fz-low-.05);root.rotation_euler=(0,0,R(0))
    boat(S,ht)
    # ---- sky ----
    sky(S,world)
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cd.lens=46;cd.sensor_fit='VERTICAL';cd.sensor_height=36
    cam.location=(1.15,4.6,fz+1.05);tg=Vector((-.40,0,fz+1.0));cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler();cd.dof.use_dof=True;cd.dof.focus_distance=4.7;cd.dof.aperture_fstop=2.8
    S.view_settings.exposure=.55;fl=bpy.data.lights.new('fill','AREA');fl.energy=95;fl.size=3.5;fl.color=(.62,.74,1);fo=bpy.data.objects.new('fill',fl);fo.location=(3.4,4.2,fz+3.2);fo.rotation_euler=(Vector((0,0,fz+1))-fo.location).to_track_quat('-Z','Y').to_euler();fo.visible_glossy=False;S.collection.objects.link(fo)
    S.render.engine='CYCLES';C=S.cycles;C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=6;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=2;C.sample_clamp_indirect=4;C.caustics_reflective=False
    S.render.resolution_x=SX;S.render.resolution_y=SY;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.render.use_persistent_data=True;return S,O,root,sea,cam
def hair(S,b,root,n=16000,seed=3,GU=1.,f=None,L0=.36,W0=(.34,.12,-.02),mel=(.86,.62),man=None,rr=1.,cache=None):
    rng=np.random.default_rng(seed);me=b.data;vs=np.array([v.co[:] for v in me.vertices]);mid=np.abs(vs[:,0])<.12;zt=vs[mid][:,2].max();hd=vs[mid&(vs[:,2]>zt-.24)];c=hd.mean(0)
    # the head may be turned: face direction from the nose
    f=np.array([.469,-.883,0]) if f is None else np.array([f[0],f[1],0])/np.hypot(f[0],f[1]);side=np.array([-f[1],f[0],0]);P=[];Nn=[]
    ps=[p for p in me.polygons if p.center.z>zt-.20 and abs(p.center.x)<.13];ar=np.array([p.area for p in ps]);cen=np.array([p.center[:] for p in ps]);nor=np.array([p.normal[:] for p in ps]);u=(cen-c)@f;s=(cen-c)@side;z=cen[:,2]-zt
    sc=((z>-.055)&(u<.075))|((u<.035)&(z>-.10))|((u<-.01)&(z>-.175));sc&=~((np.abs(s)>.066)&(z<-.095)&(u>-.03));beard=(u>.045)&(z<-.178)&(z>-.245)|((u>.0)&(z<-.165)&(z>-.24)&(np.abs(s)>.035))
    def cu(mask,cnt):
        key=str(cnt)
        if cache is not None and key in cache:I,Rr,nr=cache[key]
        else:
            w=ar*mask;w=w/w.sum();i=rng.choice(len(ps),cnt,p=w);I=np.array([ps[j].index for j in i]);Rr=rng.random((cnt,3));Rr/=Rr.sum(1,keepdims=True);nr=rng.normal(0,.035,(cnt,16,3))
            if cache is not None:cache[key]=(I,Rr,nr)
        out=[];no=[]
        for j,r in zip(I,Rr):
            q=me.polygons[int(j)];v=[Vector(vs[k]) for k in q.vertices];out.append(v[0]*r[0]+v[1]*r[1]+v[2]*r[2]);no.append(q.normal[:])
        pp=np.array(out)
        if cache is not None:cache.setdefault('p'+key,pp.copy())
        return pp,np.array(no),(cache['p'+key] if cache is not None else pp),nr
    bv=BVHTree.FromPolygons([v.co for v in me.vertices],[p.vertices for p in me.polygons])
    man=man or S.objects.get('F_mantle')or b;bm=BVHTree.FromPolygons([v.co for v in man.data.vertices],[p.vertices for p in man.data.polygons]);SG=[]
    def grow(p,nn,L,K,wind,stiff,p0,nr):
        cl=noise.noise_vector(Vector(p0)*38);cl2=noise.noise_vector(Vector(p0)*9);l=L*(.78+.3*abs(nr[15][0]*20%1));st=l/K;x=Vector(p);d=Vector(nn);pts=[x.copy()]
        for k in range(1,K+1):
            t=k/K;fl=Vector(-f)*.55 if t<.35 else Vector((0,0,0));d=(d*stiff+Vector((0,0,-1))*(.42+.42*t)+fl*.6+wind*t*(1+.5*cl2.x)+cl*.12+cl2*.12*t+Vector(nr[k])).normalized();y=x+d*st
            for B,g in((bv,.006),(bm,.012)):
                h=B.find_nearest(y,.05)
                if h[0] and (y-h[0]).dot(h[1])*(1 if B is bv else 1)<g and B is bv:y=h[0]+h[1]*g
                elif B is bm and h[0] and (y-h[0]).length<g:y=y+Vector((0,.012,.004))
            d=(y-x).normalized();x=y;pts.append(x.copy())
        return pts
    a,an,a0,nr=cu(sc,n)
    for p,q,p0,n_ in zip(a,an,a0,nr):SG.append((grow(p,q,L0,14,Vector(W0)*GU,1.0,p0,n_),.000085*rr))
    a,an,a0,nr=cu(beard,3000)
    for p,q,p0,n_ in zip(a,an,a0,nr):SG.append((grow(p,q,.055,6,Vector((.1,.03,0)),1.3,p0,n_),.00008))
    h=bpy.data.hair_curves.new('hair');h.add_curves([len(s[0]) for s in SG]);pos=np.array([q for s in SG for q in s[0]],dtype=np.float32).ravel();h.position_data.foreach_set('vector',pos)
    rad=np.concatenate([np.linspace(s[1],s[1]*.35,len(s[0])) for s in SG]).astype(np.float32);at=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');at.data.foreach_set('value',rad)
    o=bpy.data.objects.new('hair',h);S.collection.objects.link(o);o.parent=root;m=bpy.data.materials.new('hair');m.use_nodes=True;t=m.node_tree;t.nodes.clear();q=N(t,'ShaderNodeBsdfHairPrincipled',parametrization='MELANIN');q.inputs['Melanin'].default_value=mel[0];q.inputs['Melanin Redness'].default_value=mel[1];q.inputs['Roughness'].default_value=.28;q.inputs['Random Color'].default_value=.25;ou=N(t,'ShaderNodeOutputMaterial');t.links.new(q.outputs[0],ou.inputs[0]);h.materials.append(m);return o
def boat(S,ht):
    V=[];F=[];nu,nv=48,14;L,Wd,H=7.2,1.15,1.0
    for sd in(0,1):
        off=.05*sd
        for i in range(nu+1):
            u=i/nu*2-1;w=(Wd-off)*max(0,(1-abs(u)**2.6))**.7+.02;sh=H*(1+.55*abs(u)**2.6)
            for j in range(-nv,nv+1):
                a=j/nv;s=math.copysign(abs(a)**.62,a);y=w*s;z=sh*(abs(a)**2.1)-.45+off;V.append((u*L/2*(1+.10*abs(a)),y,z))
    W=2*nv+1
    for sd in(0,1):
        b=sd*(nu+1)*W
        for i in range(nu):
            for j in range(W-1):q=[b+i*W+j,b+i*W+j+1,b+(i+1)*W+j+1,b+(i+1)*W+j];F.append(q if sd else q[::-1])
    b=(nu+1)*W
    for i in range(nu):
        for j in(0,W-1):F.append([i*W+j,(i+1)*W+j,b+(i+1)*W+j,b+i*W+j])
    m=bpy.data.meshes.new('hull');m.from_pydata(V,[],F);h=bpy.data.objects.new('hull',m);S.collection.objects.link(h);m.shade_smooth()
    wd,t,bs=mat('wood',Roughness=.62);tc=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping',i={'Scale':(.6,5,9)});t.links.new(tc.outputs['Object'],mp.inputs[0]);n=N(t,'ShaderNodeTexNoise',i={'Scale':2.2,'Detail':10,'Roughness':.65});t.links.new(mp.outputs[0],n.inputs[0]);cr=N(t,'ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.03,.014,.006,1);cr.color_ramp.elements[1].color=(.23,.125,.06,1);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;t.links.new(n.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],bs.inputs['Base Color'])
    wv=N(t,'ShaderNodeTexWave',bands_direction='Z',wave_profile='SAW',i={'Scale':1.35,'Distortion':.3});t.links.new(tc.outputs['Object'],wv.inputs[0]);bp=N(t,'ShaderNodeBump',i={'Strength':.7,'Distance':.03});ad=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD');t.links.new(n.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.35;t.links.new(wv.outputs[1],ad.inputs[2]);t.links.new(ad.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],bs.inputs['Normal']);m.materials.append(wd)
    def rod(p,q,r):
        p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=r,depth=(q-p).length,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();o.data.materials.append(wd);o.data.shade_smooth();o.parent=h;return o
    rod((.3,0,-.3),(.3,0,5.4),.07);rod((.3,-2.1,4.9),(.3,2.1,5.0),.045)
    for x in(-1.7,-.5,.9,1.9):rod((x,-1.0,.33),(x,1.0,.33),.06)
    for e in((3.6,0,1.1),(-3.6,0,1.1)):rod(e,(.3,0,5.35),.009)
    n=40;V=[];F=[]
    for i in range(n+1):
        for k in range(n+1):u=i/n*2-1;v=k/n;b=.75*math.sin(math.pi*min(1,v*1.02))*(1-.8*u*u)+.05*math.sin(9*u+5*v);V.append((.3+b,2.0*u*(1-.06*v),4.88-3.5*v+.10*v*math.cos(u*3.1)))
    for i in range(n):
        for k in range(n):a=i*(n+1)+k;F.append((a,a+1,a+n+2,a+n+1))
    m=bpy.data.meshes.new('sail');m.from_pydata(V,[],F);m.shade_smooth();s=bpy.data.objects.new('sail',m);S.collection.objects.link(s);s.parent=h;fm=fabric('sailcloth',(.50,.43,.32),(.62,.55,.43),300);nt=fm.node_tree;b=nt.nodes['Principled BSDF'];tr=N(nt,'ShaderNodeBsdfTranslucent',i={'Color':(.6,.45,.28,1)});ms=N(nt,'ShaderNodeMixShader',i={0:.35});ou=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0];nt.links.new(b.outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],ou.inputs[0]);m.materials.append(fm);s.modifiers.new('t','SOLIDIFY').thickness=.01
    x,y=-7.6,-19.;h.location=(x,y,ht(x,y)+.12);h.rotation_euler=(R(4),R(-5),R(24));return h
def sky(S,k):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;L=t.links.new;bg=t.nodes['Background'];tc=N(t,'ShaderNodeTexCoord');sp=N(t,'ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0])
    sun=Vector((-.245,-1,.095)).normalized() if k=='dawn' else Vector((.35,-1,.55)).normalized()
    hz=N(t,'ShaderNodeMath',operation='MAXIMUM',i={1:.0});L(sp.outputs[2],hz.inputs[0]);cr=N(t,'ShaderNodeValToRGB');E=cr.color_ramp.elements
    cs=[(0,(1.0,.46,.17)),(.045,(.78,.36,.19)),(.13,(.30,.23,.27)),(.30,(.075,.12,.22)),(1,(.015,.035,.09))] if k=='dawn' else [(0,(.035,.055,.09)),(.2,(.018,.032,.065)),(1,(.004,.009,.024))]
    while len(E)<len(cs):E.new(.5)
    for e,(p,c) in zip(E,cs):e.position=p;e.color=(*c,1)
    L(hz.outputs[0],cr.inputs[0])
    nv=N(t,'ShaderNodeVectorMath',operation='NORMALIZE');L(tc.outputs['Generated'],nv.inputs[0]);dt=N(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT',i={1:sun});L(nv.outputs[0],dt.inputs[0]);dv=dt.outputs['Value']
    def pw(e,m):
        a=N(t,'ShaderNodeMath',operation='MAXIMUM',i={1:0.});L(dv,a.inputs[0]);p=N(t,'ShaderNodeMath',operation='POWER',i={1:e});L(a.outputs[0],p.inputs[0]);q=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:m});L(p.outputs[0],q.inputs[0]);return q.outputs[0]
    # clouds on a flat layer overhead, brighter on the side near the sun
    dz=N(t,'ShaderNodeMath',operation='ADD',i={1:.13});L(hz.outputs[0],dz.inputs[0]);pr=N(t,'ShaderNodeVectorMath',operation='DIVIDE');L(tc.outputs['Generated'],pr.inputs[0]);L(dz.outputs[0],pr.inputs[1])
    def cloud(off):
        a=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD',i={1:(.85,1.5,0),2:off});L(pr.outputs[0],a.inputs[0]);n=N(t,'ShaderNodeTexNoise',i={'Scale':.62,'Detail':14,'Roughness':.57,'Distortion':.35});L(a.outputs[0],n.inputs[0]);r=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',i={1:.44,2:.63});L(n.outputs[0],r.inputs[0]);return r.outputs[0]
    c0=cloud((3.1,1.7,0));c1=cloud((3.1-.10*sun.x*3,1.7-.10*sun.y*3,0));ed=N(t,'ShaderNodeMath',operation='SUBTRACT',use_clamp=True);L(c0,ed.inputs[0]);L(c1,ed.inputs[1])
    lit=(2.1,.70,.27) if k=='dawn' else (.12,.16,.24);dk=(.085,.065,.095) if k=='dawn' else (.012,.018,.032)
    g=pw(5,1.0);am=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:1.6});L(ed.outputs[0],am.inputs[0]);g3=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:.45});L(g,g3.inputs[0]);L(g3.outputs[0],am.inputs[2]);cm=N(t,'ShaderNodeMix',data_type='RGBA');cm.inputs[6].default_value=(*dk,1);cm.inputs[7].default_value=(*lit,1);L(am.outputs[0],cm.inputs[0])
    al=N(t,'ShaderNodeMath',operation='MULTIPLY',i={1:.88});L(c0,al.inputs[0]);sm=N(t,'ShaderNodeMix',data_type='RGBA');L(al.outputs[0],sm.inputs[0]);L(cr.outputs[0],sm.inputs[6]);L(cm.outputs[2],sm.inputs[7])
    def addg(col,e,m,src):
        q=pw(e,m);r=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='ADD');r.inputs[0].default_value=1;L(src,r.inputs[6]);c=N(t,'ShaderNodeVectorMath',operation='SCALE',i={0:col});L(q,c.inputs['Scale']);L(c.outputs[0],r.inputs[7]);return r.outputs[2]
    o=sm.outputs[2];o=addg((1,.45,.18) if k=='dawn' else (.3,.4,.6),14,.75 if k=='dawn' else .12,o);o=addg((1,.7,.4) if k=='dawn' else (.6,.7,.9),260,2.6 if k=='dawn' else .5,o);L(o,bg.inputs[0]);bg.inputs[1].default_value=1.
    l=bpy.data.lights.new('sun','SUN');l.energy=4.6 if k=='dawn' else .9;l.color=(1,.58,.30) if k=='dawn' else (.55,.70,1);l.angle=R(1.2);lo=bpy.data.objects.new('sun',l);lo.rotation_euler=sun.to_track_quat('Z','Y').to_euler();S.collection.objects.link(lo)
if __name__=='__main__':
    a=sys.argv;S,*_=build(int(a[2]),int(a[3]),int(a[4]),world=a[5] if len(a)>5 else 'dawn');S.render.filepath=os.path.abspath(a[1]);bpy.ops.render.render(write_still=True)
