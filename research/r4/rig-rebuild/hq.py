"""hq.py: the better figure. Same rigged bodies, but sewn cloth that falls and blows, fine clumped hair, detailed skin, human proportions."""
import sys;sys.path[:0]=[str(__import__('pathlib').Path(__file__).resolve().parent)]
from act3 import *
import act3,hum,actor
actor.HS=(1.07,1.035,1.04)
def old(w,sex='male'):
    """what age does to a face: the old head minus the young one"""
    a=f'macrodetails/caucasian-{sex}-old';b=f'macrodetails/caucasian-{sex}-young';o={}
    for n,s in((a,1),(b,-1)):
        i,x=delta(n)
        for k,v in zip(i,x):o[k]=o.get(k,0)+s*v
    k=np.array(sorted(o));actor._D['old_']=(k,np.array([o[j] for j in k],np.float32));return {'old_':w}
def N_(t,ty,i=None,**k):
    x=t.nodes.new(ty)
    for a,v in k.items():setattr(x,a,v)
    for a,v in (i or {}).items():x.inputs[a].default_value=v
    return x
def skin2(c,age=.2,wet=0):
    m=bpy.data.materials.new('SKIN');m.use_nodes=True;m['rv']=1;t=m.node_tree;L=t.links.new;b=actor._pr2(m);P=N_(t,'ShaderNodeTexCoord').outputs['Object']
    def nz(s,d=8,r=.6):n=N_(t,'ShaderNodeTexNoise',{'Scale':s,'Detail':d,'Roughness':r});L(P,n.inputs[0]);return n.outputs[0]
    def rg(x,a,b_,c_=0.,d=1.):q=N_(t,'ShaderNodeMapRange',{1:a,2:b_,3:c_,4:d});L(x,q.inputs[0]);return q.outputs[0]
    def mx(f,a,b_):
        q=N_(t,'ShaderNodeMix',data_type='RGBA');L(f,q.inputs[0])
        for i,v in((6,a),(7,b_)):
            if hasattr(v,'node'):L(v,q.inputs[i])
            else:q.inputs[i].default_value=(*v,1)
        return q.outputs[2]
    at=lambda n:N_(t,'ShaderNodeAttribute',attribute_name=n).outputs['Fac'];k=lambda *q:tuple(x*y for x,y in zip(c,q))
    col=mx(rg(nz(11,9,.65),.36,.66),k(.80,.74,.70),k(1.10,1.08,1.05));col=mx(rg(nz(48,6,.7),.50,.74,0,.55),col,k(.86,.66,.58));col=mx(rg(nz(210,3,.6),.58,.78,0,.40),col,k(.55,.45,.40))
    col=mx(rg(at('blush'),0,1,0,.75),col,k(1.12,.70,.62));col=mx(rg(at('lips'),0,1,0,.85),col,k(.82,.50,.48));col=mx(rg(at('beardsh'),0,1,0,.9),col,k(.42,.36,.33));col=mx(rg(at('lid'),0,1,0,.60),col,k(.60,.48,.44));L(col,b.inputs['Base Color'])
    v=N_(t,'ShaderNodeTexVoronoi',{'Scale':620.});L(P,v.inputs[0]);por=rg(v.outputs[0],0,.55);L(rg(nz(60,5),.3,.7,.40-.18*wet,.60-.2*wet),b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.45
    b.inputs['Subsurface Weight'].default_value=.30;b.inputs['Subsurface Radius'].default_value=(.0105,.0036,.0018);b.inputs['Subsurface Scale'].default_value=1
    def bump(h,s,d,n=None):
        q=N_(t,'ShaderNodeBump',{'Strength':s,'Distance':d});L(h,q.inputs['Height'])
        if n:L(n,q.inputs['Normal'])
        return q.outputs[0]
    mp=N_(t,'ShaderNodeMapping',{'Scale':(1,1,3.4)});L(P,mp.inputs[0]);wr=N_(t,'ShaderNodeTexNoise',{'Scale':52.,'Detail':5,'Roughness':.55});L(mp.outputs[0],wr.inputs[0]);L(bump(por,.35,.0007,bump(nz(150,5),.30,.0014,bump(wr.outputs[0],.06+.22*age,.0022))),b.inputs['Normal']);return m
def linen(name,c,weave=1500.,dirt=.35,wet=0):
    """woven cloth: threads, slubs, wear, and a little light through it"""
    m=bpy.data.materials.new(name);m.use_nodes=True;m['rv']=1;t=m.node_tree;L=t.links.new;b=actor._pr2(m);uv=N_(t,'ShaderNodeAttribute',attribute_name='flat');P=uv.outputs['Vector']
    def nz(s,d=6,r=.6,sc=None):
        n=N_(t,'ShaderNodeTexNoise',{'Scale':s,'Detail':d,'Roughness':r})
        if sc:q=N_(t,'ShaderNodeMapping',{'Scale':sc});L(P,q.inputs[0]);L(q.outputs[0],n.inputs[0])
        else:L(P,n.inputs[0])
        return n.outputs[0]
    def rg(x,a,b_,c_=0.,d=1.):q=N_(t,'ShaderNodeMapRange',{1:a,2:b_,3:c_,4:d});L(x,q.inputs[0]);return q.outputs[0]
    def mx(f,a,b_):
        q=N_(t,'ShaderNodeMix',data_type='RGBA');L(f,q.inputs[0])
        for i,v in((6,a),(7,b_)):
            if hasattr(v,'node'):L(v,q.inputs[i])
            else:q.inputs[i].default_value=(*v,1)
        return q.outputs[2]
    k=lambda s:tuple(min(.92,x*s) for x in c);th=nz(1.,3,.6,(260,14,1));tv=nz(1.,3,.6,(14,260,1));col=mx(rg(nz(4.5,7,.65),.35,.68),k(.78),k(1.06));col=mx(rg(th,.45,.72,0,.35),col,k(.70));col=mx(rg(tv,.45,.72,0,.30),col,k(1.16))
    g=N_(t,'ShaderNodeSeparateXYZ');L(P,g.inputs[0]);dz=N_(t,'ShaderNodeMath',{1:-.25},operation='MULTIPLY_ADD');L(nz(9,6),dz.inputs[0]);L(g.outputs[1],dz.inputs[2]);col=mx(rg(dz.outputs[0],.22,-.10,0,dirt+wet*.4),col,tuple(x*y for x,y in zip(c,(.42,.36,.30))));L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.90;b.inputs['Specular IOR Level'].default_value=.15;b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.5
    h=N_(t,'ShaderNodeMath',operation='ADD');L(th,h.inputs[0]);L(tv,h.inputs[1]);w=N_(t,'ShaderNodeBump',{'Strength':.30,'Distance':.0012});L(h.outputs[0],w.inputs['Height']);cr=N_(t,'ShaderNodeBump',{'Strength':.35,'Distance':.010});L(nz(16,5,.55),cr.inputs['Height']);L(cr.outputs[0],w.inputs['Normal']);L(w.outputs[0],b.inputs['Normal']);return m
def hairs(a,L,n,col,part=0.,wave=1.,rad=.00016,seed=1,clump=420,wet=0,wind=(0,0),back=1.):
    """fine strands gathered in locks, swept off the face from a parting"""
    H=a.head;P=a.V-H;ax=np.abs(P[:,0]);NN=a.NN;rg=np.random.default_rng(seed);hl=.066+.012*np.cos(ax/.03)-.10*np.clip(ax-.045,0,1)
    mk=((P[:,2]>hl)&(P[:,1]<.02))|((P[:,1]>=.02)&(P[:,2]>-.060)&(ax<.2))|((ax>.060)&(P[:,2]>.004)&(P[:,1]>-.022)&(P[:,1]<.03));mk&=P[:,2]>-.07
    if a.base in('head','lady'):mk&=(P[:,2]<(.060 if a.base=='head' else .058))&(P[:,1]<.045)&(ax>(.052 if a.base=='head' else .046));n=n//3
    p,q=scat(a.V,a.T,NN,n,rg,mk);n=len(p);C=rg.choice(n,clump,replace=False);from scipy.spatial import cKDTree as KD;_,ci=KD(p[C]).query(p);K=22
    def flow(p,q,cl,ph,ll,wv):
        s_=np.sign(p[:,0]-H[0]-part*.02+1e-6);f=np.clip((-(p-H)[:,1]+.035)/.09,0,1)[:,None];d=np.stack([s_*.95,.55+0*s_,.12+0*s_],1)*f+(1-f)*np.stack([s_*.30,.35+0*s_,-.55+0*s_],1);d=d-q*(d*q).sum(1)[:,None]+q*.55;x=p-q*.0015;W=[x.copy()];kc=H+np.array([0,.050,.026])
        for k in range(1,K):
            t=k/K;d/=np.linalg.norm(d,axis=1,keepdims=True);d=d*.80+np.array([wind[0]*t,.10*back*(1-t)+wind[1]*t,-1.])*.20+cl*.05;w=wv*(.10+.38*t)*np.stack([np.sin(ph+t*9.5),np.cos(ph*1.3+t*9.5),.2*np.sin(ph+t*7)],1);x=x+(d+w)*(ll/K)[:,None];y=x-kc;E=np.array([.0855,.108,.112]);rr=np.linalg.norm(y/E,axis=1);x=np.where((rr<1)[:,None],kc+y/np.maximum(rr,1e-3)[:,None],x);y=x-H
            fr=(y[:,1]<.030)&(np.abs(y[:,0])<.082)&(y[:,2]<.056)&(y[:,2]>-.20);sg=np.sign(y[fr,0]-part*.02);x[fr,0]+=(sg*.084-y[fr,0])*.35;x[fr,1]+=(.036-y[fr,1])*.45;lo=y[:,2]<-.115;x[lo,0]-=(np.sign(y[lo,0])*np.maximum(np.abs(y[lo,0])-.105,0))*.5;x[lo,1]+=np.where(y[lo,1]>.02,np.maximum(.085-y[lo,1],0)*.10,0);W.append(x.copy())
        return np.stack(W,1)
    nv=lambda p,s:np.array([mns.noise_vector(Vector(v)*s)[:] for v in p]);cg=nv(p[C],30);ph=np.arctan2(cg[:,1],cg[:,0])*2+cg[:,2]*3;lg=L*rg.uniform(.72,1.08,clump);G=flow(p[C],q[C],cg,ph,lg,wave)
    S=flow(p,q,cg[ci]*.8,ph[ci]+rg.normal(0,.25,n),lg[ci]*rg.uniform(.85,1.06,n),wave);t=np.linspace(0,1,K)[None,:,None];free=(rg.random(n)<.10)[:,None,None];w=np.clip(t*1.6,0,1)**1.2*(.80+.15*wet)*np.where(free,.25,1);off=rg.normal(0,.0032*(1-.5*wet),(n,1,3))*(1-.45*t);S=S*(1-w)+(G[ci]+off)*w;S+=np.cumsum(rg.normal(0,.00045,(n,K,3)),1)*np.where(free,2.6,.7);a.fix(strands('hairs',S,rad,strandmat(col,.30 if not wet else .16),.45),'head')
def beard2(a,L,n,col,rad=.00014,seed=2,grey=0.,wave=.6,clump=260,full=1.):
    H=a.head;P=a.V-H;ax=np.abs(P[:,0]);NN=a.NN;rg=np.random.default_rng(seed);mz,my,ch=a.mz,a.my,a.chin
    mo=(P[:,2]<mz+.0190)&(P[:,2]>mz+.0055)&(ax<.034)&(P[:,1]<my+.03);jl=(P[:,2]<mz-.0135)&(P[:,2]>ch-.020)&(P[:,1]<.050)&(NN[:,2]<.6);sd=(ax>.042)&(P[:,2]<mz+.022-np.clip((.075-ax),0,.05)*.6+np.clip(P[:,1],0,.06)*1.1)&(P[:,2]>ch-.01)&(P[:,1]<.050)&(P[:,1]>-.05);li=(np.abs(P[:,2]-mz)<.0085)&(ax<.027);link=(ax>.0265)&(ax<.050)&(np.abs(P[:,2]-mz+.002)<.017)&(P[:,1]<0);M2=(jl|sd|link)&~li;M1=mo&~li
    bw=((M1|M2)*1.).astype(np.float32);Eg=np.concatenate([a.T[:,[0,1]],a.T[:,[1,2]],a.T[:,[2,0]]]);Eg=np.concatenate([Eg,Eg[:,::-1]]);dg_=np.bincount(Eg[:,0],minlength=a.n).clip(1)
    for _ in range(5):bw=.4*bw+.6*np.bincount(Eg[:,0],bw[Eg[:,1]],minlength=a.n)/dg_
    a.at_('beardsh',bw*.55)
    from scipy.spatial import cKDTree as KD
    for mk,l,nn in((M2,L,n),(M1,min(.0135,L*.7),n//4)):
        p,q=scat(a.V,a.T,NN,nn,rg,mk);m=len(p);y=p-H;K=12;C=rg.choice(m,min(clump,m//4),replace=False);_,ci=KD(p[C]).query(p);cv=np.array([mns.noise_vector(Vector(v)*60)[:] for v in p[C]])
        front=np.clip((-y[:,1]-.02)/.05,0,1);ll=l*rg.uniform(.55,1.08,m)*(.45+.75*front)
        if mk is M2:ll*=np.where((np.abs(y[:,0])>.0245)&(np.abs(y[:,2]-mz)<.020),.5,1);d=q*.55+np.array([0,-.05,-.75])
        else:d=q*.75+np.stack([np.sign(y[:,0])*(.35+9*np.abs(y[:,0])),0*front-.10,0*front-.62],1)
        x=p-q*.001;W=[x.copy()];ph=cv[ci][:,0]*7
        for k in range(1,K):
            d/=np.linalg.norm(d,axis=1,keepdims=True);d=d*.78+np.array([0,-.02,-1.])*.22+cv[ci]*.12+rg.normal(0,.05,(m,3));w_=wave*.30*np.stack([np.sin(ph+k*.8),np.cos(ph+k*.8)*.6,0*ph],1)*k/K;x=x+(d+w_)*(ll/K)[:,None]
            if mk is M1:x[:,1]=np.maximum(x[:,1],p[:,1]-.0045)
            W.append(x.copy())
        S=np.stack(W,1);G=S[C][ci];t=np.linspace(0,1,K)[None,:,None];S=S+(G-S)*(t**1.3*.42)
        z=rg.random(m)<grey
        for u,c_ in((~z,col),(z,(.42,.40,.37))):
            if u.sum()>5:a.fix(strands('beard',S[u],rad,strandmat(c_,.36),.4),'head')
def make(base,face,skin,age,sc,seed,old_=0.,wet=0):
    f={'E:height2-incr':0.,**(old(old_) if old_ else {}),**face};a=Actor(base,f,None,None,brow=None,skin=skin,cols={},sc=sc,age=age,seed=seed);B=a.O['body'];me=B.data;a.NN=np.empty(a.n*3,np.float32);me.vertices.foreach_get('normal',a.NN);a.NN=a.NN.reshape(-1,3);T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);a.T=T.reshape(-1,3)
    a.at_=lambda n,v:me.attributes[n].data.foreach_set('value',v.astype(np.float32));me.materials.clear();me.materials.append(skin2(SKIN[skin],age,wet))
    for k,o in a.O.items():
        if k not in('body','eyeL','eyeR'):o.hide_render=True;o.hide_viewport=True
    for x in B.modifiers:
        if x.type=='SUBSURF':x.levels=1;x.render_levels=2
    return a
from mathutils.bvhtree import BVHTree as BVH_
def brows(a,col,n=400,seed=3,thick=1.):
    rg=np.random.default_rng(seed);H=a.head;P=a.V-H;NN=a.NN;ax=np.abs(P[:,0])
    for sd,q in((1,'L'),(-1,'R')):
        e=a.eyes[q]-H;u=rg.random(n);bx=e[0]+sd*(-.0195+.0405*u);bz=e[2]+.0150+.0068*np.sin(u*2.3+.1)-.0035*u+rg.normal(0,.0016*thick,n)*(1.15-.85*u);I=np.where((NN[:,1]<-.2)&(P[:,2]>.004)&(P[:,2]<.05)&(ax<.07))[0];F=a.V[I]-H;bv=BVH_.FromPolygons([Vector(v) for v in a.V],a.T.tolist());hy=[(lambda r:r[0].y if r[0] else H[1]-.09)(bv.ray_cast(Vector((H[0]+x,H[1]-.4,H[2]+z)),Vector((0,1,0)))) for x,z in zip(bx,bz)];p=np.stack([bx+H[0],np.array(hy)-.0004,bz+H[2]],1);d=np.stack([sd*np.full(n,.85),np.full(n,-.12),.75-1.25*u+rg.normal(0,.18,n)],1);d/=np.linalg.norm(d,axis=1,keepdims=True);l=rg.uniform(.0045,.0080,n)*(1-.35*u);a.fix(strands('brow',np.stack([p+d*(l*k/3)[:,None] for k in range(4)],1),.00013,strandmat(col,.45)),'head')
        w=np.linspace(-1.05,1.05,60);c=a.eyes[q];p=np.stack([c[0]+np.sin(w)*a.er*1.03,c[1]-np.cos(w)*a.er*1.03,c[2]+.0042*np.cos(w)+.0006],1);d=np.stack([np.sin(w)*.6,-np.cos(w),0*w+.4],1);a.fix(strands('lash',np.stack([p+d*.0021*k for k in range(4)],1),.00016,strandmat((.010,.007,.006),.4)),'head')
def mouth(a):
    H=a.head;c=Vector((H[0],H[1]+a.my+.0290,H[2]+a.mz-.0012));tm=mat('teeth',(.62,.56,.46),.25);tm['rv']=1;gm=mat('gum',(.20,.055,.045),.35);gm['rv']=1;V=[];F=[];n=57
    for k in range(n):
        g=(k/(n-1)-.5)*2.5;e=abs((k%4)/4-.5)*2;r=.0232-.0007*e**3
        for z,o in((.0085,-.0012),(.004,0),(-.0002+.0006*e**4,-.0004),(-.0004+.0006*e**4,-.0030)):V.append(c+Vector((math.sin(g)*(r+o),-math.cos(g)*(r+o)*1.05,z)))
    for k in range(n-1):
        for j in range(3):F.append((k*4+j,k*4+j+1,k*4+j+5,k*4+j+4))
    a.fix(obj('teeth',V,F,tm),'head');a.fix(ell('tong',c+Vector((0,-.004,-.0125)),(.0145,.018,.0055),gm,None,3),'head')
def curl(a,q,deg,spread=0):
    """close a hand a little, the way a hand rests"""
    B=a.r.pose.bones;bpy.context.view_layer.update();w=B['wrist.'+q].head;k=[B[f'finger{i}-1.{q}'].head for i in range(2,6)];ax=(k[0]-k[3]).normalized();n=ax.cross((k[1]-w).normalized());th=B['finger1-3.'+q].tail-(w+k[1])/2;ax=-ax if th.dot(n)<0 else ax
    for i in range(2,6):
        for j in range(1,4):
            pb=B[f'finger{i}-{j}.{q}'];bpy.context.view_layer.update();h=pb.head.copy();g=deg*(1+.16*(i-2))*(.75 if j==1 else 1.);pb.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(g),4,ax)@Matrix.Translation(-h)@pb.matrix
    bpy.context.view_layer.update()
def dress(a,poses,colour,mantle=None,wind=(3,2),n=8,step=3,c=.0125,END0=62,hem=.05,belt=(.09,.05,.03),sleeve=.94,wet=0,dirt=.3,sway=.5,rec=None,tmat=None):
    """sew a tunic (and a mantle) in a T-pose, move into the pose while the cloth falls, then let the wind work. poses(t) sets the bones; returns set_frame(i)"""
    t0=time_.time();S=bpy.context.scene;S.render.fps=24;B=a.O['body'];r=a.r;PB=r.pose.bones;W=r.matrix_world;v3=lambda b,e='head':(r.matrix_world@getattr(PB[b],e)).copy();R0=a.root.matrix_world.copy();yaw=getattr(a,"P",(0,0,0))
    def key(f):
        for p in PB:p.keyframe_insert('rotation_quaternion',frame=f);p.keyframe_insert('location',frame=f)
    x0,y0,yw=getattr(a,'P',(0,0,0));dz=0 if rec else a.dz
    if rec:yw=0;Rm=[m.to_3x3().normalized() for m,_ in rec];Rz=[m.translation.copy() for m,_ in rec]
    HV=[]
    for o in bpy.data.objects:
        if o not in list(a.O.values())+[a.r,a.root] and not o.hide_viewport:HV.append(o);o.hide_viewport=True
    a.zero();a.at(0,0,0,dz)
    for q,z in(('L',1),('R',-1)):
        for b1,b2 in(('upperarm01.','lowerarm01.'),('lowerarm01.','wrist.'),('wrist.','finger3-1.')):
            pb=PB[b1+q];bpy.context.view_layer.update();h=pb.head.copy();d=PB[b2+q].head-h;pb.matrix=Matrix.Translation(h)@d.rotation_difference(Vector((z,0,-.02))).to_matrix().to_4x4()@Matrix.Translation(-h)@pb.matrix;bpy.context.view_layer.update()
    key(1);key(12);sh=v3('upperarm01.L');wr=v3('wrist.L');nk=v3('neck01');fl=min(v3('foot.L','tail').z,v3('foot.R','tail').z)
    for x in B.modifiers:
        if x.type=='SUBSURF':x.show_viewport=False
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ev=B.evaluated_get(dg);bme=ev.to_mesh();bme.transform(B.matrix_world);bv=BVHTree.FromPolygons([v.co[:] for v in bme.vertices],[p.vertices[:] for p in bme.polygons]);BP=np.array([v.co[:] for v in bme.vertices]);ev.to_mesh_clear()
    yb=float(nk.y)+.012;xs=np.linspace(0,wr.x,60);tp=[]
    for x in xs:
        z=[h[0].z for y_ in(-.03,-.01,.01,.03) for h in[bv.ray_cast(Vector((max(x,.088),yb+y_,nk.z+.065)),Vector((0,0,-1)))] if h[0]];tp.append(max(z) if z else sh.z+.05)
    tp=np.array(tp)+.010+.045*np.clip((xs-sh.x)/.12,0,1);TOP=lambda x:float(np.interp(abs(x),xs,tp));top=TOP(.088);print('top',round(top,3),'neck',round(nk.z,3))
    Wd=sh.x+.085;sl=sh.x+(wr.x-sh.x)*sleeve;hz=fl+hem;neck=.074;nx=int(max(sl,Wd+.16)/c)+2;z0,z1=int(hz/c),int((top+.03)/c)+1
    def ins(x,z,s):
        q=abs(x)
        if z<hz or z>TOP(x) or(q<neck and z>top-(.055 if s==0 else .006)*(1-(q/neck)**2)**.5-.002):return False
        return q<=Wd+.13*max(0,(sh.z-.12-z)/sh.z) or(q<=sl and z>=sh.z-.135-.05*max(0,(q-Wd)/max(.05,sl-Wd)))
    from scipy.ndimage import distance_transform_edt as edt
    V=[];F=[];mp={};G=[]
    for s in(0,1):
        A=np.array([[ins(i*c,k*c,s) for k in range(z0-1,z1+2)] for i in range(-nx,nx+1)]);A3=np.array([[ins(max(-sl+2*c,min(sl-2*c,i*c)),max(hz+2*c,min(k*c,top-.06) if abs(i*c)<neck+.02 else k*c),s) for k in range(z0-1,z1+2)] for i in range(-nx,nx+1)]);A3=np.concatenate([np.repeat(A3[:,:1],30,1),A3],1)
        D=edt(np.pad(A3,((30,30),(0,0)),'edge'))[30:-30,30:]*c-c
        G.append((A,D))
    dep=lambda x,z,e:sh.x/.175*(.150 if abs(x)<Wd else .085+.065*max(0,1-(abs(x)-Wd)/.12))*math.sqrt(max(0,1-(1-min(max(e,0)/.115,1))**2))
    for s in(0,1):
        A,D=G[s]
        for i in range(A.shape[0]):
            for k in range(A.shape[1]):
                if not A[i,k]:continue
                x=(i-nx)*c;z=(k+z0-1)*c;e=D[i,k];rim=e<=c*.35 and G[0][0][i,k] and G[1][0][i,k];key_=(i,k,2 if rim else s)
                if key_ not in mp:y=yb+(-1 if s==0 else 1)*(0 if rim else dep(x,z,e)+.004);mp[key_]=len(V);V.append((x,y,z))
        id_=lambda i,k:mp.get((i,k,2)) if mp.get((i,k,2)) is not None else mp.get((i,k,s))
        for i in range(A.shape[0]-1):
            for k in range(A.shape[1]-1):
                q=[(i,k),(i+1,k),(i+1,k+1),(i,k+1)];ok=[t for t in q if A[t]]
                if len(ok)>=3:
                    f=[id_(*t) for t in ok]
                    if len(set(f))>=3 and not all(mp.get((t[0],t[1],2)) is not None for t in ok):F.append(f if s==0 else f[::-1])
    gi={};[gi.setdefault(v,q) for q,v in mp.items()];from collections import Counter;ec=Counter(tuple(sorted((f[j],f[(j+1)%len(f)]))) for f in F for j in range(len(f)))
    for (p_,q_),n_ in ec.items():
        a_,b_=gi[p_],gi[q_]
        if n_!=1 or 1 in(a_[2],b_[2]) :continue
        bad=False
        for t in(a_,b_):
            x=(t[0]-nx)*c;z=(t[1]+z0-1)*c
            if z<hz+1.2*c or abs(x)>sl-1.2*c or(abs(x)<neck+.6*c and z>top-.075):bad=True
        if bad:continue
        w_=[mp.get((*t[:2],2),mp.get((*t[:2],1))) for t in(a_,b_)]
        if None in w_:continue
        f=[p_,q_,w_[1],w_[0]];f=[v for j,v in enumerate(f) if v not in f[:j]]
        if len(f)>=3:F.append(f)
    me=bpy.data.meshes.new('tun');me.from_pydata(V,[],F);ro=bpy.data.objects.new('tun',me);S.collection.objects.link(ro);me.attributes.new('flat','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array([(v[0]+(3 if v[1]>yb else 0),v[2]-hz,0) for v in V],np.float32).ravel());bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    for _ in range(4):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary and v.co.z<top-.03],factor=.4,use_axis_y=True)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for _ in range(9):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    for v in bm.verts:
        n_=bv.find_nearest(v.co)
        if n_[0] and (v.co-n_[0]).dot(n_[1])<.009:v.co=n_[0]+n_[1]*.010
    bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(tmat or linen('tunic',colour,dirt=dirt,wet=wet))
    pg=ro.vertex_groups.new(name='pin');kd=__import__('scipy.spatial',fromlist=['cKDTree']).cKDTree(BP);nm_=[g.name for g in B.vertex_groups]
    for v in me.vertices:
        q=abs(v.co.x);w=max(0,1-(TOP(q)-v.co.z)/.045)*(1 if q<sh.x-.03 else max(0,1-(q-sh.x+.03)/.05)) if q>neck*.75 else (max(0,1-abs(v.co.y-yb)/.09)*(v.co.y>yb))
        if w>.02:
            pg.add([v.index],min(1,w*1.4),'REPLACE');ac={}
            for d_,ib in zip(*kd.query(v.co[:],6)):
                for g in B.data.vertices[ib].groups:
                    if nm_[g.group] in r.data.bones:ac[nm_[g.group]]=ac.get(nm_[g.group],0)+g.weight/(d_+.01)
            tt=sum(ac.values())
            for n__,w_ in ac.items():(ro.vertex_groups.get(n__) or ro.vertex_groups.new(name=n__)).add([v.index],w_/tt,'REPLACE')
    bz=v3('spine05').z+.09;g=ro.vertex_groups.new(name='waist');sw={}
    for v in me.vertices:
        w=max(0,1-abs(v.co.z-bz)/.028)
        if w>0 and abs(v.co.x)<Wd+.08:g.add([v.index],w,'REPLACE')
    for x in list(B.modifiers):
        if x.type=='MASK':B.modifiers.remove(x)
    B.modifiers.new('k','COLLISION');B.collision.thickness_outer=.006;B.collision.cloth_friction=6;B.collision.damping=.5
    for x in B.modifiers:
        if x.type=='SUBSURF':x.show_viewport=False
    def cl(o,mass,bend,dist,q=6):
        m=o.modifiers.new('cloth','CLOTH');s=m.settings;s.quality=q;s.mass=mass;s.tension_stiffness=s.compression_stiffness=20;s.shear_stiffness=6;s.bending_stiffness=bend;s.air_damping=1.1;k=m.collision_settings;k.collision_quality=2;k.distance_min=dist;k.use_self_collision=False;m.point_cache.frame_end=END;return s
    END=END0+n*step+8;ro.parent=r;ro.matrix_world=Matrix.Identity(4);x=ro.modifiers.new('a','ARMATURE');x.object=r;s=cl(ro,.25,.12,.005);s.vertex_group_mass='pin';s.pin_stiffness=1;s.vertex_group_shrink='waist';s.shrink_min=0;s.shrink_max=.34;w=s.effector_weights;w.gravity=0;w.keyframe_insert('gravity',frame=1);w.keyframe_insert('gravity',frame=11);w.gravity=1;w.keyframe_insert('gravity',frame=16);obs=[ro]
    if mantle:
        c2=.017;mw,mh=1.20,(top-hz)*.93;V=[];F=[];pin=[];nx=int(mw/c2);nz=int(mh/c2);UV=[]
        for k in range(nz+1):
            for i in range(nx+1):
                u=i/nx*2-1;v=k/nz;th=u*1.42;o_=min(1,v*7);x=(.175+.085*o_)*math.sin(th);y=yb+(.070+.115*o_)*math.cos(th);z=TOP(x if abs(x)<sh.x else sh.x)+.024-v*mh;g_=1+.30*v;V.append((x*g_,yb+(y-yb)*g_+.01,z));UV.append((u*mw/2,(1-v)*mh,0))
                if k<=1:pin.append((len(V)-1,1.))
                elif k==2:pin.append((len(V)-1,.4))
                if k<nz and i<nx:q=k*(nx+1)+i;F.append((q,q+nx+1,q+nx+2,q+1))
        me=bpy.data.meshes.new('man');me.from_pydata(V,[],F);ma=bpy.data.objects.new('man',me);S.collection.objects.link(ma);me.attributes.new('flat','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(UV,np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(linen('mantle',mantle,dirt=dirt,wet=wet));g=ma.vertex_groups.new(name='pin');[g.add([i],w_,'REPLACE') for i,w_ in pin]
        ma.parent=r;ma.matrix_world=Matrix.Identity(4);x=ma.modifiers.new('a','ARMATURE');x.object=r;ma.vertex_groups.new(name='spine01').add(range(len(V)),1,'REPLACE');s=cl(ma,.32,.6,.008);s.vertex_group_mass='pin';s.pin_stiffness=1;obs.append(ma);ro.modifiers.new('k','COLLISION');ro.collision.thickness_outer=.007;ro.collision.cloth_friction=9
    for i in range(3):a.zero();a.at(0,0,0,dz);poses(0);key(36)
    for i in range(n+1):
        a.zero();a.at(0,0,0,dz);poses(i/n);key(END0+i*step)
    if rec:
        bpy.ops.mesh.primitive_plane_add(size=6);flo=bpy.context.object;flo.modifiers.new('k','COLLISION');flo.collision.thickness_outer=.012;flo.collision.cloth_friction=20;flo.hide_render=True;flo.rotation_mode='QUATERNION';flo.location=(0,0,-1.2);flo.keyframe_insert('location',frame=1);flo.keyframe_insert('location',frame=24);flo.keyframe_insert('rotation_quaternion',frame=24);Mi=(Matrix.Translation(Rz[0])@Rm[0].to_4x4()).inverted();flo.location=Mi@Vector((0,0,.004));flo.rotation_quaternion=Rm[0].transposed().to_quaternion();flo.keyframe_insert('location',frame=38);flo.keyframe_insert('rotation_quaternion',frame=38)
    # wind is a sideways pull that breathes; the figure's own turn is undone so the wind blows across the picture
    cy,sy=math.cos(-math.radians(yw)),math.sin(-math.radians(yw));wx,wy=wind;S.gravity=(0,0,0);S.keyframe_insert('gravity',frame=1);S.keyframe_insert('gravity',frame=12);S.gravity=(0,0,-9.81);S.keyframe_insert('gravity',frame=18);S.keyframe_insert('gravity',frame=26)
    for f in range(36,END+4,3):
        q=2*math.pi*(f-END0)/(n*step);k=1+sway*math.sin(q)+.3*sway*math.sin(2*q+1);S.gravity=((wx*cy-wy*sy)*k,(wx*sy+wy*cy)*k,-9.2+.3*wx*math.sin(q))
        if rec:S.gravity=Rm[min(n-1,max(0,(f-END0)//step))].transposed()@Vector((wx*k,wy*k,-9.2+.3*wx*math.sin(q)))
        S.keyframe_insert('gravity',frame=f)
    S.frame_start=1;S.frame_end=END;Q={}
    fr=[END0+i*step for i in range(n)]
    for f in range(1,fr[-1]+1):
        S.frame_set(f)
        if f in fr:
            dg=bpy.context.evaluated_depsgraph_get()
            for o in obs:e=o.evaluated_get(dg).data;v=np.empty(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',v);M=np.array((R_inv(a)@o.matrix_world));Q[(o.name,fr.index(f))]=(v.reshape(-1,3)@M[:3,:3].T+M[:3,3]).ravel()
        if f%20==0 or (DBG and f in DBG):
            e=ro.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;print('sim',f,round(time_.time()-t0),'ztop',round(max(v.co.z for v in e.vertices),3),'x',round(max(v.co.x for v in e.vertices),3),flush=True)
            if DBG:snap(f)
    if rec:bpy.data.objects.remove(flo)
    for o in HV:o.hide_viewport=False
    for x in list(B.modifiers):
        if x.type=='COLLISION':B.modifiers.remove(x)
    for x in B.modifiers:
        if x.type=='SUBSURF':x.show_viewport=True
    for o in obs:
        o.modifiers.clear();o.parent=a.root;o.matrix_parent_inverse=Matrix.Identity(4);o.matrix_basis=Matrix.Identity(4);bm=bmesh.new();bm.from_mesh(o.data);le=[e for e in bm.edges if not e.link_faces];bmesh.ops.delete(bm,geom=le,context='EDGES');bm.to_mesh(o.data);bm.free()
        if len(o.data.vertices)*3!=len(Q[(o.name,0)]):print('VERT MISMATCH',o.name)
        x=o.modifiers.new('t','SOLIDIFY');x.thickness=.0035;x.offset=1;x=o.modifiers.new('s','SUBSURF');x.levels=1;x.render_levels=1
    r.animation_data_clear();S.animation_data_clear() if S.animation_data else 0;S.gravity=(0,0,-9.81)
    # the skin under the cloth is not drawn, so it can never show through
    if 'under' not in B.vertex_groups:
        nm2=[g.name for g in B.vertex_groups];N3=a.bone('neck01');hid=[]
        for v in B.data.vertices:
            p=a.V[v.index];d={};[d.__setitem__(nm2[g.group],g.weight) for g in v.groups]
            if not d:continue
            t_=sum(d.values());c_=sum(w for k_,w in d.items() if k_.startswith(('spine','clavicle','shoulder','breast','pelvis','upperleg','root','upperarm01')))/t_
            if c_>.55 and p[2]<N3.z+.02 and not(abs(p[0])<.083 and p[2]>N3.z-.10) and not(math.hypot(p[0],p[1]-N3.y-.01)<.118 and p[2]>N3.z-.045):hid.append(v.index)
        B.vertex_groups.new(name='under').add(hid,1,'REPLACE')
    if not any(x.type=='MASK' for x in B.modifiers):x=B.modifiers.new('mk','MASK');x.vertex_group='under';x.invert_vertex_group=True;x.threshold=.5
    # belt: a cord that sits in the gather
    wv=[i for i,v in enumerate(ro.data.vertices) if False];zz=np.array([v.co[2] for v in ro.data.vertices]);xx=np.array([abs(v.co[0]) for v in ro.data.vertices]);sel_=np.where((abs(zz-bz)<c*.9)&(xx<Wd+.05))[0];co=bpy.data.materials.new('cord');co=mat('cordm',belt,.8,tuple(x*.5 for x in belt),.6,90);co['rv']=1;bo=bpy.data.objects.new('cord',bpy.data.meshes.new('cord'));bo.parent=a.root;S.collection.objects.link(bo);bo.data.materials.append(co)
    def setf(i):
        i%=n
        for o in obs:o.data.vertices.foreach_set('co',Q[(o.name,i)]);o.data.update()
        P=Q[(ro.name,i)].reshape(-1,3)[sel_];ct=P.mean(0);an=np.arctan2(P[:,1]-ct[1],P[:,0]-ct[0]);rr=np.linalg.norm(P[:,:2]-ct[:2],axis=1);pts=[]
        for k in range(48):
            g_=-math.pi+2*math.pi*k/48;d=np.abs(np.angle(np.exp(1j*(an-g_))));j=d<.16;pts.append((np.percentile(rr[j],85) if j.any() else np.median(rr),P[j,2].mean() if j.any() else ct[2],g_))
        R=np.array([p[0] for p in pts]);R=(R+np.roll(R,1)+np.roll(R,-1)+np.roll(R,2)+np.roll(R,-2))/5;Z=np.array([p[1] for p in pts]);Z=sum(np.roll(Z,j) for j in range(-4,5))/9;V=[];F=[]
        for k,(p,rd,z) in enumerate(zip(pts,R,Z)):
            for m_ in range(8):u=2*math.pi*m_/8;q=rd+.009+.007*math.cos(u);V.append((ct[0]+q*math.cos(p[2]),ct[1]+q*math.sin(p[2]),z+.016*math.sin(u)+.0015*math.sin(k*2.2+u)))
        for k in range(48):
            for m_ in range(8):F.append((k*8+m_,((k+1)%48)*8+m_,((k+1)%48)*8+(m_+1)%8,k*8+(m_+1)%8))
        bo.data.clear_geometry();bo.data.from_pydata(V,[],F);bo.data.polygons.foreach_set('use_smooth',[True]*len(F))
        if not rec:a.zero();a.at(x0,y0,yw,dz);poses(i/n)
    print('dressed',round(time_.time()-t0),len(ro.data.vertices),flush=True);return setf
import time as time_
def R_inv(a):bpy.context.view_layer.update();return a.root.matrix_world.inverted()
def stand(a,x,y,yaw,dz=0):st(a,x,y,yaw,dz);a.dz=dz
def jesus(wet=0,wind=(.1,.1)):
    a=make('cloak',{'head/head-oval':.7,'C:inner-decr':.35,'nose/nose-hump-incr':.45,'chin/chin-prominent-incr':.3,'mouth/mouth-scale-horiz-incr':.25},'olive',.30,1.02,32,old_=.16,wet=wet);C=(.020,.0095,.0048);brows(a,C);beard2(a,.022,30000,C,wave=.35);hairs(a,.30,42000,C,part=.0,wave=.75,wet=wet,wind=wind);mouth(a);return a
def peter(wet=1,wind=(.1,.1)):
    a=make('man',{'chin/chin-width-incr':.6,'head/head-square':.6,'C:volume-decr':.2,'nose/nose-scale-horiz-incr':.4,'nose/nose-hump-incr':.5},'tan',.8,1.02,33,old_=.55,wet=wet);C=(.045,.039,.035);brows(a,(.05,.042,.036),thick=1.5);beard2(a,.034,30000,(.085,.075,.066),grey=.45,wave=1.1);hairs(a,.115,36000,C,part=.6,wave=1.2,wet=wet,wind=wind);mouth(a);return a
DBG=();SEW=20
def snap(f):
    s=bpy.context.scene;s.render.engine='BLENDER_WORKBENCH' if 0 else 'CYCLES';camera(0,.95,2.1,300) if not s.camera else 0;s.cycles.samples=2
    if not s.world:light(.6,.3)
    s.render.film_transparent=True;s.render.filepath=f'/tmp/sn{f:03d}.png';bpy.ops.render.render(write_still=True)
