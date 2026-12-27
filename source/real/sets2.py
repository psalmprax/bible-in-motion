from lib import *
from lib import _LB
SW=lambda i,k=1,p=0.:math.sin(2*math.pi*k*i/NS+p)
A=np.array
DESERT=((.30,.17,.085),(.52,.34,.19))
def crowd(pts,seed=1,kinds=('stand','woman'),rz=0,sc=1.,cols=None):
    rg=random.Random(seed);cols=cols or[(.30,.22,.14),(.16,.10,.07),(.40,.33,.22),(.09,.12,.16),(.24,.09,.06),(.35,.28,.12)]
    for p in pts:person(rg.choice(kinds),p,rz+rg.uniform(-30,30),rg.choice(cols),rg.choice(cols),hi=False,sc=sc*rg.uniform(.92,1.05))
def noah():
    s,ht=sea(3.4,17,95,2.,7,(.006,.018,.022),.22,1.3,5,18);sky([(0,(.13,.15,.16)),(.2,(.07,.085,.10)),(1,(.02,.027,.035))],(.9,-.35,.5),(.62,.74,.9),2.2,(.30,.33,.36),(.018,.022,.028),(.30,.62),((.5,.6,.7),6,.10),((.6,.7,.8),60,.10),1.3,12,.8,.10)
    wd=wood((.022,.012,.006),(.15,.085,.045),(.10,1.4,2.6),.8);V=[];F=[];nu,nv=60,16;L,Wd,HH=46,5.6,8
    for i in range(nu+1):
        u=i/nu*2-1;w=Wd*(1-abs(u)**5)**.6+.05
        for j in range(-nv,nv+1):a=j/nv;V.append((u*L/2*(1+.05*abs(a)),w*math.copysign(abs(a)**.45,a),HH*abs(a)**2.4+1.2*abs(u)**4*abs(a)-3))
    M=2*nv+1
    for i in range(nu):
        for j in range(M-1):F.append((i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1))
        F.append((i*M,i*M+M-1,(i+1)*M+M-1,(i+1)*M))
    h=mesh('ark',V,F,wd)
    def box(c,d):bpy.ops.mesh.primitive_cube_add(size=1,location=c,scale=d);o=bpy.context.object;o.data.materials.append(wd);o.parent=h;return o
    box((0,0,6.6),(36,7.6,3.6));RV=[(-19.5,-4.8,8.2),(19.5,-4.8,8.2),(19.5,4.8,8.2),(-19.5,4.8,8.2),(-19,0,11.),(19,0,11.)];o=mesh('roof',RV,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],wd,False);o.parent=h
    lm=emis((1,.45,.14),9)
    for i in range(9):
        x=-15.6+i*3.9
        for y in(-3.84,3.84):bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,6.9),scale=(1.0,.05,.95));q=bpy.context.object;q.data.materials.append(lm if i in(1,2,4,6,7) else wd);q.parent=h
    for i in range(22):
        x=-21+i*2
        rod((x,5.55*(1-abs(x/23)**5)**.6+.1,4.9),(x,3.6*(1-abs(x/23)**5)**.6,-1),.16,wd,parent=h,n=8)
    h.location=(-1,-78,ht(-1,-78)+1.3);h.rotation_euler=(R(5),R(-8),R(38));hz0=h.location.z
    def rock(i):h.rotation_euler=(R(4+3.2*SW(i,2,.5)),R(-3+7*SW(i)),R(38+1.2*SW(i,1,1)));h.location.z=hz0+1.5*SW(i,1,1.9)
    anim(rock,h,*h.children);cz=max(ht(3,8),ht(3,5),ht(2,0),ht(1,-6))+2.1;area((40,-20,40),(0,-78,5),52000,30,(.6,.72,.9));camera((3,8,cz),(-1.5,-78,cz+5.5),34);return dict(fx=['clouds','rain','flash'],sea=1)
def bush():
    fn=lambda x,y:1.1*(fbm(x*.09,y*.09,5)-.5)+.22*(fbm(x*.7,y*.7,5)-.5)+np.clip((-y-22)/60,0,1)**1.3*46*fbm(x*.028+3,y*.028,7,ridge=True)
    terrain(fn,ground(*DESERT,.95,.7),90,7,-150);rocks(fn,ground((.16,.09,.05),(.34,.21,.13),.9,.8,2,name='rock'),130,(-7,7,-14,4),.05,.55,3)
    sky([(0,(.62,.24,.12)),(.08,(.33,.15,.13)),(.25,(.085,.075,.13)),(1,(.012,.02,.055))],(.9,-.6,.12),(1,.42,.22),1.5,(.9,.26,.16),(.05,.035,.06),(.46,.66),((1,.3,.12),7,.22),((1,.4,.2),100,.1),1.7)
    bx,by=-.62,-2.35;bz=float(fn(A([bx]),A([by]))[0]);rg=np.random.default_rng(5);SG=[];LV=[];LF=[]
    def br(p,d,l,r,k):
        pts=[p]
        for i in range(6):d=d+rg.normal(0,.16,3)+A([0,0,.05]);d/=np.linalg.norm(d);p=p+d*l/6;pts.append(p)
        SG.append(np.array(pts))
        if k>0:
            for _ in range(5 if k>1 else 4):br(pts[rg.integers(3,7)],d+rg.normal(0,.6,3),l*.62,r,k-1)
        else:
            for q in pts[2:]:
                for _ in range(2):
                    a=q+rg.normal(0,.02,3);e=rg.normal(0,1,3);e/=np.linalg.norm(e);f=np.cross(e,rg.normal(0,1,3));f/=np.linalg.norm(f);z=len(LV);LV.extend([a,a+e*.022+f*.008,a+e*.045,a+e*.022-f*.008]);LF.append((z,z+1,z+2,z+3))
    for i in range(15):a=rg.uniform(0,6.28);br(A([bx+.05*math.cos(a),by+.05*math.sin(a),bz-.05]),A([math.cos(a)*.75,math.sin(a)*.75,1.]),.62,.01,2)
    curves('twigs',SG,.0065,wood());lm,t,b=mat('leaf',Roughness=.55);b.inputs['Base Color'].default_value=(.055,.075,.022,1);b.inputs['Subsurface Weight'].default_value=.3;mesh('leaves',LV,LF,lm,False)
    for z,e in((.35,42),(.75,55),(1.05,26)):glow((bx,by,bz+z),e,(1,.40,.11),.16)
    mx,my=.66,-.25;P=person('stand',(mx,my,float(fn(A([mx]),A([my]))[0])),14,(.42,.33,.21),(.13,.075,.045),dict(L=.24,w=(.12,.06,-.03),mel=(.25,.1)));staff(P,'L');area((3,5,3.5),(0,0,1),150,3,(.5,.6,1));camera((.95,3.9,1.55),(.05,-1.2,.92),41,4.3,3.2)
    return dict(fire=[(bx,by,bz+.02,1.45)],fx=['clouds','embers'],flick=1)
def redsea():
    fn=lambda x,y:.18*(fbm(x*.5,y*.5,5)-.5)+.05*(fbm(x*3,y*3,4)-.5)+np.clip((np.abs(x)-4.5)/4,0,1)**2*1.2
    g=ground((.055,.042,.03),(.17,.125,.08),.55,.7,1.3,.25);terrain(fn,g,14,7,-120);rocks(fn,ground((.07,.06,.05),(.2,.16,.12),.5,.8,2,.3,name='rock'),160,(-6,6,-40,3),.04,.4,3)
    wm=water_mat((.004,.05,.055),.55,1.3,False,.05);t=wm.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;tc=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping',i={'Scale':(1.6,1.6,.42)});L(tc.outputs['Object'],mp.inputs[0]);n=N(t,'ShaderNodeTexNoise',i={'Scale':1.6,'Detail':13,'Roughness':.68});L(mp.outputs[0],n.inputs[0]);sp=N(t,'ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sp.inputs[0]);zz=N(t,'ShaderNodeMapRange',i={1:1.,2:13.,3:.56,4:.36});L(sp.outputs[2],zz.inputs[0]);gt=N(t,'ShaderNodeMath',operation='SUBTRACT');L(n.outputs[0],gt.inputs[0]);L(zz.outputs[0],gt.inputs[1]);mr=N(t,'ShaderNodeMapRange',i={1:.0,2:.16});L(gt.outputs[0],mr.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.012,.16,.17,1);mx.inputs[7].default_value=(.74,.82,.82,1);el=N(t,'ShaderNodeMapRange',i={1:0.,2:14.,3:.02,4:.34});L(sp.outputs[2],el.inputs[0]);L(el.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(.03,.50,.50,1);L(mr.outputs[0],mx.inputs[0]);L(mx.outputs[2],b.inputs['Base Color']);rr=N(t,'ShaderNodeMapRange',i={3:.06,4:.75});L(mr.outputs[0],rr.inputs[0]);L(rr.outputs[0],b.inputs['Roughness']);b.inputs['Subsurface Weight'].default_value=.0
    for sd in(-1,1):
        ny,nz=420,150;v=np.linspace(0,1,ny);y=9-(np.sinh(v*3.2)/math.sinh(3.2))*130;w=np.linspace(0,1,nz);Y,Wz=np.meshgrid(y,w);z=Wz*13.5;q=fbm(Y*.16+sd*9,z*.16,4,sd*.3)-.5;q2=fbm(Y*1.4,z*.5+sd,5)-.5;x=sd*(5.6-1.0*np.sin(Wz*2.6)+1.8*Wz**3+q*2.6+q2*.55);z2=z+(Wz**2)*(fbm(Y*.35,Y*0+sd*4,5)-.5)*5
        # the crest curls and falls away behind
        k=np.clip((Wz-.86)/.14,0,1);x=x+sd*k**2*7;z2=z2+k*.6-k**2*1.2;V=np.stack([x,Y,z2],-1).reshape(-1,3);i=np.arange(nz-1)[:,None]*ny+np.arange(ny-1)[None];F=np.stack([i,i+1,i+ny+1,i+ny],-1).reshape(-1,4);o=mesh('wall',V.tolist(),(F if sd>0 else F[:,::-1]).tolist(),wm);o.pass_index=1
    sky([(0,(.85,.48,.25)),(.08,(.45,.33,.28)),(.3,(.17,.22,.30)),(1,(.03,.055,.10))],(-.05,-1,.24),(1,.72,.45),3.,(1.7,.9,.5),(.09,.085,.10),(.42,.62),((1,.6,.3),10,.9),((1,.8,.5),200,2.4),1.1)
    rg=random.Random(4);CO=[(.30,.22,.14),(.16,.10,.07),(.40,.33,.22),(.09,.12,.17),(.26,.09,.06),(.36,.28,.12)]
    for c in range(8):
        x=-2.3+c*.62+rg.uniform(-.12,.12);y0=-6.2-rg.uniform(0,3.2);a,b_=rg.choice(CO),rg.choice(CO);sc=rg.uniform(.9,1.04);p0=rg.randrange(NS)
        for k in range(9 if c%2 else 7):
            P=person('walk',(x,y0-k*3.3,.03),rg.uniform(-3,3),a,b_,hi=False,sc=sc);P['ph']=p0;rt=P['root'];yy=rt.location.y;anim(lambda i,rt=rt,yy=yy:setattr(rt.location,'y',yy-3.3*i/NS),rt)
    P=person('raise_',(.25,-.2,float(fn(A([.25]),A([-.2]))[0])),0,(.44,.36,.24),(.20,.035,.025),dict(L=.30,w=(.2,.14,-.02),mel=(.12,.05)));staff(P,'R',1.9);area((2,6,4),(0,0,1),130,4,(.6,.75,1));camera((.35,5.0,1.25),(.05,-3,2.05),38,5.2,4);return dict(fx=['wallwater','clouds','spray'],amp=1.)
def blocks(x0,x1,y,z1,m,miss=None,seed=1,bw=1.5,bh=.75,d=1.6):
    rg=np.random.default_rng(seed);bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;q=o.modifiers.new('b','BEVEL');q.width=.035;q.segments=2;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='b');me=o.data;me.materials.append(m);bpy.data.objects.remove(o);k=0;z=bh/2
    while z<z1:
        x=x0+(bw/2 if k%2 else 0)
        while x<x1:
            if not(miss and miss(x,z)):p=link(bpy.data.objects.new('block',me));p.location=(x+rg.normal(0,.012),y+rg.normal(0,.05),z);p.scale=(bw*.985,d,bh*.975);p.rotation_euler=(rg.normal(0,.008),rg.normal(0,.008),rg.normal(0,.012))
            x+=bw
        z+=bh;k+=1
    return me
def stone(c1=(.24,.17,.11),c2=(.50,.38,.26),b=.8,sc=1.6):return ground(c1,c2,.95,b,sc,name='stone')
def fall(me,rg,i):
    o=link(bpy.data.objects.new('flying',me));x=rg.normal(-3.4,2.7);z0=min(10.6,5.2+.62*abs(x+3.4)**1.15+rg.uniform(-.6,1.4));y=-28.6;vx,vy=rg.normal(0,1.1),rg.uniform(1.6,4.6);sc=A([1.35,1.2,.72])*rg.uniform(.35,.95);sp=rg.uniform(-2.4,2.4,3);ph=rg.random()
    def f(j):
        t=((j/NS+ph)%1.)*1.25;z=z0+.7*t-9.*t*t*.62;o.location=(x+vx*t,y+vy*t,max(z,.15));o.rotation_euler=tuple(sp*t*1.6);g=min(1.,t*9)*(1. if z>-.6 else max(.001,1+(z+.6)*.5));o.scale=tuple(sc*max(.001,g))
    anim(f,o);f(0)
def jericho():
    fn=lambda x,y:.35*(fbm(x*.14,y*.14,5)-.5)+.08*(fbm(x*1.3,y*1.3,4)-.5);terrain(fn,ground((.26,.16,.09),(.50,.36,.22),.95,.6),90,7,-150);st=stone();rg=np.random.default_rng(3)
    gap=lambda x,z:z>11.-7.4*math.exp(-((x+3.4)/4.6)**2)+1.2*math.sin(x*1.9)+.6*math.sin(x*4.1)
    me=blocks(-34,34,-30,11.4,st,gap,2)
    for tx in(-13,9.5):
        for zz,yy in((1,-28.4),):blocks(tx-3,tx+3,yy,14.2,st,lambda x,z:z>13.4 and int((x+99)/1.5)%2==0,int(tx)+40,1.5,.75,4.6)
    for i in range(190):
        a=rg.normal(-3.4,3.6);b=abs(rg.normal(0,1.));y=-28.5+b*5.2;h=max(0,2.6*math.exp(-((a+3.4)/3.6)**2)*(1-b/2.4));o=link(bpy.data.objects.new('fallen',me));o.location=(a,y,h*rg.random()+.25);o.scale=tuple(A([1.4,1.2,.72])*rg.uniform(.45,1.));o.rotation_euler=tuple(rg.uniform(-3,3,3))
    for i in range(44):fall(me,rg,i)
    wd=wood();rb=random.Random(5)
    for i in range(34):
        x=(i%17-8)*1.35+rb.uniform(-.4,.4);y=-9-(i//17)*2.2+rb.uniform(-.7,.7)
        if abs(x-1.0)<1.2:continue
        person('raise_' if i%3!=1 else 'stand',(x,y,0),rb.uniform(-25,25),(.25,.10,.06) if i%3 else (.32,.24,.15),(.16,.05,.04),hi=False);None
    sky([(0,(1.15,.60,.28)),(.07,(.72,.42,.28)),(.25,(.22,.22,.29)),(1,(.035,.07,.15))],(.42,-1,.17),(1,.62,.34),4.2,(1.9,.85,.42),(.11,.09,.11),(.45,.65),((1,.5,.2),10,.7),((1,.7,.4),220,2.),1.)
    P=person('stand',(.72,-.1,float(fn(A([.72]),A([-.1]))[0])),16,(.20,.10,.065),(.17,.022,.02),dict(L=.17,w=(.05,.02,-.05),mel=(.9,.4)));area((3,6,4),(0,0,1),190,4,(.7,.8,1));camera((1.05,4.4,1.5),(-.35,-6,2.0),40,4.6,3.5);return dict(fx=['clouds','dust'],dust=(-3.4,-27,3.))
def david():
    fn=lambda x,y:1.0*(fbm(x*.07,y*.07,5)-.5)+.12*(fbm(x*1.1,y*1.1,5)-.5)+np.clip((np.abs(x+.5)-9)/26,0,1)**1.4*17*(.6+.8*fbm(x*.06,y*.06,5))+np.clip((-y-45)/70,0,1)**1.2*26*fbm(x*.03+5,y*.03,6,ridge=True)
    terrain(fn,ground((.17,.13,.06),(.40,.31,.17),.95,.7),90,7,-170);rocks(fn,ground((.17,.13,.10),(.38,.31,.24),.9,.8,2,name='rock'),150,(-8,8,-24,3.5),.04,.6,6);grass(fn,26000,(-9,9,4.2,-24),.22,(.16,.13,.05),(.34,.29,.13))
    z=lambda x,y:float(fn(A([x]),A([y]))[0]);br,t,b=mat('bronze',Metallic=1.,Roughness=.34);b.inputs['Base Color'].default_value=(.50,.27,.10,1);wd=wood()
    gx,gy=-2.35,-8.6;G=person('stand',(gx,gy,z(gx,gy)),188,(.16,.075,.045),(.10,.012,.012),sc=1.72);k=1.72;zg=z(gx,gy)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=.135*k,location=(gx,gy,zg+1.70*k));hl=bpy.context.object;hl.scale=(.86,1.05,1.12);hl.data.materials.append(br);hl.data.shade_smooth()
    for v in hl.data.vertices:
        if v.co.z<0 and v.co.y>.03:v.co.y*=.45
    follow(hl,G,'head',k);pl=rod((gx,gy-.0,zg+1.82*k),(gx,gy+.05,zg+2.0*k),.03*k,br,.05*k);follow(pl,G,'head',k);bpy.ops.mesh.primitive_uv_sphere_add(radius=.44*k,location=(gx+.40*k,gy+.44*k,zg+.98*k));sh=bpy.context.object;sh.scale=(1,.16,1);follow(sh,G,'handL',.8);sh.data.materials.append(br);sh.data.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.30*k,location=(gx,gy+.10*k,zg+1.18*k));ch=bpy.context.object;ch.scale=(.80,.55,1.05);ch.data.materials.append(br);ch.data.shade_smooth();follow(rod((gx-.52*k,gy+.18*k,zg),(gx-.50*k,gy+.15*k,zg+2.25*k),.035*k,wd),G,'handR',.7);follow(rod((gx-.50*k,gy+.15*k,zg+2.25*k),(gx-.50*k,gy+.15*k,zg+2.5*k),.075*k,br,0.),G,'handR',.7)
    area((-6,3,6),(gx,gy,2),500,3,(1,.85,.65));rb=random.Random(2)
    for i in range(46):
        x=-15+i*.66+rb.uniform(-.25,.25);y=-31+rb.uniform(-2.5,2.5);person('stand',(x,y,z(x,y)),180,(.20,.08,.05),(.12,.03,.03),hi=False);rod((x+.4,y,z(x,y)),(x+.44,y,z(x,y)+2.7),.022,wd,n=6)
    sky([(0,(.85,.62,.42)),(.1,(.42,.42,.46)),(.35,(.11,.19,.33)),(1,(.03,.07,.17))],(.75,-.75,.42),(1,.80,.56),4.,(1.5,1.1,.8),(.16,.16,.19),(.47,.66),((1,.7,.4),8,.4),((1,.8,.6),200,1.),1.)
    P=person('sling',(.72,-.1,z(.72,-.1)),10,(.50,.42,.29),(.3,.2,.1),dict(L=.12,w=(.03,.02,-.03),mel=(.75,.75)));
    area((3,6,4),(0,0,1),150,4,(.7,.82,1));camera((1.25,4.7,1.05),(-.62,-5,1.62),37,4.9,3.2);return dict(fx=['clouds','motes','sling'],hand=P)
def rockwall(fn2,x0,x1,z0,z1,m,nx=360,nz=360,flip=False):
    x=np.linspace(x0,x1,nx);z=np.linspace(z0,z1,nz);X,Z=np.meshgrid(x,z);Y=fn2(X,Z);V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(nz-1)[:,None]*nx+np.arange(nx-1)[None];F=np.stack([i,i+1,i+nx+1,i+nx],-1).reshape(-1,4);return mesh('rockwall',V.tolist(),F.tolist(),m)
def furnace():
    st=stone((.05,.035,.028),(.17,.115,.085),.9,1.5);dark((.012,.008,.008));me=blocks(-5,5,-6.4,9,st,None,3,1.0,.55,1.)
    # an arch in a thick wall, with the fire room beyond
    arch=lambda x,z:abs(x)<1.75 and z<2.9+math.sqrt(max(0,1.75**2-x*x));blocks(-6,6,-1.8,9,st,arch,4,.8,.42,.9)
    for i in range(17):
        a=math.pi*i/16;o=link(bpy.data.objects.new('v',me));o.location=(1.98*math.cos(a),-1.4,2.9+1.98*math.sin(a));o.scale=(.5,1.1,.40);o.rotation_euler=(0,math.pi-a,0)
    fl=ground((.03,.022,.018),(.13,.09,.07),.6,.7,1.6,.3);terrain(lambda x,y:.05*(fbm(x*1.2,y*1.2,5)-.5),fl,7,7,-8,200,200);rg=np.random.default_rng(1);co=ground((.004,.004,.004),(.03,.025,.022),.9,1.,5,name='coal');t=co.node_tree;b=t.nodes['Principled BSDF'];n=N(t,'ShaderNodeTexNoise',i={'Scale':7,'Detail':6});r=N(t,'ShaderNodeMapRange',i={1:.56,2:.80,4:5.});t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.18,.02,1)
    rocks(lambda x,y:x*0,co,260,(-2.4,2.4,-5.6,-2.4),.06,.22,4)
    for x,y,c in((-.78,-3.9,(.35,.27,.17)),(-.02,-3.5,(.24,.13,.08)),(.72,-3.95,(.30,.30,.24))):person('stand',(x,y,.02),180+x*22,c,(.2,.1,.06),dict(L=.13,w=(.02,.0,-.04),mel=(.9,.4),n=7000,rr=1.4),frame=int(9+x*5)%48)
    w=person('raise_',(-.12,-4.75,.02),180,(.9,.88,.8),(.9,.86,.75),dict(L=.3,w=(.05,.0,-.03),mel=(.5,.5),n=7000),sc=1.12,frame=0)
    for p in w['parts'].values():p.material_slots[0].material=emis((1,.86,.62),2.6 if p.name.startswith('F_coll') is False else 1.5)
    for p in((-1.2,-5.2,1.2),(1.2,-5.2,1.3),(0,-5.7,2.4),(-1.3,-3.,.5),(1.3,-3.,.5)):glow(p,150,(1,.36,.08),.35)
    # the king, dark against the fire
    K=person('stand',(.98,1.15,.02),12,(.02,.035,.06),(.05,.02,.08),dict(L=.24,w=(.03,.02,-.05),mel=(.95,.3)),frame=20);CR=[];gd,t,b=mat('gold',Metallic=1.,Roughness=.28);b.inputs['Base Color'].default_value=(.75,.45,.12,1);hz=1.70
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.108,depth=.06,location=(K['loop']['head'][K['ph']][0]*math.cos(R(12))+.98,1.13,1.74),end_fill_type='NOTHING');c=bpy.context.object;c.data.materials.append(gd);c.modifiers.new('s','SOLIDIFY').thickness=.006;follow(c,K,'head')
    for i in range(10):a=i*.628;rod((.98+.108*math.sin(a),1.13+.108*math.cos(a),1.76),(.98+.115*math.sin(a),1.13+.115*math.cos(a),1.84),.016,gd,.002,n=8);follow(bpy.context.object,K,'head')
    area((2.5,5,4),(1,1,1),35,3,(.35,.45,.9));camera((.72,4.3,1.55),(-.05,-2.6,1.72),36,5.,4);return dict(fire=[(-1.45,-4.9,.0,2.6),(1.35,-4.9,.0,2.8),(-.45,-5.5,0,3.4),(.55,-5.4,0,3.1),(-1.0,-2.75,0,1.0),(1.0,-2.7,0,1.05)],fx=['embers','heat'],flick=1,veil=(-3.2))
def lion(loc,rz,sc=1.,lie=True,seed=1):
    EL=[]
    def e(p,s,rot=(0,0,0)):EL.append((p,s,rot))
    # a lying lion: body along y, head towards -y
    for y,rx,rh,h in((-.42,.205,.25,.37),(-.18,.20,.235,.35),(.06,.195,.225,.335),(.30,.205,.23,.33),(.50,.20,.215,.31)):e((0,y,h),(rx,.24,rh))
    e((0,-.58,.50),(.165,.19,.21));e((0,-.72,.66),(.135,.17,.16));e((0,-.84,.775),(.118,.125,.115));e((0,-.80,.835),(.105,.11,.075));e((0,-.955,.735),(.068,.095,.058));e((0,-1.00,.69),(.055,.065,.038));e((0,-.93,.795),(.04,.10,.03))
    for s in(-1,1):
        e((s*.098,-.76,.895),(.036,.018,.042));e((s*.055,-.965,.715),(.040,.055,.038));e((s*.155,-.50,.30),(.095,.15,.21));e((s*.165,-.62,.14),(.06,.09,.10));e((s*.165,-.82,.065),(.052,.24,.048));e((s*.165,-1.06,.055),(.064,.085,.050))
        e((s*.185,.42,.27),(.13,.23,.225));e((s*.235,.30,.12),(.085,.17,.10));e((s*.27,.16,.05),(.05,.20,.042));e((s*.27,-.02,.045),(.055,.08,.040))
    for i in range(15):a=i/14;e((.10+.36*math.sin(a*2.3),.64+.16*math.sin(a*3.1)-.18*a,.10-.055*min(1,a*3)),(.030,.045,.028))
    V=[];F=[];nu,nv=20,14
    for p,sz,_ in EL:
        b=len(V)
        for a in range(nv+1):
            for c in range(nu):t=math.pi*a/nv;f=6.28318*c/nu;V.append((p[0]+sz[0]*math.sin(t)*math.cos(f),p[1]+sz[1]*math.sin(t)*math.sin(f),p[2]+sz[2]*math.cos(t)))
        for a in range(nv):
            for c in range(nu):F.append((b+a*nu+c,b+a*nu+(c+1)%nu,b+(a+1)*nu+(c+1)%nu,b+(a+1)*nu+c))
    o=mesh('lion',V,F);q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.013;q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=9
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);me.shade_smooth();m,t,b=mat('hide',Roughness=.8);b.inputs['Base Color'].default_value=(.27,.155,.065,1);me.materials.clear();me.materials.append(m);o=link(bpy.data.objects.new('lion',me));rt=link(bpy.data.objects.new('lr',None));o.parent=rt
    vs=np.array([v.co[:] for v in me.vertices]);ps=me.polygons;ar=np.array([p.area for p in ps]);cen=np.array([p.center[:] for p in ps]);nor=np.array([p.normal[:] for p in ps]);rg=np.random.default_rng(seed)
    def fur(mask,n,L,rad,mel,dr,k=5,curl=.12):
        w=ar*mask;i=rg.choice(len(ps),n,p=w/w.sum());S=[]
        for j in i:
            v=[vs[q] for q in ps[j].vertices];r=rg.random(len(v));r/=r.sum();p=sum(a*b for a,b in zip(v,r));d=nor[j]*.9+dr(p)+rg.normal(0,.12,3);l=L*(.6+.7*rg.random());cl=np.array(noise.noise_vector(Vector(p)*11));pts=[p]
            for s in range(k):d=d/np.linalg.norm(d)+dr(p)*.45+A([0,0,-.10])+cl*curl;d/=np.linalg.norm(d);p=p+d*l/k;pts.append(p)
            S.append(np.array(pts))
        h=bpy.data.materials.new('fur');h.use_nodes=True;t=h.node_tree;t.nodes.clear();q=N(t,'ShaderNodeBsdfHairPrincipled',parametrization='MELANIN');q.inputs['Melanin'].default_value=mel[0];q.inputs['Melanin Redness'].default_value=mel[1];q.inputs['Roughness'].default_value=.4;q.inputs['Random Color'].default_value=.3;u=N(t,'ShaderNodeOutputMaterial');t.links.new(q.outputs[0],u.inputs[0]);c=curves('fur',S,rad,h);c.parent=rt
    face=(cen[:,1]<-.80)&(cen[:,2]>.60);back=lambda p:A([0,1.,0]);fur(~face|(cen[:,2]>.0),42000,.028,.0011,(.17,.75),back,3,.05)
    mane=(cen[:,1]<-.44)&(cen[:,1]>-.83)&(cen[:,2]>.30)&~((cen[:,1]<-.79)&(cen[:,2]<.88)&(np.abs(cen[:,0])<.105)&(cen[:,2]>.66))&~((np.abs(cen[:,0])>.07)&(cen[:,2]>.875)&(cen[:,1]<-.74));fur(mane,20000,.15,.0012,(.58,.8),lambda p:A([p[0]*1.4,.95,(p[2]-.74)*1.3-.25]),7,.16)
    ey=emis((1,.62,.18),.8);nz,t,b=mat('nose',Roughness=.35);b.inputs['Base Color'].default_value=(.02,.012,.01,1)
    for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.017,location=(s*.058,-.935,.812));q=bpy.context.object;q.data.materials.append(ey);q.parent=rt
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(0,-1.043,.752));q=bpy.context.object;q.scale=(1.1,.7,.7);q.data.materials.append(nz);q.parent=rt;rt.location=loc;rt.rotation_euler=(0,0,R(rz));rt.scale=(sc,)*3;pt=rg.uniform(0,6)
    def bend(p,i):
        q=p.copy();y,x,z=p[:,1],p[:,0],p[:,2];br=.022*SW(i,2,pt);w=np.exp(-((y-.0)/.45)**2)*(z>.12);q[:,0]=x*(1+br*w);q[:,2]=z*(1+br*.6*w)
        k=np.clip((-.50-y)/.26,0,1)*np.clip((z-.32)/.22,0,1);k=k*k*(3-2*k);a=k*(.30*SW(i,1,pt)+.10*SW(i,2,pt+1));b=k*.13*SW(i,1,pt+2.1);dx,dy=q[:,0],y+.58;q[:,0]=dx*np.cos(a)-dy*np.sin(a);q[:,1]=dx*np.sin(a)+dy*np.cos(a)-.58;dz,dy=q[:,2]-.52,q[:,1]+.58;q[:,2]=.52+dz*np.cos(b)-dy*np.sin(b);q[:,1]=-.58+dz*np.sin(b)+dy*np.cos(b)
        t=np.clip((y-.58)/.2,0,1)*(z<.2);q[:,0]+=t*.09*SW(i,2,pt+x[0]);q[:,2]+=t*.05*(1+SW(i,3,pt));return q
    KP=[]
    for c in rt.children:
        if c.type=='MESH' and len(c.data.vertices)>2000:a=np.empty(len(c.data.vertices)*3,np.float32);c.data.vertices.foreach_get('co',a);KP.append((c,'v',a.reshape(-1,3)))
        elif c.type=='CURVES':n_=len(c.data.points);a=np.empty(n_*3,np.float32);c.data.position_data.foreach_get('vector',a);KP.append((c,'c',a.reshape(-1,3)))
        else:KP.append((c,'o',np.array([c.location[:]],np.float32)))
    def f(i):
        for c,k,a in KP:
            b=bend(a.astype(np.float64),i).astype(np.float32)
            if k=='v':c.data.vertices.foreach_set('co',b.ravel());c.data.update()
            elif k=='c':c.data.position_data.foreach_set('vector',b.ravel());c.data.update_tag()
            else:c.location=b[0]
    anim(f,*rt.children);return rt
def den():
    dark((.010,.014,.022));st=ground((.05,.042,.036),(.17,.145,.12),.9,.9,1.2,name='cave');terrain(lambda x,y:.10*(fbm(x*.8,y*.8,5)-.5),ground((.06,.045,.032),(.20,.155,.11),.95,.7,1.6),8,7,-9,240,240)
    r=lambda X,Z,s:(fbm(X*.35+s,Z*.35,6,ridge=True)-.5)*2.6+(fbm(X*1.6,Z*1.6+s,5)-.5)*.45
    rockwall(lambda X,Z:-6.2+np.clip(Z-4,0,9)*.22+r(X,Z,2),-7,7,-.4,8,st)
    for s in(-1,1):o=rockwall(lambda X,Z:-3.3+np.clip(Z-3,0,9)*.20+r(X,Z,5+s),-8,8,-.4,8,st);o.rotation_euler=(0,0,R(90)*(-s))
    rocks(lambda x,y:x*0,st,46,(-3.2,3.2,-5.8,-3.2),.05,.45,8);rocks(lambda x,y:x*0,st,24,(-2.6,2.6,-3.2,2.),.03,.10,18)
    s=bpy.data.lights.new('shaft','SPOT');s.energy=9000;s.color=(.80,.88,1);s.spot_size=R(27);s.spot_blend=.5;s.shadow_soft_size=.25;o=link(bpy.data.objects.new('shaft',s));o.location=(-1.0,-2.9,8.0);o.rotation_euler=(Vector((.05,-1.6,0))-o.location).to_track_quat('-Z','Y').to_euler()
    person('raise_',(.10,-1.75,.0),8,(.52,.44,.30),(.10,.11,.16),dict(L=.17,w=(.03,.02,-.05),mel=(.85,.4)),frame=4,nomantle=True)
    lion((-1.05,-2.1,0),148,1.12,seed=1);lion((1.25,-2.5,0),-128,1.15,seed=2);lion((.70,.75,0),-62,1.05,seed=3);area((2.2,4.2,3.0),(0,-1.4,.6),230,3,(.45,.58,1));camera((.25,4.3,1.35),(.02,-2.2,1.12),38,5.8,4);return dict(fx=['shaft','motes'],shaft=((-1.0,-2.7,6.0),(.05,-1.7,0)))
def jonah():
    dark((.0,.012,.02),1.);V=[];F=[];nu,nv=130,64;L=17
    prof=lambda u:(.02+2.2*(np.sin(np.pi*min(1,u**.62*1.02))**.75)*(1-.45*u)) if u<.985 else .10
    for i in range(nu+1):
        u=i/nu;w=max(.10,prof(u));hh=w*(1.05-.1*u);yc=-.25*math.sin(u*2.2)
        for j in range(nv):
            a=j/nv*2*math.pi;c,s=math.cos(a),math.sin(a);bl=1-.18*(s<-.2)*(-s-.2);g=1+.012*math.sin(a*46)*(s<-.05)*(u<.55)*(u>.05);gv=1-.16*math.exp(-((s+.30+.35*u)/.055)**2)*(u<.27);bl*=gv;V.append(((u-.35)*L,c*w*.86*bl*g,yc+s*hh*bl*g+.25*u*u*3))
    for i in range(nu):
        for j in range(nv):F.append((i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j))
    m,t,b=mat('fishskin',Roughness=.42);tc=N(t,'ShaderNodeTexCoord');sp=N(t,'ShaderNodeSeparateXYZ');n=N(t,'ShaderNodeTexNoise',i={'Scale':1.6,'Detail':12,'Roughness':.72});t.links.new(tc.outputs['Object'],sp.inputs[0]);t.links.new(tc.outputs['Object'],n.inputs[0]);ad=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i={1:3.});t.links.new(n.outputs[0],ad.inputs[0]);t.links.new(sp.outputs[2],ad.inputs[2]);mr=N(t,'ShaderNodeMapRange',i={1:.2,2:2.1});t.links.new(ad.outputs[0],mr.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.20,.24,.24,1);mx.inputs[7].default_value=(.030,.045,.055,1);t.links.new(mr.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[2],b.inputs['Base Color']);bp=N(t,'ShaderNodeBump',i={'Strength':.8,'Distance':.09});t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    f=mesh('fish',V,F,m);root=link(bpy.data.objects.new('fr',None));f.parent=root
    def fin(P0,P1,P2,th=.10):
        n_=16;V=[];F=[]
        for i in range(n_+1):
            for j in range(n_+1):u,v=i/n_,j/n_;a=Vector(P0).lerp(Vector(P1),u);q=a.lerp(Vector(P2),v*(1-.30*u*v))+Vector((.55*v*v*(1-u),0,0));V.append(q)
        for i in range(n_):
            for j in range(n_):a=i*(n_+1)+j;F.append((a,a+1,a+n_+2,a+n_+1))
        o=mesh('fin',V,F,m);o.modifiers.new('s','SOLIDIFY').thickness=th;o.modifiers['s'].offset=0;o.modifiers.new('b','SUBSURF').render_levels=1;o.parent=root
    x=.64*L;zt=.55
    for s in(-1,1):fin((x-.9,0,zt),(x+.3,0,zt),(x+1.5,s*2.9,zt+.35),.10);fin((-2.6,s*1.5,-.9),(-.9,s*1.5,-.9),(.6,s*3.9,-2.5),.14)
    fin((3.2,0,1.55),(4.8,0,1.3),(5.2,0,2.4),.10);ey,t,b=mat('eye',Roughness=.08);b.inputs['Base Color'].default_value=(.004,.004,.005,1)
    for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(-3.55,s*1.63,-.35));q=bpy.context.object;q.data.materials.append(ey);q.parent=root
    root.location=(-1.9,-13.0,-2.0);root.rotation_euler=(R(6),R(-13),R(118))
    fp=[]
    for c in root.children:a=np.empty(len(c.data.vertices)*3,np.float32);c.data.vertices.foreach_get('co',a);fp.append((c,a.reshape(-1,3)))
    r0=root.location.copy()
    def swim(i):
        for c,a in fp:
            if len(a)<60:continue
            b=a.copy();u=np.clip((a[:,0]+4)/14,0,1);b[:,2]+=1.05*u**1.8*np.sin(2*np.pi*i/NS-u*3.4)-.10*np.sin(2*np.pi*i/NS)*(1-u);w=np.clip((np.abs(a[:,1])-1.55)/2.2,0,1)*(a[:,0]<2);b[:,2]+=w*.8*np.sin(2*np.pi*i/NS+1.2);c.data.vertices.foreach_set('co',b.ravel());c.data.update()
        root.location=(r0.x+.35*SW(i,1,.6),r0.y+.7*SW(i),r0.z+.22*SW(i,1,1.4))
    anim(swim,*root.children)
    JN=person('raise_',(.72,-5.0,.75),165,(.50,.43,.32),(.12,.08,.06),dict(L=.30,w=(.02,.02,.22),mel=(.9,.4),n=8000,rr=1.5),frame=6,tilt=(-24,16),nomantle=True);jr=JN['root'];j0=jr.location.copy()
    def sink(i):jr.location=(j0.x+.10*SW(i,1,1),j0.y,j0.z+.20*SW(i));jr.rotation_euler=(R(-24+9*SW(i,1,.7)),R(16+10*SW(i,1,2.2)),R(165+10*SW(i)))
    anim(sink,jr)
    s=bpy.data.lights.new('sun','SUN');s.energy=17.;s.color=(.45,.85,1);s.angle=R(3);o=link(bpy.data.objects.new('sun',s));o.rotation_euler=(R(-14),R(12),0);s.use_nodes=True;t=s.node_tree;em=[x for x in t.nodes if x.type=='EMISSION'][0]
    area((3,4,1),(-2,-9,-1),2600,4,(.30,.65,.8));area((-6,-20,4),(0,-10,0),900,8,(.15,.55,.75),'back');camera((.4,3.2,.1),(-.25,-10,-.2),34);return dict(fx=['deep','shaft','bubbles'],shaft=((1.5,-9,7),(-1.0,-9,-5)),fog=((.004,.075,.115),.085))
def birth():
    dark((.006,.009,.018));wd=wood((.035,.018,.008),(.19,.105,.05),(4,4,.5),.7);st=ground((.10,.075,.05),(.27,.21,.15),.95,.9,1.3,name='plaster');terrain(lambda x,y:.04*(fbm(x,y,4)-.5),ground((.10,.07,.04),(.25,.185,.11),.95,.6,1.5),7,7,-7,160,160);rockwall(lambda X,Z:-3.3+.14*(fbm(X*.9,Z*.9,6)-.5)+.0*Z,-6,6,-.2,6,st,240,240)
    for x in(-2.0,.0,2.1):rod((x,-3.05,0),(x+.03,-3.05,4.2),.10,wd,.09)
    for x in(-2.6,2.5):rod((x,-.6,0),(x,-.6,4.0),.13,wd,.11)
    for y in(-3.,-2.,-1.,.0,1.0):rod((-4,y,3.25+.02*y),(4,y,3.3),.095,wd)
    rod((-2.6,-.6,2.2),(-1.2,-.6,3.25),.07,wd);rod((2.5,-.6,2.2),(1.3,-.6,3.25),.07,wd)
    for i in range(46):x=-4+i*.18;rod((x,-3.2,3.42),(x+.05,2,3.40),.055,wd,n=7)
    mx,my=-.16,-1.35
    for s in(-1,1):
        for q in(-.36,.36):rod((mx+q,my+s*.26,0),(mx+q,my-s*.20,.62),.028,wd)
        for z in(.36,.47,.58):rod((mx-.46,my+s*(.05+z*.33),z),(mx+.46,my+s*(.05+z*.33),z),.045,wd)
    for q in(-.45,.45):rod((mx+q,my-.2,.58),(mx+q,my+.2,.58),.04,wd);rod((mx+q,my-.12,.40),(mx+q,my+.12,.40),.05,wd)
    rg=np.random.default_rng(2);S=[]
    for i in range(5200):
        if i<2600:c=A([mx+rg.normal(0,.20),my+rg.normal(0,.085),.47+rg.random()*.16])
        else:c=A([rg.normal(-.1,1.5),rg.normal(-1.2,1.0),.02+rg.random()*.03])
        d=rg.normal(0,1,3)*A([1,1,.28]);d/=np.linalg.norm(d);l=rg.uniform(.06,.19);S.append(np.array([c-d*l/2,c+rg.normal(0,.006,3),c+d*l/2]))
    sm,t,b=mat('straw',Roughness=.55);b.inputs['Base Color'].default_value=(.50,.34,.12,1);curves('straw',S,.0028,sm)
    chv=[]
    # the child, wrapped in linen
    V=[];F=[];nu,nv=44,30
    for i in range(nu+1):
        u=i/nu;r=.115*math.sin(math.pi*min(1,u*.93+.05))**.55*(1-.30*u)+.001
        for j in range(nv):a=j/nv*6.2832;w=1+.05*math.sin(u*38+a*1.0)+.03*math.sin(a*5+u*9);V.append((mx-.30+u*.56,my+r*w*math.cos(a)*1.02,.655+r*w*math.sin(a)*.82))
    for i in range(nu):
        for j in range(nv):F.append((i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j))
    c=mesh('child',V,F,fab((.80,.76,.66)));c.modifiers.new('s','SUBSURF').render_levels=1;bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=.066,location=(mx-.26,my+.012,.725));h=bpy.context.object;h.scale=(.95,.9,1.05);h.data.materials.append(skinm());h.data.shade_smooth();c0=np.array([v.co[:] for v in c.data.vertices],np.float32);h0=h.location.copy()
    def stir(i):
        b=c0.copy();w=np.exp(-((c0[:,0]-mx+.10)/.13)**2);b[:,2]+=w*(c0[:,2]>.655)*(.010+.010*SW(i,2));k=np.clip((c0[:,0]-mx-.02)/.2,0,1);b[:,2]+=k*.022*max(0,SW(i,3))*(c0[:,2]>.62);b[:,1]+=k*.018*SW(i,3,.8);c.data.vertices.foreach_set('co',b.ravel());c.data.update();h.location=(h0.x,h0.y+.006*SW(i,1),h0.z);h.rotation_euler=(0,.12*SW(i,1,.4),0)
    anim(stir,c,h)
    person('kneel',(.60,-1.05,0),70,(.44,.40,.34),(.045,.10,.24),frame=0);J=person('stand',(-1.02,-1.55,0),205,(.28,.20,.12),(.10,.075,.05),dict(L=.13,w=(.02,.0,-.05),mel=(.9,.4)),frame=10);staff(J,'R',plant=True)
    glow((mx+.02,my-.05,1.02),16,(1,.55,.22),.16);lm=emis((1,.55,.2),16);bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(-.30,-2.55,2.02));l=bpy.context.object;l.scale=(.7,.7,1.4);l.data.materials.append(lm);rod((-.30,-2.55,2.12),(-.30,-2.55,3.2),.006,wd,n=6);ir,t,b=mat('iron',Metallic=1.,Roughness=.5);b.inputs['Base Color'].default_value=(.05,.04,.035,1)
    for z in(1.90,2.14):bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=.02,location=(-.30,-2.55,z));bpy.context.object.data.materials.append(ir)
    for i in range(6):a=i*1.047;rod((-.30+.07*math.cos(a),-2.55+.07*math.sin(a),1.9),(-.30+.07*math.cos(a),-2.55+.07*math.sin(a),2.14),.004,ir,n=6)
    glow((-.30,-2.40,2.0),58,(1,.52,.2),.07);s=bpy.data.lights.new('star','SPOT');s.energy=1500;s.color=(.55,.70,1);s.spot_size=R(24);s.spot_blend=.6;o=link(bpy.data.objects.new('star',s));o.location=(2.2,3.4,6.5);o.rotation_euler=(Vector((-.1,-1.4,.3))-o.location).to_track_quat('-Z','Y').to_euler();area((-2.5,3.8,2.5),(0,-1,.8),60,3,(.45,.55,.9));camera((.18,3.25,1.42),(-.10,-1.6,1.0),40,4.6,3.);return dict(fx=['motes'],flick=1)
def calm():
    s,ht=sea(.80,12,55,3.,11,(.005,.024,.030),.18,1.25,7,18);sky([(0,(.55,.33,.17)),(.06,(.17,.15,.15)),(.25,(.045,.058,.08)),(1,(.018,.026,.042))],(-.10,-1,.30),(1,.78,.52),3.6,(1.5,.85,.45),(.020,.025,.036),(.36,.58),((1,.62,.30),26,.75),((1,.85,.6),300,3.2),1.,1.5,.75,.11)
    h=shot.boat(bpy.context.scene,ht);bx,by=-1.0,-8.2;h.location=(bx,by,ht(bx,by)+.42);h.rotation_euler=(R(3),R(-7),R(198));hz0=h.location.z
    def rock(i):h.rotation_euler=(R(1+4*SW(i,2,.4)),R(-1+7.5*SW(i)),R(198+1.5*SW(i,1,2)));h.location.z=.27+.17*SW(i,1,1.8)
    anim(rock,h,*h.children)
    def put(k,l,rz,**q):
        P=person(k,(0,0,0),0,**q);P['root'].parent=h;P['root'].location=(l[0],l[1],l[2]+P['root'].location.z);P['root'].rotation_euler=(0,0,R(rz));return P
    put('raise_',(-1.55,0,.30),180,robe=(.72,.66,.54),man=(.30,.028,.022),hair=dict(L=.34,w=(.2,.05,.0)),frame=8);c=[(.24,.17,.10),(.12,.13,.15),(.30,.22,.12)]
    for i,(x,y,r) in enumerate(((.95,.35,120),(1.65,-.30,60),(-.35,-.42,40),(2.35,.1,95))):put('kneel',(x,y,.16),r,robe=c[i%3],man=c[(i+1)%3],hi=False)
    area((4,6,4),(0,-7,1),420,4,(.6,.75,1));cz=1.75;camera((.6,2.6,cz),(-.35,-8.2,cz+.95),36,10.4,4);return dict(fx=['clouds'],sea=1)
def cross():
    fn=lambda x,y:-1.9+3.7*np.exp(-(((x+.2)/7.5)**2+((y+10.5)/5.5)**2)**1.1)+.5*(fbm(x*.25,y*.25,6)-.5)+.12*(fbm(x*1.6,y*1.6,5)-.5);terrain(fn,ground((.055,.038,.028),(.20,.14,.10),.95,.8),80,7,-140);rocks(fn,ground((.05,.04,.035),(.19,.15,.12),.9,.9,2,name='rock'),170,(-7,7,-13,4),.05,.55,9);grass(fn,9000,(-6,6,3,-12),.16,(.07,.05,.025),(.17,.13,.06))
    z=lambda x,y:float(fn(A([x]),A([y]))[0]);wd=wood((.022,.012,.007),(.13,.075,.042),(5,5,.6),.9)
    for x,y,hh,r in((-.15,-10.4,4.4,0),(-3.1,-11.4,3.7,14),(2.75,-11.2,3.7,-13)):
        b=z(x,y);rt=link(bpy.data.objects.new('cr',None));rt.location=(x,y,b);rt.rotation_euler=(0,R(1.2 if x else 0),R(r))
        for p,d in(((0,0,hh/2-.3),(.24,.20,hh+.6)),((0,.12,hh*.80),(hh*.52,.17,.21))):bpy.ops.mesh.primitive_cube_add(size=1,location=p,scale=d);o=bpy.context.object;o.data.materials.append(wd);q=o.modifiers.new('b','BEVEL');q.width=.02;o.parent=rt
        for k in range(7):a=k*.9;rkx=.35*math.cos(a);rocks(lambda X,Y:X*0+b-.05,wd if 0 else stone((.05,.04,.035),(.17,.13,.1)),1,(x+rkx,x+rkx+.01,y+.35*math.sin(a),y+.35*math.sin(a)+.01),.13,.2,k+30)
    # a linen cloth left over the middle beam
    V=[];F=[];n=60
    for i in range(n+1):
        u=i/n*2-1
        for j in range(17):v=j/16;V.append((-.15+u*.92,-10.4+.12+.115+.018*math.sin(u*21+v*4)*v*2,z(-.15,-10.4)+4.4*.80+.12-(.20+1.05*max(0,min(1,(abs(u)-.45)/.5))**1.2)*v+.03*math.sin(u*17)*v))
    for i in range(n):
        for j in range(16):a=i*17+j;F.append((a,a+1,a+18,a+17))
    ln=mesh('linen',V,F,fab((.68,.62,.52)));l0=np.array(V,np.float32)
    def wave(i):b=l0.copy();v=np.clip((l0[:,2].max()-l0[:,2])/1.2,0,1);u=l0[:,0];b[:,1]+=v*(.20*np.sin(u*4-2*np.pi*i/NS*2)+.12*np.sin(u*9-2*np.pi*i/NS*3+1)+.12);b[:,0]+=v*(.10+.09*np.sin(2*np.pi*i/NS*2+u*2));ln.data.vertices.foreach_set('co',b.ravel());ln.data.update()
    anim(wave,ln)
    sky([(0,(.85,.24,.06)),(.05,(.36,.09,.045)),(.16,(.10,.045,.045)),(.4,(.055,.042,.055)),(1,(.012,.013,.024))],(.03,-1,.135),(1,.45,.2),4.2,(1.9,.45,.12),(.020,.016,.022),(.38,.58),((1,.30,.09),24,.8),((1,.62,.3),260,3.),1.)
    person('woman',(.92,-4.6,z(.92,-4.6)),18,(.16,.13,.11),(.05,.075,.14),frame=5);person('kneel',(-.75,-6.6,z(-.75,-6.6)),-12,(.20,.16,.12),(.14,.04,.035),frame=0);person('stand',(1.62,-5.1,z(1.62,-5.1)),26,(.13,.10,.07),(.07,.045,.03),dict(L=.16,w=(.05,.02,-.04),mel=(.9,.4),n=6000,rr=1.5),frame=22)
    area((3,5,3),(0,-5,1),420,4,(.40,.5,.9));camera((.35,3.6,.35),(-.05,-10,2.55),42);return dict(fx=['clouds','motes'])
def tomb():
    fn=lambda x,y:.28*(fbm(x*.3,y*.3,5)-.5)+.06*(fbm(x*1.8,y*1.8,4)-.5);terrain(fn,ground((.12,.095,.055),(.32,.255,.16),.95,.7),60,7,-90);rk=ground((.20,.155,.11),(.50,.41,.31),.92,1.,.9,name='cliff');dx,dz,dw,dh=-.70,0,.62,1.62
    def face(X,Z):
        Y=-4.6-.30*Z+1.5*(fbm(X*.28+3,Z*.28,7,ridge=True)-.5)+.30*(fbm(X*1.5,Z*1.5,5)-.5);d=np.maximum(np.abs(X-dx)/(dw+.42),np.abs(Z-.9)/1.30);k=np.clip((1.32-d)/.25,0,1);Y=Y*(1-k)+(-4.55)*k;ins=(np.abs(X-dx)<dw)&(Z<dh);return np.where(ins,-7.2,Y)
    rockwall(face,-11,11,-.6,9,rk,620,300);rockwall(lambda X,Z:-6.95+.05*fbm(X,Z,4),-3,2,-.3,2.6,rk,60,60)
    bpy.ops.mesh.primitive_cylinder_add(vertices=90,radius=1.02,depth=.30,location=(-2.12,-4.05,1.0),rotation=(R(82),R(6),0));o=bpy.context.object;o.data.materials.append(ground((.22,.175,.125),(.52,.43,.33),.92,1.,1.6,name='disc'));q=o.modifiers.new('b','BEVEL');q.width=.05;q.segments=3;rocks(fn,rk,110,(-5,5,-4.2,3.5),.04,.34,5)
    grass(fn,17000,(-6,6,3.8,-4.4),.26,(.10,.12,.035),(.24,.25,.09));rg=np.random.default_rng(3);S=[];VV=[];FF=[]
    for i in range(260):
        x,y=rg.uniform(-3.5,3.5),rg.uniform(-4,2.8);z=float(fn(A([x]),A([y]))[0]);h=rg.uniform(.16,.34);S.append(np.array([[x,y,z],[x+.01,y,z+h*.5],[x+rg.normal(0,.03),y,z+h]]));p=S[-1][-1]
        for k in range(5):a=k*1.257;q=len(VV);r=.028;VV.extend([p,p+A([r*math.cos(a-.4),r*math.sin(a-.4),.012]),p+A([r*1.5*math.cos(a),r*1.5*math.sin(a),.006]),p+A([r*math.cos(a+.4),r*math.sin(a+.4),.012])]);FF.append((q,q+1,q+2,q+3))
    gm,t,b=mat('stem',Roughness=.6);b.inputs['Base Color'].default_value=(.07,.11,.03,1);curves('stems',S,.003,gm);fm,t,b=mat('petal',Roughness=.6);b.inputs['Base Color'].default_value=(.75,.68,.62,1);mesh('petals',VV,FF,fm,False)
    glow((dx,-6.1,1.0),120,(1,.80,.50),.35);glow((dx,-5.3,1.25),30,(1,.82,.55),.2)
    sky([(0,(1.1,.62,.36)),(.08,(.70,.48,.40)),(.25,(.30,.32,.42)),(1,(.07,.13,.26))],(1.,.30,.36),(1,.68,.40),4.6,(1.7,.95,.62),(.22,.18,.20),(.46,.66),((1,.55,.28),6,.4),((1,.7,.4),120,.8),1.)
    P=person('woman',(.55,-.55,float(fn(A([.55]),A([-.55]))[0])),14,(.40,.33,.25),(.13,.045,.055));area((3,6,4),(0,0,1),130,4,(.7,.8,1));camera((.72,4.0,1.35),(-.42,-3.2,1.30),38,4.5,3.4);return dict(fx=['motes','flickglow'],flick=1)
def walk():
    s,ht=sea(.17,7.5,38,1.,4,(.004,.022,.028),.06);q0=s.location.copy();anim(lambda i:setattr(s.location,'y',q0.y+3.1*i/NS),s)
    sky([(0,(1.0,.46,.17)),(.045,(.78,.36,.19)),(.13,(.30,.23,.27)),(.30,(.075,.12,.22)),(1,(.015,.035,.09))],(-.245,-1,.095));fz=.045
    h=shot.boat(bpy.context.scene,ht);hz0=h.location.z
    def rock(i):h.rotation_euler=(R(4+3*SW(i,2,.4)),R(-3+6*SW(i)),R(24+1.2*SW(i,1,2)));h.location.z=hz0+.16*SW(i,1,1.8)
    anim(rock,h,*h.children)
    P=person('walk',(0,0,fz),4,(.75,.69,.57),(.33,.030,.022),dict(L=.36,w=(.30,.13,-.02)));rt=P['root'];z0=rt.location.z;anim(lambda i:setattr(rt.location,'z',z0+.022*SW(i,6,.8)),rt)
    area((3.4,4.2,fz+3.2),(0,0,fz+1),95,3.5,(.62,.74,1));camera((1.15,4.6,fz+1.05),(-.40,0,fz+1.0),46,4.7,3.);return dict(fx=['clouds'],sea=1)
SETS=dict(walk=walk,noah=noah,bush=bush,redsea=redsea,jericho=jericho,david=david,furnace=furnace,den=den,jonah=jonah,birth=birth,calm=calm,cross=cross,tomb=tomb)
