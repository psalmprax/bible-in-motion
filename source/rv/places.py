"""places.py name... [test] : builds each place in 3D and bakes colour, light map and distance. One camera for all, so any figure stands right in any place."""
import sys,os,math,time
os.chdir('/home/claude/real');sys.path[:0]=['/home/claude/real','/home/claude/rv']
from lib import *
import lib,importlib.util
sp_=importlib.util.spec_from_file_location('rh','/home/claude/rv/hum.py');rh=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(rh)
F_=1.3;HC=.95;U0,U1,V0,V1=-.75,.75,-.54,.54
A=np.array
def at(u,d):return -u*d/F_,-d
def smth(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def M_(n,c,size,c2=None):m=rh.mat(n,c,.95,c2 or tuple(x*.62 for x in c),.4,20);rh.real(m,size,False);return m
def land(fn,m,nx=760,ny=820,d0=1.5,d1=1500,um=.98):
    d=np.exp(np.linspace(math.log(d0),math.log(d1),ny));u=np.linspace(-um,um,nx);U,D=np.meshgrid(u,d);X,Y=-U*D/F_,-D;Z=fn(X,Y);V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None];F=np.stack([i,i+1,i+nx+1,i+nx],-1).reshape(-1,4)
    me=bpy.data.meshes.new('land');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.update(calc_edges=True);me.shade_smooth();me.materials.append(m);return link(bpy.data.objects.new('land',me))
def soil(c1,c2,rock=((.13,.10,.08),(.36,.29,.22)),veg=None,vk=.55,snow=None,slope=(.62,.86),wet=0,sc=1.):
    m,t,b=mat('soil',Roughness=.95);L=t.links.new;b.inputs['Specular IOR Level'].default_value=.18+wet;g=N(t,'ShaderNodeNewGeometry');P=g.outputs['Position'];ln=N(t,'ShaderNodeVectorMath',operation='LENGTH');L(P,ln.inputs[0])
    def ns(s,d=8,r=.62):x=N(t,'ShaderNodeTexNoise',i={'Scale':s,'Detail':d,'Roughness':r});L(P,x.inputs[0]);return x.outputs[0]
    def rng(x,a,b_,c=0.,d=1.):r=N(t,'ShaderNodeMapRange',i={1:a,2:b_,3:c,4:d});L(x,r.inputs[0]);return r.outputs[0]
    def mix(f,a,b_):
        q=N(t,'ShaderNodeMix',data_type='RGBA');L(f,q.inputs[0])
        for k,v in((6,a),(7,b_)):
            if hasattr(v,'node'):L(v,q.inputs[k])
            else:q.inputs[k].default_value=(*v,1)
        return q.outputs[2]
    far=rng(ln.outputs['Value'],14,70);nn=ns(1.3*sc,9,.68);nf=ns(.05*sc,10,.66);mm=N(t,'ShaderNodeMix');L(far,mm.inputs[0]);L(nn,mm.inputs[2]);L(nf,mm.inputs[3]);nm=mm.outputs[0]
    col=mix(rng(nm,.36,.66),c1,c2);col=mix(rng(ns(14*sc,6,.7),.40,.72,0,.45),col,tuple(x*.55 for x in c1))
    if veg:col=mix(rng(ns(.22,9,.72),vk,vk+.07,0,.92),col,mix(rng(ns(2.3,6),.3,.7),tuple(x*.55 for x in veg),veg))
    sp=N(t,'ShaderNodeSeparateXYZ');L(g.outputs['Normal'],sp.inputs[0]);st=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:.35});L(nf,st.inputs[0]);L(sp.outputs[2],st.inputs[2]);ps=N(t,'ShaderNodeSeparateXYZ');L(P,ps.inputs[0]);wv=N(t,'ShaderNodeTexNoise',i={'Scale':.25,'Detail':9,'Roughness':.7});mp=N(t,'ShaderNodeMapping',i={'Scale':(.12,.12,1.6)});L(P,mp.inputs[0]);L(mp.outputs[0],wv.inputs[0])
    rk=mix(rng(wv.outputs[0],.34,.66),*rock);col=mix(rng(st.outputs[0],slope[0]+.17,slope[1]+.17,1,0),col,rk)
    if snow:q=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:60});L(nf,q.inputs[0]);L(ps.outputs[2],q.inputs[2]);col=mix(rng(q.outputs[0],snow,snow+30),col,(.8,.82,.86))
    L(col,b.inputs['Base Color']);bp=N(t,'ShaderNodeBump',i={'Strength':.55,'Distance':.05});L(nn,bp.inputs['Height']);b2=N(t,'ShaderNodeBump',i={'Strength':.9,'Distance':2.2});L(nf,b2.inputs['Height']);L(bp.outputs[0],b2.inputs['Normal']);mb=N(t,'ShaderNodeMix',data_type='VECTOR');L(far,mb.inputs[0]);L(bp.outputs[0],mb.inputs[4]);L(b2.outputs[0],mb.inputs[5]);L(mb.outputs[1],b.inputs['Normal'])
    if wet:b.inputs['Roughness'].default_value=.55
    return m
def hills(seed=0.,h=1.,near=60,far=1100,ridge=True,gap=0.):
    """ranges behind: h is about how many metres per kilometre of distance they stand"""
    def f(x,y):
        d=np.maximum(-y,1);w=smth(d,near,near*5);u=-x*F_/d;k=1-gap*np.exp(-(u/.22)**2);o=6 if ridge else 5
        r1=fbm(x*.0052+seed,y*.0040+seed,o,ridge=ridge,g=.44);r2=fbm(x*.0017+seed*2,y*.0013,7,ridge=ridge,g=.46);far_=smth(d,250,520)
        return w*k*h*((1-far_)*62*np.maximum(r1-.40,0)**1.15*smth(d,near,300)+far_*330*np.maximum(r2-.36,0)**1.2)*(1-.55*smth(d,1200,1500))
    return f
def rough(a=.05,b=.35,flat=9):
    return lambda x,y:a*(fbm(x*1.7,y*1.7,5)-.5)+b*(fbm(x*.11+3,y*.11,5)-.5)*smth(-y,flat*.4,flat*4)*3
_T={}
def leafm(c):
    k=tuple(c)
    if k in _T:return _T[k]
    m,t,b=mat('leaf',Roughness=.5);h=N(t,'ShaderNodeObjectInfo');g=N(t,'ShaderNodeNewGeometry');n=N(t,'ShaderNodeTexNoise',i={'Scale':1.6,'Detail':5});t.links.new(g.outputs['Position'],n.inputs[0]);r=N(t,'ShaderNodeMapRange',i={1:.3,2:.7});t.links.new(n.outputs[0],r.inputs[0]);x=N(t,'ShaderNodeMix',data_type='RGBA');x.inputs[6].default_value=(*[v*.5 for v in c],1);x.inputs[7].default_value=(*[v*1.25 for v in c],1);t.links.new(r.outputs[0],x.inputs[0]);t.links.new(x.outputs[2],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.35;_T[k]=m;return m
def tree(kind,seed=1,lc=(.085,.105,.045),n=26000):
    """one tree of its kind, as a mesh to be placed many times"""
    k=(kind,seed,tuple(lc))
    if k in _T:return _T[k]
    rg=np.random.default_rng(seed);V=[];F=[];MI=[]
    def tb(pts,rs,seg=9):
        b0=len(V)
        for i,p in enumerate(pts):
            d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];d=d/np.linalg.norm(d);a=np.cross(d,[0,1.,.1]);a/=np.linalg.norm(a);b=np.cross(d,a)
            for j in range(seg):t=j/seg*6.283;V.append(p+(a*math.cos(t)+b*math.sin(t))*rs[i]*(1+.12*math.sin(t*3+i)))
        for i in range(len(pts)-1):
            for j in range(seg):F.append((b0+i*seg+j,b0+i*seg+(j+1)%seg,b0+(i+1)*seg+(j+1)%seg,b0+(i+1)*seg+j));MI.append(0)
    tips=[]
    def br(p,d,l,r,k_,bend):
        P=[p]
        for i in range(6):d=d+rg.normal(0,bend,3)+A([0,0,.06]);d/=np.linalg.norm(d);p=p+d*l/6;P.append(p)
        tb(P,np.linspace(r,r*.62,7),9 if k_>1 else 5)
        if k_>0:
            for q in range(rg.integers(3,5) if k_>1 else 4):br(P[rg.integers(4,7)],d*.55+rg.normal(0,.75,3)*A([1,1,.6]),l*rg.uniform(.6,.8),r*.55,k_-1,bend)
        else:tips.extend(P[2:])
    lf=(.075,.019)
    if kind=='olive':br(A([0,0,-.1]),A([.15,.05,1.]),1.5,.26,3,.17);lf=(.085,.022)
    elif kind=='oak':br(A([0,0,-.1]),A([.03,.02,1.]),2.4,.24,4,.10);lf=(.12,.05)
    elif kind=='acacia':br(A([0,0,-.1]),A([.2,.0,1.]),2.6,.17,3,.13);lf=(.06,.022)
    elif kind=='cypress':
        H=8;tb([A([0,0,0]),A([0,0,H*.9])],[.14,.02]);z=rg.random(6000)**1.15*H;a=rg.uniform(0,6.283,6000);r=.85*np.sin(np.pi*np.clip(z/H*.86+.13,0,1))**.8*rg.uniform(.75,1.,6000);tips=list(np.stack([r*np.cos(a),r*np.sin(a),z+.2],1));lf=(.17,.045)
    elif kind=='palm':
        P=[A([.5*(i/9)**2,.1*math.sin(i*.4),i/9*7.2]) for i in range(10)];tb(P,[.24,.19]+[.155]*7+[.19]);top=P[-1]
        for i in range(34):
            a=i*2.4+rg.normal(0,.1);e=rg.uniform(-.35,1.15);L=rg.uniform(2.3,3.1);d=A([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]);q=top.copy();Q=[q]
            for j in range(12):d=d+A([0,0,-.115]);d/=np.linalg.norm(d);q=q+d*L/12;Q.append(q)
            tb(Q,np.linspace(.024,.005,13),4);s=np.cross(d,[0,0,1.]);s/=np.linalg.norm(s)+1e-6
            for j in range(1,12):
                for f_ in(0,.33,.66):
                    c=Q[j]*(1-f_)+Q[min(j+1,12)]*f_;w=.55*math.sin(math.pi*min(1,(j+f_)/12*.9+.1))
                    for sd in(-1,1):b0=len(V);e2=s*sd*.85+(Q[min(j+1,12)]-Q[j])/(L/12)*.55+A([0,0,-.30]);V.extend([c,c+e2*w*.5+A([0,0,.02]),c+e2*w,c+e2*w*.5-A([0,0,.02])]);F.append((b0,b0+1,b0+2,b0+3));MI.append(1)
        tips=[]
    if tips:
        T=A(tips);sg={'olive':.22,'oak':.30,'acacia':(.34,.34,.10),'cypress':.03}[kind];c=T[rg.integers(len(T),size=n)]+np.clip(rg.normal(0,1,(n,3)),-1.7,1.7)*sg;d=rg.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True)
        if kind=='cypress':d=d*.4+A([0,0,1.]);d/=np.linalg.norm(d,axis=1,keepdims=True)
        s=np.cross(d,rg.normal(0,1,(n,3)));s/=np.linalg.norm(s,axis=1,keepdims=True);l=rg.uniform(.7,1.3,(n,1));Q=np.stack([c,c+d*lf[0]*l*.5+s*lf[1]*l,c+d*lf[0]*l,c+d*lf[0]*l*.5-s*lf[1]*l],1).reshape(-1,3);b0=len(V);V.extend(Q);i=np.arange(n)*4+b0;F.extend(np.stack([i,i+1,i+2,i+3],1).tolist());MI.extend([1]*n)
    me=bpy.data.meshes.new('tree');me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.materials.append(barkm());me.materials.append(leafm(lc));me.polygons.foreach_set('material_index',MI);me.update();_T[k]=me;return me
def barkm():
    if 'bark' not in _T:_T['bark']=wood((.05,.035,.025),(.20,.15,.11),(6,6,1.2),.9)
    return _T['bark']
def put(me,fn,u,d,s=1.,rz=None,dz=0):
    x,y=at(u,d);o=link(bpy.data.objects.new('o',me));o.location=(x,y,float(fn(A([x]),A([y]))[0])+dz);o.scale=(s,)*3 if not isinstance(s,tuple) else s;o.rotation_euler=(0,0,(u*97+d*13)%6.28 if rz is None else rz);return o
def scatter(mes,fn,n,ur,dr,sr,seed=1,p=1.6,keep=lambda u,d:True):
    rg=np.random.default_rng(seed);k=0
    for i in range(n*5):
        u=rg.uniform(*ur);d=dr[0]*(dr[1]/dr[0])**(rg.random()**(1/p))
        if keep(u,d):put(mes[rg.integers(len(mes))],fn,u,d,rg.uniform(*sr),rg.uniform(0,6.28));k+=1
        if k>=n:break
def stones(fn,m,n,ur,dr,sr,seed=1,flat=.65,keep=lambda u,d:True):
    k_=('st',m.name)
    if k_ not in _T:
        ms=[]
        for k in range(5):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object
            for v in o.data.vertices:v.co*=.86+.30*noise.fractal(v.co*1.0+Vector((k*9,0,0)),1.1,2.1,5)+.16*noise.cell(v.co*1.7+Vector((k*5,1,2)));v.co.z*=flat
            o.data.materials.append(m);o.data.shade_smooth();ms.append(o.data);bpy.data.objects.remove(o)
        _T[k_]=ms
    rg=np.random.default_rng(seed);k=0
    for i in range(n*6):
        u=rg.uniform(*ur);d=dr[0]*(dr[1]/dr[0])**rg.random()
        if keep(u,d):s=sr[0]*(sr[1]/sr[0])**(rg.random()**2.2);put(_T[k_][rg.integers(5)],fn,u,d,s,rg.uniform(0,6.28),s*.12);k+=1
        if k>=n:break
def turf(fn,n,dr,h,c1,c2,seed=2,rad=.0026,patch=.44,keep=None,ur=(-.95,.95),lean=.3):
    rg=np.random.default_rng(seed);d=dr[0]*(dr[1]/dr[0])**(rg.random(n)**.8);u=rg.uniform(*ur,n);x,y=at(u,d);k=fbm(x*.45+seed,y*.45,4)>patch
    if keep:k&=keep(u,d)
    x,y,d=x[k],y[k],d[k];z=fn(x,y);m_=len(x);l=h*rg.uniform(.5,1.25,m_)*(.6+.5*fbm(x*.3,y*.3,3)*1.2);e=np.stack([.15+rg.normal(0,lean,m_),rg.normal(0,lean,m_)],1);t=np.linspace(0,1,5)[None,:,None];S=np.concatenate([np.stack([x,y],1)[:,None]+(e*l[:,None])[:,None]*t**2,(z[:,None,None]+l[:,None,None]*t*(1-.25*t))],2)
    H=bpy.data.hair_curves.new('grass');H.add_curves([5]*m_);H.position_data.foreach_set('vector',S.astype(np.float32).ravel());a=H.attributes.new('radius','FLOAT','POINT') if not H.attributes.get('radius') else H.attributes['radius'];rr=rad*np.maximum(1,d/5.5);a.data.foreach_set('value',(rr[:,None]*np.linspace(1,.25,5)[None]).astype(np.float32).ravel())
    m,tr,b=mat('gr',Roughness=.6);hi=N(tr,'ShaderNodeHairInfo');q=N(tr,'ShaderNodeMix',data_type='RGBA');q.inputs[6].default_value=(*c1,1);q.inputs[7].default_value=(*c2,1);tr.links.new(hi.outputs['Random'],q.inputs[0]);tr.links.new(q.outputs[2],b.inputs['Base Color']);H.materials.append(m);return link(bpy.data.objects.new('grass',H))
def flowers(fn,n,dr,cols,h=.16,seed=5,sz=.017,keep=lambda u,d:True):
    rg=np.random.default_rng(seed)
    for j,c in enumerate(cols):
        m,_,b=mat('fl',Roughness=.6);b.inputs['Base Color'].default_value=(*c,1);V=[];F=[];d=dr[0]*(dr[1]/dr[0])**rg.random(n);u=rg.uniform(-.9,.9,n);x,y=at(u,d);k=(fbm(x*.5+j*7,y*.5,3)>.47)&A([keep(a,b_) for a,b_ in zip(u,d)]);x,y,d=x[k],y[k],d[k];z=fn(x,y)
        for a,b_,c_,dd in zip(x,y,z,d):
            s=sz*max(1,dd/7)*rg.uniform(.7,1.2);p=A([a,b_,c_+h*rg.uniform(.6,1.2)]);t0=rg.uniform(0,6.28);i=len(V);V.append(p)
            for q in range(5):
                t=t0+q*1.2566;V.extend([p+s*A([math.cos(t-.35),math.sin(t-.35),.55]),p+s*1.25*A([math.cos(t),math.sin(t),.75]),p+s*A([math.cos(t+.35),math.sin(t+.35),.55])]);F.append((i,i+1+q*3,i+2+q*3,i+3+q*3))
        if V:mesh('fl',V,F,m,False)
def box(c,d,m,bev=.02,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,scale=d);o=bpy.context.object;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=(0,0,rz);o.data.materials.append(m)
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    return o
def house(x,y,z,w,dp,h,rz,ms,seed=1,lit=None,up=True):
    """a flat-roofed plastered house: door, deep windows, roof poles, parapet, outside stairs"""
    rg=random.Random(seed);m=rg.choice(ms);c,s=math.cos(rz),math.sin(rz);W=lambda a,b,q:(x+a*c-b*s,y+a*s+b*c,z+q);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)));wd=barkm()
    box(W(0,0,h/2-.3),(w,dp,h+.6),m,.06,rz);box(W(0,0,h+.10),(w+.14,dp+.14,.24),m,.07,rz);box(W(0,0,h+.26),(w-.35,dp-.35,.12),dk,0,rz)
    f=dp/2;dx=rg.uniform(-.25,.25)*w;box(W(dx,f,.95),(.95,.10,1.9),dk,0,rz);box(W(dx,f+.03,2.0),(1.35,.16,.18),wd,.02,rz)
    if rg.random()<.6:box(W(dx+.2,f+.04,.93),(.5,.08,1.84),wd,.01,rz)
    for a in(-.33,.33):
        for q in((1.7,) if h<3.6 else (1.7,h-1.0)):
            if abs(a*w-dx)>.8 or q>2.4:box(W(a*w,f,q),(.52,.10,.72),lit if lit and rg.random()<.5 else dk,0,rz);box(W(a*w,f+.03,q+.42),(.74,.14,.12),wd,.01,rz);box(W(a*w,f+.04,q-.40),(.72,.16,.08),m,.02,rz)
    for i in range(int(w/.7)):p=W(-w/2+.4+i*.7,f+.08,h-.22);q=W(-w/2+.4+i*.7,f+.32,h-.22);rod(p,q,.055,wd,n=7)
    if up and rg.random()<.6:a=rg.choice((-1,1));box(W(a*w*.22,-dp*.1,h+1.1),(w*.5,dp*.6,2.2),m,.06,rz);box(W(a*w*.22,-dp*.1,h+2.25),(w*.5+.12,dp*.6+.12,.2),m,.06,rz);box(W(a*w*.22,dp*.2,h+1.15),(.5,.08,.7),lit or dk,0,rz)
    if rg.random()<.5:
        a=rg.choice((-1,1))
        for i in range(int(h/.28)):box(W(a*(w/2+.45),f-.2-i*.30,i*.14),(.9,.32,.28*(i+1) if 0 else .28*(i+1)),m,.02,rz)
def pot(x,y,z,s=1.,m=None):
    m=m or _T.setdefault('pot',M_('potc',(.42,.19,.09),2));P=[(0,.13),(.05,.17),(.22,.24),(.36,.22),(.48,.12),(.54,.10),(.58,.13)];V=[];F=[];n=20
    for h,r in P:
        for k in range(n):t=k/n*6.283;V.append((x+s*r*math.cos(t),y+s*r*math.sin(t),z+s*h))
    for i in range(len(P)-1):
        for k in range(n):F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    o=mesh('pot',V,F,m);q=o.modifiers.new('s','SUBSURF');q.render_levels=1;return o
def column(x,y,z,h,r,m,gold=None):
    P=[(0,1.5),(.10,1.5),(.14,1.25),(.22,1.3),(.28,1.05),(h*.45,1.02),(h-.62,.86),(h-.56,1.0),(h-.50,.9),(h-.15,1.5),(h,1.6)];V=[];F=[];n=28
    for q,k in P:
        for j in range(n):t=j/n*6.283;rr=r*k*(1-.035*(j%2)*(1 if .3<q<h-.6 else 0));V.append((x+rr*math.cos(t),y+rr*math.sin(t),z+q))
    for i in range(len(P)-1):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=mesh('col',V,F,m)
    if gold:
        for q in(.28,h-.55):bpy.ops.mesh.primitive_torus_add(major_radius=r*1.02,minor_radius=.035,location=(x,y,z+q));bpy.context.object.data.materials.append(gold)
    box((x,y,z+h+.09),(r*3.5,r*3.5,.20),m,.03);return o
def pave(z,m,x0,x1,d0,d1,s=.9,seed=1):
    rg=random.Random(seed);V=[];F=[];d=d0
    while d<d1:
        x=x0+rg.uniform(-.5,0)
        while x<x1:
            w=s*rg.uniform(.8,1.5);h=z+rg.uniform(-.012,.012);g=.018;i=len(V);a,b,c,e=x+g,x+w-g,-d-g,-d-s+g;V+=[(a,c,h),(b,c,h),(b,e,h),(a,e,h),(a-g*.7,c+g*.7,h-.05),(b+g*.7,c+g*.7,h-.05),(b+g*.7,e-g*.7,h-.05),(a-g*.7,e-g*.7,h-.05)];F+=[(i,i+3,i+2,i+1),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7)];x+=w
        d+=s
    return mesh('pave',V,F,m,False)
def tentm(x,y,z,s,rz,m,seed=1):
    rg=np.random.default_rng(seed);nx,ny=26,14;V=[];L,W,H=3.4*s,2.6*s,2.0*s;c,q=math.cos(rz),math.sin(rz)
    for j in range(ny+1):
        for i in range(nx+1):
            a=i/nx*2-1;b=j/ny*2-1;po=.5+.5*math.cos(a*math.pi*2.);h=H*(1-abs(b)**.85)*(.80+.20*po)*(1-.16*a*a)+.12;X,Y=a*L*(1-.05*abs(b)),b*W;V.append((x+X*c-Y*q,y+X*q+Y*c,z+h+rg.normal(0,.008)))
    F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];o=mesh('tent',V,F,m);k=o.modifiers.new('t','SOLIDIFY');k.thickness=.04
    for a in(-.96,0,.96):rod((x+a*L*c,y+a*L*q,z),(x+a*L*c,y+a*L*q,z+H*.97),.045,barkm(),n=7)
    for a in(-1,1):
        for b in(-1,1):p=(x+a*L*c-b*W*q,y+a*L*q+b*W*c,z+.12);rod(p,(x+a*L*1.35*c-b*W*1.35*q,y+a*L*1.35*q+b*W*1.35*c,z),.012,barkm(),n=5)
    return o
ROCK=((.12,.095,.075),(.37,.30,.23));LIME=((.24,.20,.155),(.56,.48,.38));RED=((.17,.08,.05),(.44,.25,.16))
def cliff(pts,m,h,seed=1,th=2.5):
    """a rock face along points (u,d)"""
    P=[at(u,d) for u,d in pts];nv,nw=150,260;s=np.linspace(0,1,nw);k=np.linspace(0,1,len(P));X=np.interp(s,k,[p[0] for p in P]);Y=np.interp(s,k,[p[1] for p in P]);v=np.linspace(0,1,nv);S,VV=np.meshgrid(s*len(P)*9,v*h);tx,ty=np.gradient(X),np.gradient(Y);l=np.hypot(tx,ty);nx_,ny_=-ty/l,tx/l;sg=np.sign(ny_.mean()) or 1;D=th*(fbm(S*.35+seed,VV*.28,6,ridge=True)-.5)+.5*(fbm(S*1.6,VV*1.2+seed,6)-.5)+.35*np.floor(fbm(S*.12+seed,VV*.55,4)*7)/3-(VV/h)**2*th*.6;tp=1-.35*fbm(S*.3+seed*3,S*0,4)
    Q=np.stack([X[None]+nx_[None]*sg*D,Y[None]+ny_[None]*sg*D,VV*tp-.4],-1).reshape(-1,3);i=np.arange(nv-1)[:,None]*nw+np.arange(nw-1)[None];F=np.stack([i,i+1,i+nw+1,i+nw],-1).reshape(-1,4);return mesh('cliff',Q.tolist(),F.tolist(),m)
def add(*fs):return lambda x,y:sum(f(x,y) for f in fs)
def shell(w,d0,h,m,fl,ce=None,win=None):
    """a room: back wall at d0, side walls, floor, beams; win = (u,v,width,height) hole left open to the sky"""
    x=w/2;V=[];bw=box((0,-d0-.15,h/2),(w+1.6,.3,h),m,0)
    if win:
        wu,wv,ww,wh=win;cx=-wu*d0/F_;cz=HC+wv*d0/F_;c=box((cx,-d0-.4,cz),(ww,3,wh),m,0);bpy.ops.mesh.primitive_cylinder_add(radius=ww/2,depth=3,location=(cx,-d0-.4,cz+wh/2),rotation=(math.pi/2,0,0),vertices=40);c2=bpy.context.object
        for q in(c,c2):k=bw.modifiers.new('k','BOOLEAN');k.operation='DIFFERENCE';k.object=q;k.solver='EXACT';q.hide_render=True;q.display_type='WIRE'
        box((cx,-d0+.05,cz-wh/2-.06),(ww+.35,.35,.12),m,.03)
    for s in(-1,1):box((s*(x+.4),-d0/2,h/2),(.8,d0+4,h),m,0)
    if ce:box((0,-d0/2,h+.15),(w+2,d0+4,.3),ce,0)
def lamp(x,y,z,e=9,c=(0,1,0)):glow((x,y,z),e,c,.05)

class Boxes:
    """thousands of blocks joined into one mesh per material: whole cities, quickly"""
    def __init__(s):s.P={}
    def add(s,c,d,m,rz=0.,top=None):
        x,y,z=d[0]/2,d[1]/2,d[2]/2;t=top or 1.;q=A([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*t,-y*t,z),(x*t,-y*t,z),(x*t,y*t,z),(-x*t,y*t,z)]);k,w=math.cos(rz),math.sin(rz);q=np.stack([q[:,0]*k-q[:,1]*w,q[:,0]*w+q[:,1]*k,q[:,2]],1)+A(c);s.P.setdefault(m.name,(m,[]))[1].append(q)
    def done(s):
        for m,L in s.P.values():
            V=np.concatenate(L);n=len(L);f=A([(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);F=(np.arange(n)[:,None,None]*8+f[None]).reshape(-1,4);mesh('blocks',V.tolist(),F.tolist(),m,False)
def town(B,f,n,ur,dr,ms,seed=1,hh=(3.5,8),ww=(5,10),keep=None,roof=None,win=True,tall=.12):
    rg=np.random.default_rng(seed);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)));P=[];k=0
    for i in range(n*8):
        u=rg.uniform(*ur);d=rg.uniform(*dr);x,y=at(u,d)
        if keep and not keep(x,d):continue
        if any((x-a)**2+(y-b)**2<r*r for a,b,r in P[-160:]):continue
        w,p,h=rg.uniform(*ww),rg.uniform(*ww)*.85,rg.uniform(*hh)*(1.7 if rg.random()<tall else 1);P.append((x,y,max(w,p)*.62));z=float(f(A([x]),A([y]))[0]);r=rg.normal(0,.16);m=ms[rg.integers(len(ms))];c,s=math.cos(r),math.sin(r);B.add((x,y,z+h/2-3),(w,p,h+6),m,r)
        if roof and rg.random()<.8:B.add((x,y,z+h+.7),(w+.8,p+.8,1.5),roof,r,.25)
        else:B.add((x,y,z+h+.25),(w+.3,p+.3,.5),m,r);B.add((x,y,z+h+.51),(w-.7,p-.7,.05),dk if 0 else m,r)
        if rg.random()<.45:B.add((x+w*.2*c,y+w*.2*s,z+h+1.4),(w*.45,p*.5,2.8),m,r)
        if win:
            for a in np.linspace(-.36,.36,max(2,int(w/2.4))):
                for q in np.arange(1.7,h-.8,2.9):
                    if rg.random()<.75:B.add((x+a*w*c-p/2*s,y+a*w*s+p/2*c,z+q),(.75,.18,1.2),dk,r)
        k+=1
        if k>=n:break
def wall(B,f,pts,h,th,m,tw=22,seed=1,crn=1.6):
    """a city wall along points, with towers and battlements, following the ground"""
    P=A([at(u,d) for u,d in pts]);sg=np.linalg.norm(np.diff(P,axis=0),axis=1);t=0;nx=0
    for i,L in enumerate(sg):
        d=(P[i+1]-P[i])/L;r=math.atan2(d[1],d[0]);n=max(1,int(L/3))
        for k in range(n):
            c=P[i]+d*(k+.5)*L/n;z=float(f(A([c[0]]),A([c[1]]))[0]);B.add((c[0],c[1],z+h/2-3),(L/n+.05,th,h+6),m,r)
            for q in(-.25,.25):e=c+d*q*L/n;B.add((e[0]-math.sin(r)*th*.4*1,e[1]+math.cos(r)*th*.4,z+h+crn*.4),(L/n*.27,.7,crn),m,r)
            nx-=L/n
            if nx<=0:
                nx=tw;B.add((c[0],c[1],z+h*.62-3),(th*2.3,th*2.3,h*1.24+6),m,r)
                for a in(-1,1):
                    for b in(-1,0,1):B.add((c[0]+b*th*.95,c[1]+a*th*1.0,z+h*1.24+.6),(th*.42,th*.42,1.4),m,0)
def pillars(x0,x1,y,z,h,r,n,m,cap=None):
    for i in range(n):column(x0+(x1-x0)*i/max(1,n-1),y,z,h,r,m,cap)
