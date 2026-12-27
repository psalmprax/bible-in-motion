"""plates.py names... [-d]: cinematic places without lead actors. One fixed camera, so any figure can stand at y=0. 1440x1280."""
import sys,time,json,traceback
from sets2 import *
from sets2 import _LB
W2,H2=1224,1088;Zf=lambda f,x,y:float(f(A([x]),A([y]))[0])
def cam(h=1.45,to=1.42,lens=46,fs=3.2,x=0):camera((x,6.2,h),(x,-4,to),lens,6.2,fs)
def cube(c,d,m,rz=0,bev=.02,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,scale=d,rotation=(0,0,R(rz)));o=bpy.context.object;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    if par:o.parent=par
    return o
def grp(loc,rz=0,sc=1.):o=link(bpy.data.objects.new('g',None));o.location=loc;o.rotation_euler=(0,0,R(rz));o.scale=(sc,)*3;return o
def flat(name,c,rough=.8,**k):m,t,b=mat(name,Roughness=rough,**k);b.inputs['Base Color'].default_value=(*c,1);return m
_TR={}
def treemesh(kind,seed,c=(.07,.085,.035)):
    k=(kind,seed,c)
    if k in _TR:return _TR[k]
    rg=np.random.default_rng(seed);SG=[];RD=[];LV=[];LF=[]
    def leaf(p,s,n):
        for _ in range(n):
            a=p+rg.normal(0,s,3);e=rg.normal(0,1,3);e/=np.linalg.norm(e);f=np.cross(e,rg.normal(0,1,3));f/=np.linalg.norm(f);l=rg.uniform(.05,.10);z=len(LV);LV.extend([a,a+e*l*.5+f*l*.17,a+e*l,a+e*l*.5-f*l*.17]);LF.append((z,z+1,z+2,z+3))
    def br(p,d,l,r,n):
        pts=[p]
        for i in range(7):d=d+rg.normal(0,.13,3)+A([0,0,.04]);d/=np.linalg.norm(d);p=p+d*l/7;pts.append(p)
        SG.append(np.array(pts));RD.append(np.linspace(r,r*.55,8))
        if n>0:
            for _ in range(4):br(pts[rg.integers(4,8)],d+rg.normal(0,.55,3),l*.66,r*.5,n-1)
        else:
            for q in pts[2:]:leaf(q,.13,17)
    if kind=='olive':
        for i in range(3):a=i*2.1+rg.random();br(A([.1*math.cos(a),.1*math.sin(a),-.1]),A([math.cos(a)*.35,math.sin(a)*.35,1.]),1.5,.15,3)
    elif kind=='cypress':
        SG.append(A([[0,0,-.1],[0,0,3],[0,0,6.2]]));RD.append(A([.12,.08,.01]))
        for i in range(2600):h=rg.random()**.8;rr=.62*(1-h)**.6*min(1,h*9+.3)*rg.uniform(.6,1);a=rg.uniform(0,6.28);leaf(A([rr*math.cos(a),rr*math.sin(a),.25+h*6.2]),.06,7)
    elif kind=='palm':
        t=np.linspace(0,1,12);SG.append(np.stack([.5*t**2,0*t,5.2*t-.1],1));RD.append(.15-.05*t)
        for i in range(17):
            a=i*2.4;u=rg.uniform(.2,.9);p=A([.5,0,5.1]);L=[]
            for j in range(16):
                s=j/15;L.append(p+A([math.cos(a)*s*2.0,math.sin(a)*s*2.0,u*1.5*s-2.3*s*s]))
            SG.append(np.array(L));RD.append(np.full(16,.012));L=np.array(L);sd=A([-math.sin(a),math.cos(a),0])
            for j in range(1,16):
                for w in np.linspace(0,1,3)[:-1]:
                    q=L[j-1]*(1-w)+L[j]*w;ln=.55*math.sin(math.pi*(j/16)**.7)+.05
                    for sg in(-1,1):e=q+sd*sg*ln+(L[j]-L[j-1])*2-A([0,0,ln*.45]);z=len(LV);v=(L[j]-L[j-1])*.16;LV.extend([q-v,q+v,e]);LF.append((z,z+1,z+2))
    else:# a low bush
        for i in range(12):a=i*.52;br(A([0,0,-.05]),A([math.cos(a)*.8,math.sin(a)*.8,.9]),.55,.02,1)
    h=bpy.data.hair_curves.new('br');h.add_curves([len(s) for s in SG]);h.position_data.foreach_set('vector',np.concatenate(SG).astype(np.float32).ravel());a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.concatenate(RD).astype(np.float32));h.materials.append(wood((.035,.026,.018),(.16,.12,.085)))
    me=bpy.data.meshes.new('lv');me.from_pydata([tuple(v) for v in LV],[],LF);m,t,b=mat('leaf',Roughness=.6);gi=N(t,'ShaderNodeNewGeometry');mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*c,1);mx.inputs[7].default_value=(c[0]*2.1,c[1]*1.9,c[2]*1.8,1);t.links.new(gi.outputs['Random Per Island'],mx.inputs[0]);t.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=.0;me.materials.append(m);_TR[k]=(h,me);return _TR[k]
def tree(kind,p,sc=1.,seed=1,rz=None,c=(.07,.085,.035)):
    h,me=treemesh(kind,seed,c);g=grp(p,(p[0]*77+p[1]*31)%360 if rz is None else rz,sc)
    for d in(h,me):o=link(bpy.data.objects.new('tr',d));o.parent=g
    return g
def house(p,w,d,h,rz=0,m=None,lit=0,par=True,seed=0):
    g=grp(p,rz);cube((0,0,h/2-.2),(w,d,h+.4),m,par=g,bev=.05);rg=random.Random(seed+int(p[0]*10));dk=flat('hole',(.012,.009,.007));wd=wood();em=emis((1,.50,.17),5)
    if par:
        for a,b,c,e in((0,d/2-.09,w,.18),(0,-d/2+.09,w,.18),(w/2-.09,0,.18,d),(-w/2+.09,0,.18,d)):cube((a,b,h+.18),(c,e,.42),m,par=g,bev=.03)
    dx=rg.uniform(-w*.25,w*.25);cube((dx,d/2+.005,.95),(.86,.06,1.9),dk,par=g,bev=0);cube((dx,d/2+.03,1.96),(1.2,.12,.14),wd,par=g)
    for i in range(max(1,int(w/1.7))):
        x=-w/2+.7+i*1.5
        if abs(x-dx)<.8:x+=1.1
        if x<w/2-.4:cube((x,d/2+.005,h*.66),(.42,.05,.52),em if rg.random()<lit else dk,par=g,bev=0);cube((x,d/2+.03,h*.66+.31),(.60,.10,.07),wd,par=g,bev=0)
    for i in range(int(w/.7)):rod((-w/2+.35+i*.7,d/2-.05,h-.14),(-w/2+.35+i*.7,d/2+.24,h-.14),.05,wd,parent=g,n=8)
    return g
def column(p,h,r,m,base=True):
    n=48;V=[];F=[];K=24
    for i in range(K+1):
        z=i/K;rr=r*(1-.13*z**1.6)
        for j in range(n*2):a=j/(n*2)*6.2832;V.append((p[0]+rr*(1-.045*(math.cos(a*20)<0))*math.cos(a),p[1]+rr*(1-.045*(math.cos(a*20)<0))*math.sin(a),p[2]+.3+z*(h-.7)))
    M=n*2
    for i in range(K):
        for j in range(M):F.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
    mesh('col',V,F,m)
    for z,rr,hh in((.08,1.45,.16),(.21,1.25,.14),(h-.36,1.12,.14),(h-.22,1.35,.16)):bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r*rr,depth=hh,location=(p[0],p[1],p[2]+z));o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=.03;q.segments=3;o.data.shade_flat()
    cube((p[0],p[1],p[2]+h-.07),(r*3,r*3,.14),m)
def drape(x0,x1,y,z0,z1,c,folds=9,seed=0,sag=0.):
    nx,nz=140,40;V=[];F=[]
    for i in range(nz+1):
        for j in range(nx+1):u=j/nx;v=i/nz;V.append((x0+(x1-x0)*u,y+.09*math.sin(u*folds*6.28+seed+.6*math.sin(v*3+u*9))*(.5+.5*v)+.03*math.sin(u*31+seed),z1-(z1-z0)*v-sag*math.sin(u*3.1416)*(1-v)))
    for i in range(nz):
        for j in range(nx):a=i*(nx+1)+j;F.append((a,a+1,a+nx+2,a+nx+1))
    return mesh('drape',V,F,fab(c,500))
def torch(p,e=45,wall=True):
    ir=flat('iron',(.05,.04,.03),.5);rod((p[0],p[1],p[2]-.5),(p[0],p[1]+.12,p[2]),.03,ir,.055);bpy.ops.mesh.primitive_uv_sphere_add(radius=.07,location=(p[0],p[1]+.12,p[2]+.14));o=bpy.context.object;o.scale=(.8,.8,1.9);o.data.materials.append(emis((1,.46,.12),22));o.data.shade_smooth();glow((p[0],p[1]+.35,p[2]+.25),e,(1,.48,.16),.15);FIRE.append((p[0],p[1]+.12,p[2]+.04,.36))
def lamp(p,e=22):bpy.ops.mesh.primitive_uv_sphere_add(radius=.025,location=(p[0],p[1],p[2]+.05));o=bpy.context.object;o.scale=(.7,.7,1.7);o.data.materials.append(emis((1,.55,.2),30));bpy.ops.mesh.primitive_uv_sphere_add(radius=.07,location=(p[0],p[1],p[2]-.02));q=bpy.context.object;q.scale=(1.3,1,.5);q.data.materials.append(flat('clay',(.28,.13,.07)));glow((p[0],p[1]+.12,p[2]+.16),e,(1,.52,.2),.08);FIRE.append((p[0],p[1],p[2]+.01,.10))
def jar(p,s=.3,c=(.34,.17,.09)):
    V=[];F=[];pr=[(.0,0),(.45,.02),(.62,.35),(.80,.75),(.78,1.05),(.55,1.35),(.30,1.5),(.28,1.7),(.36,1.8)];n=36
    for r,z in pr:V+=[(p[0]+r*s*.55*math.cos(a),p[1]+r*s*.55*math.sin(a),p[2]+z*s) for a in np.arange(n)*6.2832/n]
    for i in range(len(pr)-1):F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    o=mesh('jar',V,F,flat('clay',c,.75));o.modifiers.new('s','SUBSURF').render_levels=2
def folk(pts,seed=3,kinds=('stand','woman','walk'),rz=(0,360),cols=None):
    rg=random.Random(seed);cols=cols or[(.30,.22,.14),(.16,.10,.07),(.40,.33,.22),(.09,.12,.16),(.24,.09,.06),(.35,.28,.12)]
    for p in pts:person(rg.choice(kinds),p,rg.uniform(*rz),rg.choice(cols),rg.choice(cols),hi=False,sc=rg.uniform(.92,1.04))
D1=((.30,.17,.085),(.52,.34,.19));E1=((.10,.075,.045),(.30,.23,.14))
DAY=lambda sun=(.7,.55,.75),st=1.,cov=(.50,.68):sky([(0,(.75,.70,.62)),(.08,(.42,.50,.60)),(.3,(.13,.25,.46)),(1,(.035,.10,.27))],sun,(1,.90,.74),4.6,(1.35,1.2,1.05),(.32,.33,.38),cov,((1,.85,.65),6,.25),((1,.9,.7),200,.6),st,.8)
GOLD=lambda sun=(-.55,-.8,.22),st=1.:sky([(0,(1.15,.66,.32)),(.07,(.74,.47,.30)),(.25,(.25,.27,.36)),(1,(.04,.085,.19))],sun,(1,.64,.34),4.8,(1.9,.98,.5),(.15,.125,.15),(.45,.66),((1,.55,.24),10,.75),((1,.75,.42),220,2.4),st)
SIDE=lambda sun=(.8,.45,.42):sky([(0,(.95,.68,.45)),(.08,(.55,.48,.46)),(.28,(.17,.25,.40)),(1,(.035,.08,.20))],sun,(1,.74,.48),5.,(1.6,1.1,.75),(.20,.19,.23),(.46,.66),((1,.7,.4),7,.4),((1,.8,.5),160,.9),1.)
DUSK=lambda sun=(-.4,-1,.07):sky([(0,(.95,.33,.12)),(.06,(.52,.20,.15)),(.2,(.15,.10,.17)),(1,(.018,.028,.075))],sun,(1,.42,.20),2.6,(1.5,.48,.22),(.05,.04,.07),(.45,.66),((1,.4,.14),12,.7),((1,.6,.3),200,1.6),1.2)
def NIGHT(moon=(.5,.35,.8),e=.95):
    sky([(0,(.035,.055,.10)),(.1,(.018,.032,.070)),(1,(.005,.010,.030))],moon,(.52,.68,1.),e,(.10,.13,.20),(.010,.014,.024),(.52,.72),((.5,.6,.9),6,.04),((.6,.7,1),200,.1),1.);w=bpy.context.scene.world.node_tree;L=w.links.new;bg=w.nodes['Background'];src=bg.inputs[0].links[0].from_socket;tc=N(w,'ShaderNodeTexCoord');v=N(w,'ShaderNodeTexVoronoi',i={'Scale':95});L(tc.outputs['Generated'],v.inputs[0]);l=N(w,'ShaderNodeMath',operation='LESS_THAN',i={1:.045});L(v.outputs[0],l.inputs[0]);rn=N(w,'ShaderNodeSeparateXYZ');L(v.outputs['Color'],rn.inputs[0]);p=N(w,'ShaderNodeMath',operation='POWER',i={1:5.});L(rn.outputs[0],p.inputs[0]);q=N(w,'ShaderNodeMath',operation='MULTIPLY');L(l.outputs[0],q.inputs[0]);L(p.outputs[0],q.inputs[1]);s=N(w,'ShaderNodeVectorMath',operation='SCALE',i={0:(1.6,1.75,2.1)});L(q.outputs[0],s.inputs['Scale']);a=N(w,'ShaderNodeVectorMath',operation='ADD');L(src,a.inputs[0]);L(s.outputs[0],a.inputs[1]);L(a.outputs[0],bg.inputs[0])
STORM=lambda:sky([(0,(.20,.21,.22)),(.2,(.09,.10,.115)),(1,(.025,.03,.04))],(.7,.4,.6),(.70,.78,.9),2.4,(.42,.45,.48),(.022,.026,.032),(.30,.60),((.5,.6,.7),6,.1),((.6,.7,.8),60,.1),1.1)
hills=lambda a=.9,h=30,s=.03,y0=30,l=60:(lambda x,y:a*(fbm(x*.08,y*.08,5)-.5)+.10*(fbm(x*1.1,y*1.1,5)-.5)+np.clip((-y-y0)/l,0,1)**1.3*h*(fbm(x*s+4,y*s,7,ridge=True)+.16*(fbm(x*s*5+9,y*s*5,6,ridge=True)-.5)+.075*(fbm(x*.33+3,y*.33,5)-.5)))
lvl=lambda f:(lambda x,y:f(x,y)-f(A([0.]),A([0.]))[0]*np.exp(-(x*x+y*y)/30))
# ---------------------------------------------------------------- open country
def desert(night=0,eve=0):
    f=lvl(hills(1.,40,.028,24,70));terrain(f,ground(*D1,.95,.7),90,7,-170);rocks(f,ground((.20,.12,.07),(.42,.28,.18),.92,.8,2,name='rock'),150,(-11,11,-24,3.5),.04,.6,3)
    for i in range(16):x=-9+i*1.25;y=-3-((i*37)%13);tree('bush',(x+.6*(x>-1.2)*(x<1.2)*3,y,Zf(f,x,y)),.9,i%3+1,c=(.10,.095,.05))
    NIGHT() if night else DUSK() if eve else SIDE();cam();return dict(ld='l' if eve else 'r')
def field(eve=0,night=0):
    f=lvl(hills(1.1,17,.02,35,70));terrain(f,ground((.13,.12,.045),(.34,.27,.12),.95,.6),90,7,-170);grass(f,60000,(-12,12,5.,-34),.42,(.30,.21,.07),(.58,.43,.18),wind=(.35,.1))
    for x,y,s in((-7.5,-13,1.3),(8,-17,1.4),(5.2,-26,1.3),(-13,-30,1.6),(-3,-42,1.5),(14,-36,1.6)):tree('olive',(x,y,Zf(f,x,y)),s,int(abs(x))%3+1)
    for x,y in((-15,-46),(-13.6,-47),(18,-50),(19.2,-52)):tree('cypress',(x,y,Zf(f,x,y)),1.1,1,c=(.03,.05,.02))
    NIGHT() if night else GOLD() if eve else SIDE((-.8,.5,.55));cam();return dict(ld='b' if eve else 'l')
def pasture(dawn=0,night=0):
    f=lvl(hills(1.6,20,.022,28,60));terrain(f,ground((.055,.085,.022),(.17,.19,.06),.95,.6),90,7,-170);grass(f,70000,(-11,11,5.,-30),.20,(.07,.12,.025),(.20,.27,.07));rocks(f,ground((.22,.20,.17),(.46,.42,.36),.9,.8,2,name='rock'),46,(-11,11,-22,2.5),.05,.7,5)
    for x,y,s in((-6.5,-9,1.25),(8.5,-14,1.4),(-11,-22,1.5),(4.5,-28,1.4),(15,-30,1.6)):tree('olive',(x,y,Zf(f,x,y)),s,int(abs(x))%3+1)
    rg=random.Random(4);wl=ground((.42,.38,.32),(.72,.67,.58),.98,1.,9,name='wool');dk=flat('mz',(.10,.08,.07))
    for i in range(20):
        x=rg.uniform(-9,9);y=rg.uniform(-24,-10);g=grp((x,y,Zf(f,x,y)),rg.uniform(0,360),rg.uniform(.85,1.05))
        gz=rg.random()<.55;hy,hz=(-.60,.26) if gz else (-.55,.74)
        for p,s,w in(((0,.02,.53),(.235,.40,.245),1),((0,-.30,.56 if not gz else .47),(.15,.20,.17),1),((0,.36,.55),(.07,.08,.10),1),((0,hy,hz),(.070,.135,.075),0),((0,hy-.09,hz-(.05 if not gz else .07)),(.048,.075,.048),0),((.10,hy+.09,hz+.04),(.062,.022,.030),0),((-.10,hy+.09,hz+.04),(.062,.022,.030),0),((0,hy+.10,hz+.05),(.070,.070,.055),1)):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5 if w and s[1]>.1 else 3,radius=1,location=p,scale=s);o=bpy.context.object
            if w:
                q=Vector((i*3.1,p[1]*7,0))
                for v in o.data.vertices:c=v.co.copy();v.co=c*(1+.10*(1-min(1,noise.voronoi(c*6.5+q)[0][0]*1.7))+.05*noise.noise(c*2+q))
            o.data.materials.append(wl if w else dk);o.parent=g;o.data.shade_smooth()
        for a in(-.13,.13):
            for b in(-.24,.24):rod((a,b,.36),(a,b,0),.03,dk,parent=g,n=8)
    NIGHT() if night else GOLD((.5,-.85,.2)) if dawn else DAY((-.7,.6,.7));cam();return dict(ld='b' if dawn else 'l')
def garden(eve=0):
    f=lvl(hills(.7,8,.03,30,50));terrain(f,ground((.05,.07,.022),(.16,.16,.06),.95,.6),60,7,-90);grass(f,64000,(-9,9,5.,-22),.24,(.06,.11,.025),(.18,.25,.07));rocks(f,ground((.20,.18,.15),(.42,.38,.31),.9,.8,2,name='rock'),40,(-8,8,-14,3),.05,.45,8)
    for x,y,s in((-3.6,-3.4,1.05),(4.0,-4.2,1.1),(-6.4,-7.5,1.3),(6.8,-9,1.35),(-1.9,-11,1.25),(2.5,-13.5,1.4),(-9,-14,1.6),(9.5,-16,1.6),(0,-20,1.6),(-5,-21,1.6),(5.2,-22,1.7)):tree('olive',(x,y,Zf(f,x,y)),s,int(abs(x*3))%4+1,c=(.055,.085,.028))
    rg=np.random.default_rng(3)
    for kc,n,sd in(((.70,.10,.07),150,1),((.85,.72,.62),170,2),((.75,.50,.08),120,3)):
        VV=[];FF=[];S=[]
        for i in range(n):
            x,y=rg.uniform(-6,6),rg.uniform(-9,4.2);z=Zf(f,x,y);h=rg.uniform(.16,.36);p=A([x,y,z+h]);S.append(np.array([[x,y,z],[x+.01,y,z+h*.5],p]))
            for k in range(5):a=k*1.257;q=len(VV);r=.034;VV.extend([p,p+A([r*math.cos(a-.4),r*math.sin(a-.4),.012]),p+A([r*1.5*math.cos(a),r*1.5*math.sin(a),.02]),p+A([r*math.cos(a+.4),r*math.sin(a+.4),.012])]);FF.append((q,q+1,q+2,q+3))
        curves('stem',S,.003,flat('stem',(.07,.11,.03)));mesh('pet',VV,FF,flat('petal'+str(sd),kc,.6),False)
    GOLD((.35,-.9,.30)) if eve else SIDE((-.75,.3,.6));cam();return dict(ld='b' if eve else 'l')
def mount(storm=0,eve=0):
    f=lambda x,y:np.where(y>-5,.35*(fbm(x*.35,y*.35,6)-.5),0)-np.clip((-y-4.5+1.2*(fbm(x*.4,y*.2,4)-.5))/9,0,1)**.8*26+np.clip((-y-40)/60,0,1)*34*fbm(x*.024+2,y*.024,8,ridge=True);g=lvl(f)
    terrain(g,ground((.13,.095,.065),(.38,.29,.21),.92,1.),110,7,-200,460,640);rocks(g,ground((.13,.10,.075),(.40,.31,.23),.9,1.,1.6,name='rock'),130,(-9,9,-5,3.6),.05,.75,6)
    if storm:STORM()
    elif eve:GOLD((-.45,-.85,.14))
    else:SIDE((.8,.2,.5))
    cam(1.5,1.35);return dict(ld='b' if eve else 'r',fx=['flash'] if storm else [])
def shore(eve=0,night=0):
    f=lambda x,y:np.clip((y+4.2+.6*np.sin(x*.4))/5,-.5,1)*.45+.05*(fbm(x*1.4,y*1.4,5)-.5)-.42*np.exp(-(y)**2/60)*0;g=lvl(f);terrain(g,ground((.20,.15,.10),(.44,.36,.25),.7,.6,1.3,.2),60,7,-14);rocks(g,ground((.10,.09,.08),(.32,.28,.24),.6,.8,2,.2,name='rock'),130,(-9,9,-5.5,3.6),.03,.35,3)
    s,ht=sea(.12,6,40,1.,4,(.006,.03,.036),.03);s.location.z=-.36
    for sx in(-1,1):terrain(lambda x,y:-3+np.clip((-y-60)/60,0,1)*24*fbm(x*.03+sx,y*.03,6,ridge=True),ground((.11,.09,.08),(.24,.20,.17),.95,.6,.6,name='far'),220,-58,-190,200,120)
    wd=wood((.03,.017,.01),(.17,.10,.055));h=shot.boat(bpy.context.scene,ht);h.location=(3.7,-6.6,.0);h.rotation_euler=(R(5),R(3),R(35))
    nt=fab((.22,.19,.14),500);V=[];F=[]
    NIGHT() if night else GOLD((-.35,-1,.13)) if eve else SIDE((-.8,.35,.5));cam(1.5,1.38);return dict(ld='b' if eve else 'l',fx=['water'])
def river():
    f=lambda x,y:.9*np.clip((y+2.6+.5*np.sin(x*.7))/3,-.8,1)*.6+np.clip((-y-14-1.5*np.sin(x*.25))/5,0,1)*1.8+.08*(fbm(x*1.2,y*1.2,5)-.5)+np.clip((-y-34)/50,0,1)*16*fbm(x*.03,y*.03,6);g=lvl(f)
    terrain(g,ground((.09,.075,.045),(.27,.22,.13),.8,.7,1.2,.1),80,7,-140);s,ht=sea(.05,3.5,30,1.,4,(.010,.035,.028),0.,rep=5);s.location.z=-.26;grass(g,26000,(-9,9,5,-3),.30,(.07,.12,.03),(.20,.25,.08),wind=(.2,.1));grass(lambda x,y:np.maximum(g(x,y),-.6),30000,(-16,16,-14,-19),1.7,(.10,.14,.04),(.27,.27,.10),6,(.12,.05))
    for x,y,s_ in((-6.5,-16,1.),(7,-17,1.1),(-11,-20,1.2),(3,-22,1.15),(13,-23,1.2)):tree('palm',(x,y,Zf(g,x,y)),s_,int(abs(x))%3+1,c=(.055,.10,.03))
    for x,y,s_ in((-2,-21,1.3),(10,-26,1.5),(-15,-28,1.6)):tree('olive',(x,y,Zf(g,x,y)),s_,2)
    SIDE((.75,.35,.5));cam(1.5,1.38);return dict(ld='r',fx=['water'])
def road(eve=0):
    f0=hills(1.2,22,.025,30,60);f=lvl(lambda x,y:f0(x,y)-.12*np.exp(-((x-1.2*np.sin(y*.12))/1.1)**2));g=ground((.17,.12,.07),(.42,.32,.20),.95,.6);terrain(f,g,90,7,-170);rocks(f,ground((.24,.19,.14),(.50,.41,.31),.9,.8,2,name='rock'),170,(-10,10,-28,3.5),.03,.4,3);h=lambda x,y:f(x,y)-9*(np.abs(x-1.2*np.sin(y*.12))<1.5);grass(h,34000,(-11,11,5,-28),.24,(.13,.13,.045),(.34,.30,.12))
    for x,y,s in((-5,-10,1.2),(6.5,-15,1.35),(-9,-19,1.5),(11,-28,1.6)):tree('olive',(x,y,Zf(f,x,y)),s,int(abs(x))%3+1)
    st=stone((.40,.31,.21),(.66,.54,.40),.6,.5);rg=random.Random(6)
    for i in range(46):x=rg.uniform(-16,14);y=-62-rg.uniform(0,16);house((x,y,Zf(f,x,y)+rg.uniform(-.3,.6)),rg.uniform(3,6),4,rg.uniform(3,6.5),rg.uniform(-15,15),st,par=True,seed=i)
    folk([(.6,-22,Zf(f,.6,-22)),(1.3,-23,Zf(f,1.3,-23)),(.2,-34,Zf(f,.2,-34))],4,('walk','stand'),(150,200))
    GOLD((-.5,-.85,.16)) if eve else SIDE((-.75,.5,.55));cam();return dict(ld='b' if eve else 'l')
# ---------------------------------------------------------------- towns
def street(night=0,eve=0,market=1):
    f=lvl(lambda x,y:.06*(fbm(x*.9,y*.9,5)-.5)-y*.022);terrain(f,ground((.20,.15,.10),(.44,.35,.25),.92,.7,1.4),40,7,-70);rocks(f,ground((.24,.19,.14),(.50,.41,.31),.9,.8,2,name='rock'),110,(-3.4,3.4,-24,3.5),.015,.07,3);st=[stone((.36,.27,.18),(.60,.48,.35),.7,s) for s in(.9,1.4)];lt=.75 if night else 0
    for i,(x,y,w,d,h,r) in enumerate(((-5.6,-2.2,4.4,4,3.3,-84),(-5.9,-7.4,4.8,4.4,4.6,-87),(-5.3,-12.8,5,4,3.4,-80),(-6.2,-18.6,5.6,5,5.2,-88),(5.7,-3.6,4.8,4,4.1,86),(5.5,-9.2,4.8,4.2,3.2,83),(6.1,-14.8,5.2,5,5.4,88),(5.4,-21,5.4,4.4,3.7,80),(-2.6,-29,6,5,4.2,6),(3.6,-31,6,5,5.6,-5),(-9,-34,7,6,7,0),(8,-36,7,6,7.4,0),(0,-42,9,6,8.6,0))):house((x,y,Zf(f,0,y)),w,d,h,r,st[i%2],lt,seed=i)
    if market:
        for x,y,c in((-2.75,-6.2,(.42,.07,.045)),(2.75,-7.6,(.07,.15,.28)),(-2.8,-11.8,(.46,.30,.07))):
            z=Zf(f,x,y);wd=wood()
            for a in(-.7,.7):
                for b in(-.9,.9):rod((x+a,y+b,z),(x+a,y+b,z+2.05+.25*(a*x>0)),.035,wd,n=8)
            V=[];F=[];n=24
            for i in range(n+1):
                for j in range(n+1):u,v=i/n*2-1,j/n*2-1;V.append((x+u*.85,y+v*1.05,z+2.20+.13*u*(1 if x>0 else -1)-.10*(1-v*v)*(1-u*u)+.015*math.sin(v*17)))
            for i in range(n):
                for j in range(n):a=i*(n+1)+j;F.append((a,a+1,a+n+2,a+n+1))
            mesh('awn',V,F,fab(c,500));cube((x,y,z+.42),(1.1,1.6,.8),wd)
            rg=np.random.default_rng(int(y*10)%99)
            for i in range(46):bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.05,location=(x+rg.uniform(-.48,.48),y+rg.uniform(-.72,.72),z+.86+rg.random()*.05));o=bpy.context.object;o.data.materials.append(flat('fr'+str(i%3),((.55,.16,.04),(.45,.30,.05),(.22,.30,.06))[i%3],.5));o.data.shade_smooth()
        for i,(x,y) in enumerate(((-2.2,-3.6),(-2.55,-3.2),(2.5,-4.8))):jar((x,y,Zf(f,x,y)),.42+.08*i)
    rg=random.Random(8);P=[(rg.choice((-1,1))*rg.uniform(.9,2.1),-9-i*1.5-rg.random(),0) for i in range(4 if night else 13)];folk([(x,y,Zf(f,x,y)) for x,y,_ in P],5)
    if night:NIGHT();torch((-3.38,-2.3,2.25),40);torch((3.32,-9.2,2.2),50);glow((0,-16,2.4),90,(1,.5,.2),.3)
    elif eve:GOLD((-.12,-1,.20))
    else:SIDE((-.55,.62,.85))
    cam();return dict(ld='b' if eve else 'l')
def citygate(eve=0):
    f=lvl(lambda x,y:.12*(fbm(x*.5,y*.5,5)-.5));terrain(f,ground((.20,.145,.09),(.46,.35,.23),.95,.7),70,7,-90);rocks(f,ground((.24,.19,.14),(.50,.41,.31),.9,.8,2,name='rock'),120,(-9,9,-14,3.5),.02,.2,3);st=stone((.34,.25,.16),(.60,.47,.33),.8,1.5)
    ga=lambda x,z:abs(x)<1.7 and z<2.9+math.sqrt(max(0,1.7**2-x*x));blocks(-24,24,-15,8.4,st,lambda x,z:ga(x,z) or (z>7.6 and int((x+99)/1.4)%2==0),2,1.4,.7,1.6)
    for tx in(-4.4,4.4):blocks(tx-1.9,tx+1.9,-13.6,11,st,lambda x,z:z>10.2 and int((x+99)/1.4)%2==0,int(tx)+9,1.4,.7,3.4)
    s2=stone((.38,.29,.20),(.62,.50,.37),.6,.8)
    for i,(x,y,h) in enumerate(((-1.6,-27,4.5),(2,-32,6),(-3,-38,8),(4.5,-24,3.5))):house((x,y,0),4.6,4,h,0,s2,seed=i)
    for x in(-9.5,9.8):tree('palm',(x,-11,0),1.25,1)
    rg=random.Random(3);folk([(rg.uniform(-4.5,4.5),-7-i*.9,0) for i in range(12)],6);GOLD((-.45,-.8,.25)) if eve else SIDE((-.7,.6,.6));cam();return dict(ld='b' if eve else 'l')
def camp(night=0,eve=0):
    f=lvl(hills(.7,34,.03,32,60));terrain(f,ground(*D1,.95,.6),90,7,-160);rocks(f,ground((.20,.12,.07),(.42,.28,.18),.92,.8,2,name='rock'),90,(-10,10,-20,3.5),.03,.3,3);wd=wood()
    def tent(x,y,rz,c,sc=1.,lit=0):
        g=grp((x,y,Zf(f,x,y)),rz,sc);nx,nv=48,60;V=[];F=[]
        for i in range(nx+1):
            for j in range(nv+1):
                u=i/nx*2-1;v=j/nv*2-1;h=2.3*(1-abs(v)**1.15)*(1-.10*(1-abs(((u*1.5+3)%1)-.5)*2))+.02;h+=.05*math.sin(u*14+v*5)*(1-abs(v))*abs(v)*2;V.append((u*2.4,v*2.1*(1+.03*math.sin(u*9)),h))
        for i in range(nx):
            for j in range(nv):a=i*(nv+1)+j;F.append((a,a+1,a+nv+2,a+nv+1))
        o=mesh('tent',V,F,fab(c,420));o.modifiers.new('s','SOLIDIFY').thickness=.03;o.parent=g
        for u in(-2.35,0,2.35):rod((u,0,0),(u*1.02,0,2.55),.045,wd,parent=g,n=8)
        for u in(-2.4,2.4):
            for s in(-1,1):rod((u,0,2.4),(u*1.6,s*1.7,0),.010,wd,parent=g,n=6)
        if lit:q=glow((0,0,1.0),36,(1,.5,.2),.2);q.parent=g
    for x,y,r,c,l in((-6.0,-5.2,62,(.20,.14,.09),1),(6.3,-6.6,-58,(.30,.23,.16),1),(-6.4,-13,75,(.34,.26,.17),0),(6.2,-14,-70,(.17,.11,.08),1),(-1.8,-19,20,(.28,.20,.13),0),(3.4,-23,-20,(.24,.17,.11),1),(-9,-24,40,(.30,.22,.14),0)):tent(x,y,r,c,1.1,l and(night or eve))
    for x,y in((-2.4,-2.6),(-2.75,-2.3)):jar((x,y,Zf(f,x,y)),.40)
    if night or eve:
        x,y=2.1,-2.9;z=Zf(f,x,y);rocks(lambda X,Y:X*0+z-.02,ground((.10,.08,.06),(.25,.2,.16),.9,.8,2,name='r2'),16,(x-.45,x+.45,y-.4,y+.4),.09,.15,5)
        for k in range(6):a=k*1.05;rod((x+.4*math.cos(a),y+.4*math.sin(a),z+.03),(x,y,z+.34),.035,wd,n=8)
        glow((x,y,z+.55),120,(1,.44,.13),.18);FIRE.append((x,y,z+.10,.95))
    folk([(-3.2,-10,Zf(f,-3.2,-10)),(2.8,-11,Zf(f,2.8,-11)),(.3,-15,Zf(f,.3,-15)),(-5,-17,Zf(f,-5,-17)),(5,-19,Zf(f,5,-19))],7);NIGHT() if night else DUSK() if eve else SIDE((-.75,.5,.6));cam();return dict(ld='r' if night or eve else 'l')
def battle():
    f=lvl(hills(1.5,24,.026,34,60));terrain(f,ground((.12,.085,.05),(.32,.235,.14),.95,.8),90,7,-160);rocks(f,ground((.14,.11,.08),(.36,.29,.21),.9,.8,2,name='rock'),130,(-10,10,-24,3.5),.03,.45,3);grass(f,18000,(-11,11,5,-26),.22,(.13,.10,.04),(.30,.25,.11));wd=wood();rg=random.Random(4);br=flat('brz',(.45,.26,.10),.35,Metallic=1.)
    for i in range(54):
        x=-15+i*.57+rg.uniform(-.3,.3);y=-23-rg.uniform(0,6);z=Zf(f,x,y);person('stand',(x,y,z),180+rg.uniform(-20,20),rg.choice(((.20,.08,.05),(.16,.13,.10),(.10,.09,.08))),(.13,.03,.03),hi=False);rod((x+.4,y,z),(x+.44,y,z+2.8),.022,wd,n=6)
        if i%3==0:bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=.36,location=(x,y+.35,z+1.0));o=bpy.context.object;o.scale=(1,.25,1);o.data.materials.append(br)
        if i%9==0:drape(x+.44,x+1.5,y,z+2.4,z+3.2,(.32,.04,.03),2,i);rod((x+.44,y,z+2.6),(x+.44,y,z+3.3),.02,wd,n=6)
    GOLD((-.6,-.75,.24));cam();return dict(ld='b')
def ruins():
    f=lvl(hills(.8,20,.026,34,60));terrain(f,ground((.13,.10,.07),(.36,.29,.21),.95,.8),90,7,-150);st=stone((.24,.19,.14),(.48,.39,.29),.9,1.6);rg=np.random.default_rng(3);me=blocks(-16,16,-14,7,st,lambda x,z:z>4.3+3.*math.sin(x*.55+1)+1.2*math.sin(x*1.9),2,1.4,.7,1.2)
    for i in range(150):
        x=rg.uniform(-11,11);y=rg.uniform(-13,-2.);x+=np.sign(x)*(1.2 if y>-4 else 0);o=link(bpy.data.objects.new('fb',me));o.location=(x,y,Zf(f,x,y)+rg.uniform(.0,.35));o.scale=tuple(A([1.2,.9,.62])*rg.uniform(.35,1.));o.rotation_euler=tuple(rg.normal(0,.5,3))
    for x,y,h in((-4.8,-7,4.2),(-7.6,-9,2.4),(5.4,-8,5.2),(8,-10,3)):column((x,y,Zf(f,x,y)),h,.42,st)
    DUSK((.35,-1,.09));cam();return dict(ld='b',fx=['motes'])
# ---------------------------------------------------------------- inside
MARB=lambda:ground((.42,.35,.26),(.70,.62,.50),.35,.12,.8,.5,name='marble')
def floor(m,y1=-22):terrain(lambda x,y:x*0,m,14,7,y1,60,60)
def tiles(y1=-16,c=((.30,.23,.16),(.12,.075,.05)),s=1.):
    for k in(0,1):
        m=ground(tuple(x*.75 for x in c[k]),c[k],.28,.10,1.,.5,name='tile'+str(k));V=[];F=[]
        for i in range(-9,9):
            for j in range(int(y1/s),int(7/s)):
                if (i+j)%2==k:n=len(V);e=.008;V+=[((i+e)*s,(j+e)*s,0),((i+1-e)*s,(j+e)*s,0),((i+1-e)*s,(j+1-e)*s,0),((i+e)*s,(j+1-e)*s,0)];F.append((n,n+1,n+2,n+3))
        mesh('tiles',V,F,m,False)
    floor(flat('grout',(.10,.08,.06)),y1);bpy.context.scene.objects['terrain'].location.z=-.006
def palace(night=0):
    dark((.02,.02,.03) if night else (.35,.42,.55),.5 if night else 1.);tiles();st=stone((.46,.36,.25),(.68,.55,.40),.35,.6);red=flat('redc',(.30,.045,.03),.5);gd=flat('gold',(.72,.44,.13),.28,Metallic=1.)
    for x in(-2.9,2.9,-5.4,5.4):
        for y in(-2.2,-5.6,-9.0,-12.4):column((x,y,0),6.2,.34,st)
    rockwall(lambda X,Z:-14.8+.0*X,-9,9,0,8,st,60,60);cube((0,-7,6.6),(16,18,.5),wood((.03,.015,.008),(.16,.085,.045)),bev=0)
    for i in range(9):cube((0,1-i*1.8,6.25),(16,.26,.28),wood())
    for sd in(-1,1):
        rockwall(lambda X,Z:X*0,-9,9,0,8,st,40,40).matrix_world=Matrix.Translation((sd*7.2,-6,0))@Matrix.Rotation(R(-90*sd),4,'Z')
        drape(sd*3.35,sd*4.95,-7.4,0.05,5.6,(.30,.03,.035),4,sd);drape(sd*3.35,sd*4.95,-3.9,.05,5.6,(.26,.028,.05),4,sd+2)
    for i,(w,y) in enumerate(((5.4,-10.4),(4.4,-11.),(3.4,-11.6))):cube((0,y-1.6,.14+i*.28),(w,3.2,.28),MARB())
    cube((0,-12.6,1.45),(1.2,.9,1.),gd);cube((0,-13.0,2.55),(1.25,.16,2.3),gd);cube((0,-12.55,2.0),(1.,.8,.12),flat('cush',(.35,.03,.03)))
    for s in(-1,1):cube((s*.62,-12.55,2.2),(.14,.9,.14),gd);rocks(lambda x,y:x*0,gd,0,(0,1,0,1),.1,.2)
    drape(-1.9,1.9,-14.5,1,6,(.26,.03,.06),7,3)
    if night:
        for x in(-2.9,2.9):
            for y in(-2.2,-9.):torch((x,y+.42,2.35),55)
        glow((0,-11.,4),160,(1,.55,.25),.6);area((-3,6,4),(0,0,1),60,3,(.4,.5,.9))
    else:
        for y in(-1.,-5.,-9.):
            s=bpy.data.lights.new('sh','SPOT');s.energy=5200;s.color=(1,.82,.58);s.spot_size=R(26);s.spot_blend=.35;s.shadow_soft_size=.12;o=link(bpy.data.objects.new('sh',s));o.location=(-6.6,y+2.4,6.1);o.rotation_euler=(Vector((1.4,y-.8,0))-o.location).to_track_quat('-Z','Y').to_euler()
        area((0,5.5,5.8),(0,-3,1),420,5,(1,.86,.68));area((0,-8,6),(0,-12.5,1),330,3,(1,.84,.62))
    folk([(s*2.2,y,0) for s in(-1,1) for y in(-7.2,-9.2)],3,('stand',),(80,280),[(.28,.05,.04),(.34,.27,.17)]);cam();return dict(ld='l',fx=['motes'],flick=night)
def room(night=1):
    dark((.012,.016,.034) if night else(.35,.45,.62),1.);pl=ground((.30,.22,.14),(.50,.39,.27),.95,.7,1.3,name='plaster');terrain(lambda x,y:.02*(fbm(x,y,4)-.5),ground((.13,.095,.06),(.32,.24,.16),.9,.6,1.5),8,7,-7,120,120);wx,wz=1.55,1.75
    hole=lambda X,Z:(np.abs(X-wx)<.44)&(np.abs(Z-wz)<.52);W_=lambda X,Z:np.where(hole(X,Z),-4.4,-3.5+.07*(fbm(X*1.1,Z*1.1,5)-.5));o=rockwall(W_,-6,6,-.1,5,pl,420,220);me=o.data;import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[q for q in bm.faces if q.calc_center_median().y<-4.3],context='FACES');bm.to_mesh(me);bm.free()
    for s in(-1,1):rockwall(lambda X,Z:.07*(fbm(X+s,Z,5)-.5),-9,9,-.1,5,pl,200,120).matrix_world=Matrix.Translation((s*4.1,0,0))@Matrix.Rotation(R(-90*s),4,'Z')
    wd=wood((.035,.018,.008),(.19,.105,.05),(4,4,.5),.7)
    for i in range(9):rod((-5,-3.4+i*1.15,3.35),(5,-3.4+i*1.15,3.38),.10,wd)
    for i in range(50):x=-5+i*.2;rod((x,-3.6,3.50),(x+.03,6,3.50),.06,wd,n=7)
    cube((wx,-3.45,wz-.56),(1.05,.3,.07),wd);cube((wx,-3.45,wz+.56),(1.05,.3,.07),wd)
    for q in(-.15,.15):rod((wx+q,-3.7,wz-.5),(wx+q,-3.7,wz+.5),.022,wd,n=8)
    cube((-1.75,-2.9,.42),(1.5,.75,.07),wd)
    for a in(-.65,.65):
        for b in(-.28,.28):rod((-1.75+a,-2.9+b,0),(-1.75+a,-2.9+b,.42),.035,wd,n=8)
    for x,s in((-2.15,.22),(-1.75,.16),(-1.45,.13)):jar((x,-2.95,.455),s)
    jar((2.9,-2.9,0),.62);jar((3.35,-2.55,0),.46,(.24,.12,.07));cube((-3.2,-3.35,1.75),(1.2,.3,.06),wd)
    for x,s in((-3.55,.16),(-3.25,.2),(-2.95,.14)):jar((x,-3.33,1.78),s)
    drape(2.45,3.6,-3.36,.9,2.9,(.22,.06,.05),4,1);ru=fab((.30,.06,.045),300);cube((0,-.8,.008),(3.0,2.2,.014),ru,bev=0);cube((0,-.8,.012),(2.5,1.7,.014),fab((.36,.25,.10),300),bev=0)
    if night:
        lamp((-1.12,-2.75,.52),34);lamp((3.55,-1.9,1.55),30);cube((3.8,-1.9,1.45),(.7,.3,.05),wd);glow((.0,1.4,3.0),26,(1,.62,.32),.5);s=bpy.data.lights.new('m','SPOT');s.energy=1500;s.color=(.45,.62,1);s.spot_size=R(24);o=link(bpy.data.objects.new('m',s));o.location=(3.4,-9.5,6);o.rotation_euler=(Vector((.6,-1,0))-o.location).to_track_quat('-Z','Y').to_euler();area((-3,6,3),(0,0,1),34,3,(.5,.58,.9))
    else:
        s=bpy.data.lights.new('m','SPOT');s.energy=16000;s.color=(1,.84,.6);s.spot_size=R(22);s.shadow_soft_size=.1;o=link(bpy.data.objects.new('m',s));o.location=(4.2,-9.5,6.6);o.rotation_euler=(Vector((.5,-1,0))-o.location).to_track_quat('-Z','Y').to_euler();area((-2.5,6,3.4),(0,-1,1),210,3,(1,.88,.72))
    cam();return dict(ld='l' if night else 'r',fx=['motes'],flick=night)
def temple(night=0):
    dark((.02,.02,.03) if night else(.42,.45,.52),.5 if night else 1.);tiles(-20,((.46,.38,.27),(.30,.23,.15)),1.2);st=stone((.52,.42,.29),(.74,.62,.46),.3,.5);gd=flat('gold',(.78,.48,.14),.26,Metallic=1.)
    for x in(-3.4,3.4,-6.2,6.2):
        for y in(-3,-7,-11,-15):column((x,y,0),7.6,.46,st)
    rockwall(lambda X,Z:-18.4+.0*X,-10,10,0,9.5,st,60,60);cube((0,-10,8),(20,24,.7),st,bev=0)
    for i in range(6):cube((0,-1-i*4,7.55),(16,.7,.5),st)
    for i,(w,d) in enumerate(((6.4,4.6),(5.4,3.6),(4.4,2.6))):cube((0,-15.6,.14+i*.28),(w,d,.28),MARB())
    cube((0,-18.2,3.4),(3.6,.3,5.2),gd);drape(-1.5,1.5,-17.9,.9,5.7,(.16,.04,.20),8,1)
    for s in(-1,1):
        cube((s*1.95,-18.0,3.3),(.4,.4,5.6),gd);x,y=s*2.35,-9.6;rod((x,y,0),(x,y,1.7),.06,gd);bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=.16,location=(x,y,.08));bpy.context.object.data.materials.append(gd)
        for k in range(1,4):
            for a in range(13):t0,t1=[math.pi*(q/13) for q in(a,a+1)];r=k*.24;rod((x+r*math.cos(t0+math.pi),y,1.75-r*math.sin(t0)),(x+r*math.cos(t1+math.pi),y,1.75-r*math.sin(t1)),.028,gd,n=8)
        for k in range(-3,4):lamp((x+k*.24,y,1.80),14 if night else 5)
    if night:glow((0,-14.5,4),240,(1,.62,.3),.6);[torch((s*3.4,-2.5,2.6),60) for s in(-1,1)];area((-3,6,4),(0,0,1),60,3,(.4,.5,.9))
    else:
        for y in(-1.5,-6.,-10.5):s=bpy.data.lights.new('sh','SPOT');s.energy=9000;s.color=(1,.86,.64);s.spot_size=R(24);s.spot_blend=.35;s.shadow_soft_size=.12;o=link(bpy.data.objects.new('sh',s));o.location=(5.0,y+2.4,7.3);o.rotation_euler=(Vector((-1.6,y-1,0))-o.location).to_track_quat('-Z','Y').to_euler()
        area((0,5.8,7),(0,-3,1),560,5,(1,.88,.7));area((0,-13,7),(0,-17,2),500,3,(1,.86,.62))
    folk([(-2.4,-11.8,0),(2.0,-12.6,0),(-1.6,-13,.0)],3,('stand','woman'),(150,210),[(.62,.56,.45),(.40,.33,.22)]);cam();return dict(ld='l' if night else 'r',fx=['motes'],flick=night)
def prison():
    dark((.010,.014,.024),1.);st=stone((.10,.085,.07),(.27,.23,.19),1.,1.4);me=blocks(-6,6,-4.4,5.2,st,lambda x,z:abs(x-1.5)<.55 and abs(z-3.1)<.45,3,.9,.45,.8);floor(ground((.05,.042,.032),(.17,.14,.105),.75,.9,1.4,.15),-9)
    for s in(-1,1):
        n0=set(bpy.data.objects);blocks(-6,6,0,5.2,st,None,4+s,.9,.45,.6);g=grp((s*3.7,0,0),90)
        for o in set(bpy.data.objects)-n0-{g}:o.parent=g
    cube((0,-1,5.4),(9,12,.5),st,bev=0);ir=flat('iron',(.045,.04,.038),.45,Metallic=.8)
    for k in range(4):rod((1.5-.36+k*.24,-4.2,2.6),(1.5-.36+k*.24,-4.2,3.6),.024,ir,n=10)
    for s,x in((1,-1.5),(1,2.7)):
        for k in range(9):bpy.ops.mesh.primitive_torus_add(major_radius=.055,minor_radius=.012,location=(x+.02*(k%2),-3.93,2.0-k*.085),rotation=(R(90),0,R(90*(k%2))));bpy.context.object.data.materials.append(ir)
    rg=np.random.default_rng(3);S=[]
    for i in range(3600):c=A([rg.normal(-1.6,1.3),rg.normal(-2.2,1.),.02+rg.random()*.05]);d=rg.normal(0,1,3)*A([1,1,.25]);d/=np.linalg.norm(d);l=rg.uniform(.07,.2);S.append(np.array([c-d*l/2,c,c+d*l/2]))
    curves('straw',S,.0028,flat('straw',(.36,.25,.10)));s=bpy.data.lights.new('m','SPOT');s.energy=15000;s.color=(.78,.87,1);s.spot_size=R(20);s.shadow_soft_size=.08;o=link(bpy.data.objects.new('m',s));o.location=(4.4,-10,8.);o.rotation_euler=(Vector((.2,-.6,0))-o.location).to_track_quat('-Z','Y').to_euler();torch((-2.3,-3.85,2.1),26);area((-2.5,6,3),(0,-1,1),60,3,(.55,.65,1));cam();return dict(ld='r',fx=['motes','shaft'],shaft=((1.5,-4.4,3.1),(.2,-.6,0)))
def heaven():
    S=bpy.context.scene;sky([(0,(1.5,1.0,.55)),(.1,(1.0,.70,.48)),(.35,(.36,.44,.66)),(1,(.10,.20,.48))],(0,-1,.30),(1,.74,.44),4.2,(1.9,1.25,.8),(.62,.60,.66),(.40,.62),((1,.80,.5),9,1.1),((1,.9,.7),160,4.),1.)
    f=lambda x,y:-.15+1.1*(fbm(x*.33,y*.33,7)-.5)*np.clip(np.hypot(x,y)/4,.12,1)+np.clip((-y-8)/40,0,1)*5*(fbm(x*.10,y*.10,6)-.35)+np.clip((np.abs(x)-3)/9,0,1)*2.6*fbm(x*.3,y*.3,6);g=lvl(f);m,t,b=mat('cl',Roughness=1.);b.inputs['Base Color'].default_value=(.72,.68,.68,1);b.inputs['Subsurface Weight'].default_value=1.;b.inputs['Subsurface Radius'].default_value=(.6,.5,.45);b.inputs['Subsurface Scale'].default_value=.6;tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',i={'Scale':2.6,'Detail':14,'Roughness':.62});t.links.new(tc.outputs['Object'],n.inputs[0]);bp=N(t,'ShaderNodeBump',i={'Strength':.55,'Distance':.5});t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);terrain(g,m,70,7,-140);cam(1.5,1.6);return dict(ld='b',fx=['shaft','motes'],shaft=((0,-30,16),(0,-3,0)))
P_=lambda f,**k:(lambda:f(**k))
PL=dict(desert_day=P_(desert),desert_eve=P_(desert,eve=1),desert_night=P_(desert,night=1),field_day=P_(field),field_eve=P_(field,eve=1),field_night=P_(field,night=1),pasture_day=P_(pasture),pasture_dawn=P_(pasture,dawn=1),pasture_night=P_(pasture,night=1),garden_day=P_(garden),garden_eve=P_(garden,eve=1),mount_day=P_(mount),mount_eve=P_(mount,eve=1),mount_storm=P_(mount,storm=1),shore_day=P_(shore),shore_eve=P_(shore,eve=1),shore_night=P_(shore,night=1),river_day=river,road_day=P_(road),road_eve=P_(road,eve=1),street_day=P_(street),street_eve=P_(street,eve=1),street_night=P_(street,night=1),gate_day=P_(citygate),gate_eve=P_(citygate,eve=1),camp_day=P_(camp),camp_eve=P_(camp,eve=1),camp_night=P_(camp,night=1),battle_eve=battle,ruins_eve=ruins,palace_day=P_(palace),palace_night=P_(palace,night=1),room_day=P_(room,night=0),room_night=P_(room),temple_day=P_(temple),temple_night=P_(temple,night=1),prison_night=prison,heaven_day=heaven)
FIRE=[];EXP=dict(prison_night=1.5,heaven_day=-.75,room_day=1.0,mount_storm=-.15,palace_day=.1,temple_day=.05,street_night=.7,camp_night=.5,garden_eve=.75,pasture_night=.75,field_night=.75,desert_night=.75,ruins_eve=.5,room_night=.6)
if __name__=='__main__':
    d='-d' in sys.argv;N_=[x for x in sys.argv[1:] if x[0]!='-'];
    for k in(N_ or PL):
        out=os.path.abspath(f'plates/{"d_" if d else ""}{k}.png')
        if os.path.exists(out) and not d:continue
        try:
            t0=time.time();S=start();FIRE.clear();_TR.clear();r=PL[k]();
            if S.world is None:dark()
            S.render.resolution_x,S.render.resolution_y=(360,320) if d else(W2,H2);S.cycles.samples=20 if d else 26;S.view_settings.look='AgX - Punchy';S.view_settings.exposure=EXP.get(k,.30);vl=S.view_layers[0];I=S.render.image_settings;I.file_format='PNG';S.render.filepath=out;M=dict(ld={'l':'r','r':'l','b':'b'}[r['ld']],fx=r.get('fx',[]),flick=r.get('flick',0),fire=[],hy=round(proj((0,-4000,1.45))[1],4),foot=proj((0,0,0))[1],head=proj((0,0,1.75))[1])
            for x,y,z,h in FIRE:a=proj((x,y,z));b=proj((x,y,z+h));M['fire'].append([a[0],a[1],round(a[1]-b[1],4)])
            if 'shaft' in r:M['shaft']=[proj(q)[:2] for q in r['shaft']]
            t1=time.time();bpy.ops.render.render(write_still=True);json.dump(M,open(out[:-3]+'json','w'));print('PLATE',k,round(t1-t0),round(time.time()-t1),flush=True)
        except Exception:print('FAIL',k,traceback.format_exc()[-700:],flush=True)
