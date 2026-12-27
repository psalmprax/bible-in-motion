exec(open('/home/claude/rv/places.py').read())
OL,OAK,AC=(.075,.090,.042),(.045,.075,.022),(.085,.095,.035)
SAND=((.27,.175,.10),(.45,.315,.19));EARTH=((.17,.115,.07),(.36,.255,.16));GREEN=((.055,.075,.022),(.13,.145,.05))
def plaster(k=0):return [M_('plas',c,7) for c in((.62,.51,.37),(.55,.44,.31),(.68,.59,.46),(.50,.38,.26))]
side=lambda a:(lambda u,d:abs(u)>a)
def meadow(v=0):
    f=add(rough(.05,.5),hills(1.3+v,.85),lambda x,y:2.2*(fbm(x*.02+v,y*.02,4)-.5)*smth(-y,12,60)*2);land(f,soil(*GREEN,veg=(.05,.085,.02),vk=.5,snow=None));turf(f,150000,(1.9,34),.17,(.05,.10,.018),(.20,.23,.07));flowers(f,1500,(2.2,30),((.85,.80,.70),(.72,.08,.05),(.82,.62,.12)))
    T=[tree('oak',s,OAK) for s in(1,2)]+[tree('olive',3,OL)];scatter(T,f,46,(-.95,.95),(34,150),(1.2,2.1),3+v);put(T[0],f,(-.60,.62)[v],17,1.35);stones(f,M_('rock',(.42,.36,.29),2),40,(-.9,.9),(4,40),(.06,.45),2)
def meadow2():meadow(1)
def garden():
    f=add(rough(.04,.3),hills(4.1,.6));land(f,soil(*GREEN,veg=(.045,.08,.018),vk=.42));turf(f,170000,(1.8,30),.20,(.045,.095,.016),(.17,.21,.055),patch=.36);flowers(f,2600,(2,26),((.86,.80,.74),(.72,.07,.09),(.80,.60,.10),(.45,.22,.62)),.2)
    T=[tree('oak',s,OAK) for s in(4,5)]+[tree('olive',s,OL) for s in(6,)]+[tree('palm',2,(.07,.10,.03))];scatter(T,f,34,(-.95,.95),(9,60),(.9,1.6),5,1.2,lambda u,d:abs(u)>.16+3/d);put(T[0],f,-.44,9,1.05);put(T[1],f,.50,10.5,1.2);put(T[3],f,.30,20,1.1)
def desert():
    f=add(rough(.035,.55),lambda x,y:3.2*(1-np.abs(2*vn(x*.018+.3*np.sin(y*.03),y*.045)-1))**1.6*smth(-y,10,60)*1.4,hills(2.2,1.0,150));land(f,soil(*SAND,rock=RED));stones(f,M_('rock',(.42,.27,.17),2),60,(-.9,.9),(3,60),(.05,.6),4,keep=side(.26));turf(f,3500,(3,40),.22,(.20,.16,.07),(.38,.31,.16),4,.004,.56,lean=.6)
def desert2():
    def mesa(x,y):
        d=-y;q=fbm(x*.006+9,y*.004,5);return smth(q,.53,.565)*(26+10*fbm(x*.02,y*.02,3))*smth(d,60,150)+smth(q,.45,.56)*11*smth(d,40,120)
    f=add(rough(.05,.5),mesa,hills(6.6,.7,500));land(f,soil(*SAND,rock=RED));stones(f,M_('rock',(.44,.27,.16),2),150,(-.9,.9),(3,70),(.05,.9),8,keep=lambda u,d:abs(u)>.28 or d>18);put(tree('acacia',1,AC),f,.50,22,1.3);put(tree('acacia',2,AC),f,-.34,46,1.4);turf(f,5000,(3,40),.24,(.20,.16,.07),(.38,.31,.16),4,.004,.55,lean=.6)
def mount(v=0):
    f=add(rough(.10,.5,6),lambda x,y:-(smth(-y,13+3*np.sin(x*.2+v),70)*52),hills(3.7+v*2.1,(1.25,1.05)[v],260,1400),lambda x,y:np.maximum(0,np.abs(-x*F_/np.maximum(-y,1))-.30)*3.2*smth(-y,4,12)*(1-smth(-y,13,17)))
    land(f,soil((.22,.17,.12),(.42,.33,.24),rock=LIME if v else ROCK,veg=(.07,.085,.03),vk=.60,snow=210 if v==0 else None),900,900);m=M_('rock',(.44,.37,.29),2.5);stones(f,m,190,(-.9,.9),(2.6,13),(.05,.7),6,keep=lambda u,d:abs(u)>.33 or d>13);turf(f,16000,(2.2,13),.17,(.13,.13,.05),(.33,.28,.14),3,.003,.52);cliff([(-1.1,5),(-.62,8.5),(-.50,12.5)],soil((.3,.24,.18),(.5,.41,.31),rock=LIME if v else ROCK),3.6,3+v,1.2);put(tree('olive',7,OL),f,(.47,.40)[v],10.5,.62)
def mount2():mount(1)
def valley():
    f=add(rough(.08,.4,6),hills(5.2,1.1,200),lambda x,y:np.maximum(0,np.abs(-x+2*np.sin(y*.03)+y*.0)-3.6-.05*-y)**.95*1.9*(.55+.9*fbm(x*.05,y*.05,6,ridge=True)));land(f,soil((.12,.10,.08),(.26,.215,.17),rock=((.07,.06,.055),(.25,.215,.185))),900,900);stones(f,M_('rock',(.30,.26,.22),2.5),240,(-.9,.9),(2.6,50),(.05,.9),6,keep=lambda u,d:abs(u)>.30 and abs(u*d/F_)<3.6);turf(f,9000,(2.2,25),.16,(.09,.10,.04),(.24,.21,.11),3,.003,.54);put(tree('acacia',4,(.05,.05,.03),6000),f,.40,18,1.2)
def field():
    f=add(rough(.04,.3),hills(7.7,.6));land(f,soil((.24,.17,.09),(.44,.33,.18),veg=(.10,.11,.03),vk=.6));P=lambda u,d:np.abs(u*d/F_-.35-.6*np.sin(d*.14))>.55+.012*d
    turf(f,60000,(1.8,9),.20,(.30,.21,.07),(.56,.42,.19),3,.003,.30);turf(f,190000,(9,75),1.05,(.36,.245,.075),(.66,.49,.21),7,.0034,.0,P,lean=.10);T=[tree('oak',3,OAK),tree('olive',4,OL),tree('cypress',1,(.03,.05,.02))];scatter(T,f,36,(-.95,.95),(75,190),(1.3,2.2),6);put(T[0],f,-.50,30,1.5)
def vineyard():
    f=add(rough(.05,.3),hills(8.4,.7),lambda x,y:.05*np.maximum(-y-20,0)*(1-smth(-y,60,160)));land(f,soil(*EARTH,veg=(.08,.10,.03),vk=.58));turf(f,30000,(1.8,30),.12,(.09,.12,.03),(.27,.25,.10),4,.003,.5);rg=np.random.default_rng(3);V=[];F=[];lm=leafm((.075,.115,.025));W=barkm();ST=[]
    for r in range(-9,10):
        if r==0:continue
        X=r*2.3+(.7 if r>0 else -.7)
        for j in range(30 if abs(r)<5 else 22):
            d=4.6+j*1.75+rg.uniform(-.2,.2);
            if abs(X*F_/d)>1.0 or d>60:continue
            z=float(f(A([X]),A([-d]))[0]);a=A([X,-d,z]);ST.append(np.stack([a+A([.05*math.sin(q*2.),.05*math.cos(q*3.),q*1.05]) for q in np.linspace(0,1,6)]));n=int(1300/(1+d/11));c=a+A([0,0,1.18])+rg.normal(0,1,(n,3))*A([.27,.55,.26]);c[:,2]-=np.abs(rg.normal(0,.2,n));e=rg.normal(0,1,(n,3));e/=np.linalg.norm(e,axis=1,keepdims=True);s=np.cross(e,rg.normal(0,1,(n,3)));s/=np.linalg.norm(s,axis=1,keepdims=True);w=.075*(1+d/40);b=len(V);V.extend(np.stack([c,c+e*w+s*w*.7,c+e*w*1.8,c+e*w-s*w*.7],1).reshape(-1,3).tolist());i=np.arange(n)*4+b;F.extend(np.stack([i,i+1,i+2,i+3],1).tolist())
    mesh('vine',V,F,lm,False);curves('stems',ST,.045,W);gm=mat('gp',Roughness=.35)[0];gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.045,.012,.055,1);bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6);g=bpy.context.object;g.data.materials.append(gm);g.data.shade_smooth();gd=g.data;bpy.data.objects.remove(g)
    for s_ in(-1,1):
        for j in range(24):
            q=A([s_*(3.0-.36),-(4.6+rg.integers(0,8)*1.75+rg.normal(0,.35)),1.0+rg.uniform(-.15,.2)])
            for k in range(18):o=link(bpy.data.objects.new('g',gd));t=k/18;o.location=tuple(q+rg.normal(0,1,3)*A([.05,.05,.0])*(1-t)-A([0,0,.24*t]));o.scale=(.022,)*3
    M=plaster();house(9.5,-46,float(f(A([9.5]),A([-46]))[0]),3.6,3.6,6,.3,M,4,up=False);scatter([tree('cypress',2,(.03,.05,.02)),tree('olive',5,OL)],f,30,(-.95,.95),(60,150),(1.2,2.),4)
def river():
    f=add(rough(.05,.35),hills(9.1,.7),lambda x,y:.34-2.5*np.exp(-((-y-25-1.6*np.sin(x*.11))/8.6)**4));land(f,soil(*EARTH,veg=(.06,.09,.02),vk=.45));turf(f,120000,(1.8,60),.24,(.05,.095,.018),(.19,.21,.06),4,.003,.40,lambda u,d:f(*at(u,d))>.02);rg=np.random.default_rng(2)
    turf(f,17000,(14.6,17.6),1.3,(.09,.12,.035),(.30,.28,.12),8,.0042,.50,lambda u,d:(f(*at(u,d))>-.7)&(np.abs(u)>.13),lean=.13);turf(f,26000,(32,38),1.7,(.07,.10,.03),(.25,.25,.10),9,.0034,.46,lambda u,d:f(*at(u,d))>-.5,lean=.12)
    T=[tree('palm',s,(.07,.10,.03)) for s in(1,2)];scatter(T,f,15,(-.95,.95),(36,62),(.9,1.4),3);scatter([tree('oak',2,OAK),tree('olive',4,OL)],f,30,(-.95,.95),(40,110),(1.1,1.9),5);put(T[0],f,.52,11.5,1.05,2.2);put(T[1],f,.62,12.4,.85,4);flowers(f,700,(2,11),((.82,.78,.70),(.78,.60,.12)));stones(f,M_('rock',(.36,.31,.26),2),70,(-.9,.9),(10,17),(.05,.35),3)
def shore():
    f=add(lambda x,y:.03*(fbm(x*2,y*2,4)-.5)+.16-.09*np.maximum(-y-6.6+.6*np.sin(x*.5),0)*.55,lambda x,y:smth(-y,480,900)*(8+70*fbm(x*.004+2,y*.002,6,ridge=True)));land(f,soil((.30,.215,.14),(.52,.40,.27),veg=(.10,.11,.045),vk=.52),700,800);m=M_('rock',(.36,.31,.26),2);stones(f,m,130,(-.9,.9),(2.4,10.5),(.03,.28),4);stones(f,m,24,(.30,.9),(7,14),(.2,.7),9);turf(f,5000,(2,6),.18,(.15,.15,.06),(.36,.31,.16),4,.003,.56)
    wd=wood();rg=random.Random(4)
    x,y=at(-.47,11.5)
    for k in range(5):rod((x-1.6+k*.8,y+.3*math.sin(k),-.6),(x-1.6+k*.8,y+.3*math.sin(k),1.0+.2*(k%2)),.05,wd,n=8)
def sea_():
    f=lambda x,y:-2+smth(-y,600,1000)*(2+58*fbm(x*.0035+5,y*.002,6,ridge=True)*(1-.75*np.exp(-(x*F_/np.maximum(-y,1)/.24)**2)));land(f,soil(*EARTH,rock=ROCK,veg=(.06,.07,.03)),700,500,400)
def houses_street(f,ms,n=11,gap=.17,seed=3,lit=None,d0=11,d1=48):
    rg=random.Random(seed)
    for s in(-1,1):
        for i in range(n):
            d=d0*(d1/d0)**(i/(n-1))+rg.uniform(-1,1);w=rg.uniform(4,6);x,y=-s*(gap+w*.62+rg.uniform(0,1.2)),-d;house(x,y,float(f(A([x]),A([y]))[0]),w,rg.uniform(4,5.5),rg.uniform(3.0,3.5) if rg.random()<.6 else rg.uniform(5,6),-s*rg.uniform(.35,.75),ms,seed*50+i*2+(s>0),lit)
def hilltown(f,ms,n,ur,dr,seed=1):
    rg=np.random.default_rng(seed);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)))
    for i in range(n):
        u=rg.uniform(*ur);d=rg.uniform(*dr);x,y=at(u,d);z=float(f(A([x]),A([y]))[0]);w,p,h=rg.uniform(5,9),rg.uniform(5,8),rg.uniform(4,8);r=rg.uniform(-.3,.3);m=ms[rg.integers(len(ms))];box((x,y,z+h/2-1.5),(w,p,h+3),m,.08,r);box((x,y,z+h+.05),(w+.2,p+.2,.35),m,.05,r);c,s=math.cos(r),math.sin(r)
        for a in(-.28,.05,.3):
            for q in(1.6,4.6):
                if q<h-1:box((x+a*w*c-p/2*s,y+a*w*s+p/2*c,z+q),(.7,.14,1.1),dk,0,r)
def city():
    f=add(rough(.0,.0),lambda x,y:.055*np.maximum(-y-50,0)*(1-smth(-y,120,400))+smth(-y,60,190)*13*np.exp(-((x+18)/70)**2),hills(2.9,.65,200));land(f,soil(*EARTH,veg=(.07,.08,.03)));ms=plaster();pave(.03,M_('stone',(.58,.49,.37),1.6),-9,9,1.6,34,.85);houses_street(f,ms,10,4.6,3,None,15,56);hilltown(f,ms,95,(-.62,.62),(66,190),2);rg=random.Random(2)
    for i in range(7):x,y=at((-.40,-.37,-.42,.41,.44,.38,-.34)[i],(6.8,7.2,7.6,7.,7.3,8.,8.6)[i]);pot(x,y,.03,rg.uniform(.9,1.5))
    scatter([tree('cypress',1,(.03,.05,.02)),tree('olive',2,OL),tree('palm',1,(.07,.10,.03))],f,22,(-.9,.9),(52,170),(1.,1.7),7);put(tree('palm',2,(.07,.10,.03)),f,-.235,25,.95)
def city2():
    # before the gate: the wall across, towers, a road
    f=add(rough(.05,.4),hills(4.9,.6,300),lambda x,y:.035*np.maximum(-y-10,0)*(1-smth(-y,60,200)));land(f,soil(*EARTH,veg=(.08,.09,.035),vk=.55));m=M_('stone',(.60,.50,.36),14);ms=plaster();z=1.2;Y=-46;H=9
    for s in(-1,1):box((s*24,Y,z+H/2-1),(43,3,H+2),m,.1)
    for i in range(-32,33):
        if i%2:box((i*1.25,Y+1.2,z+H+.55),(.95,.6,1.2),m,.05)
    for x,w,h in((-6,5,13),(6,5,13),(-26,5.5,12),(26,5.5,12),(-41,6,12),(41,6,12)):
        box((x,Y+.8,z+h/2-1),(w,w,h+2),m,.12)
        for a in range(4):
            for b in(-1,1):box((x-w/2+w*(a+.5)/4,Y+.8+b*w*.46,z+h+.5),(w*.14,.6,1.1),m,.04)
    box((0,Y,z+8.6),(8,3,4),m,.1);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)));gt=wood();[box((s*1.75,Y-.6,z+3.0),(3.4,.3,6.6),gt,.04) for s in(-1,1)]
    hilltown(add(f,lambda x,y:7*smth(-y,50,110)),ms,60,(-.7,.7),(58,140),5);stones(f,M_('rock',(.40,.34,.27),2),70,(-.9,.9),(3,34),(.05,.4),3,keep=side(.14));T=[tree('palm',1,(.07,.10,.03)),tree('olive',2,OL),tree('cypress',2,(.03,.05,.02))];scatter(T,f,14,(-.95,.95),(17,42),(.9,1.3),4,1.6,lambda u,d:abs(u)>.24);turf(f,12000,(2,30),.15,(.14,.15,.05),(.34,.30,.14),4,.003,.55)
def road(v=0):
    # the open country before a city; the city itself stands on the skyline
    f=add(rough(.05,.4),hills(4.4+v*3,.55,320,gap=.4),lambda x,y:.03*np.maximum(-y-14,0)*(1-smth(-y,70,220)));land(f,soil(*EARTH,veg=(.075,.09,.03),vk=.52+.04*v));P=lambda u,d:np.abs(u*d/F_-.5*np.sin(d*.12+v))>1.1
    turf(f,52000,(1.9,46),.13,(.10,.12,.035),(.31,.27,.12),4+v,.003,.47,P);T=[tree('olive',2,OL),tree('olive',5,OL),tree('cypress',1,(.03,.05,.02)),tree('oak',3,OAK)]+([tree('palm',1,(.07,.10,.03))] if v else []);scatter(T,f,44,(-.95,.95),(13,130),(.8,1.35),8+v,1.5,lambda u,d:abs(u)>.30);stones(f,M_('rock',(.42,.35,.27),2),90,(-.9,.9),(3,46),(.05,.4),5+v,keep=side(.18));m=M_('stone',(.50,.42,.31),6)
    for s in(-1,1):
        for i in range(30):
            d=11+i*.85;x=-s*(4.6+.15*math.sin(i));box((x+.1*math.sin(i*5),-d,float(f(A([x]),A([-d]))[0])+.22+.06*math.sin(i*3.)),(.5,.8,.75),m,.08,.1*math.sin(i*7.))
def road2():road(1)
def village(v=0):
    f=add(rough(.05,.3),hills(6.1+v,.75),lambda x,y:.045*np.maximum(-y-24,0)*(1-smth(-y,80,250)));land(f,soil(*EARTH,veg=(.075,.095,.03),vk=.50));ms=plaster();P=lambda u,d:np.abs(u*d/F_-.4*np.sin(d*.2))>.9
    turf(f,60000,(1.9,40),.13,(.08,.115,.028),(.26,.25,.10),4,.003,.47,P);houses_street(f,ms,5,(6.,7.5)[v],8+v*5,None,19,46);hilltown(f,ms,16,(-.6,.6),(60,120),4+v);T=[tree('olive',2,OL),tree('olive',5,OL),tree('cypress',1,(.03,.05,.02)),tree('oak',3,OAK)];scatter(T,f,26,(-.95,.95),(26,120),(.9,1.5),6+v,1.6,lambda u,d:abs(u)>.10);put(T[v],f,(-.58,.56)[v],9.5,.95);stones(f,M_('rock',(.42,.36,.28),2),70,(-.9,.9),(3,40),(.05,.35),3,keep=side(.12));flowers(f,500,(2.2,14),((.82,.78,.70),(.72,.09,.06)),.12,keep=P)
    for i in range(4):x,y=at((-.36,-.33,.37,.40)[i],(9.5,10.2,10.,9.2)[i]);pot(x,y,float(f(A([x]),A([y]))[0]),1.+.2*(i%3))
def village2():village(1)
def camp(v=0):
    f=add(rough(.05,.5),hills(3.1+3*v,.80,150));land(f,soil(*SAND,rock=RED if v else ROCK));ms=[M_('gt',c,4) for c in((.055,.038,.028),(.10,.065,.042),(.30,.21,.13))];rg=random.Random(5+v)
    for i in range(26 if v==0 else 40):
        d=rg.uniform(24,100);u=rg.uniform(-.8,.8)
        if abs(u)<.09 and d<60:u+=.2
        x,y=at(u,d);tentm(x,y,float(f(A([x]),A([y]))[0]),rg.uniform(.8,1.15),rg.uniform(-.6,.6),ms[rg.randrange(3)],i)
    for u,d,r in((-.47,12.5,.4),(.50,13.5,-.45)):x,y=at(u,d);tentm(x,y,float(f(A([x]),A([y]))[0]),1.0,r,ms[(0,2)[u>0]],7)
    stones(f,M_('rock',(.42,.29,.19),2),90,(-.9,.9),(2.6,60),(.04,.4),4,keep=side(.24));turf(f,4000,(3,40),.2,(.20,.16,.07),(.38,.31,.16),4,.004,.56,lean=.6)
    for i in range(3):x,y=at((-.36,-.33,.38)[i],(9.5,10.,9.4)[i]);pot(x,y,float(f(A([x]),A([y]))[0]),1.1)
def camp2():camp(1)
def temple(v=0):
    f=add(lambda x,y:x*0-.05,hills(5.5,.5,250));land(f,soil(*EARTH));m=M_('stone',(.66,.58,.45),7);mr=M_('marb',(.72,.66,.55),3);gd=rh.mat('gold',(.80,.52,.16),.28);gd.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9;rh.real(gd,6,False);pave(.0,M_('pa',(.62,.56,.46),1.8),-16,16,1.6,44,1.25,2);D0=(10,8.5)[v]
    for s in(-1,1):
        for i in range(7):column(s*(4.6+.4*v),-(D0+i*4.4),0,6.6,.42,mr,gd if v else None)
        box((s*(4.6+.4*v),-(D0+13.2),7.2),(1.5,30,.9),m,.05);box((s*8.4,-(D0+12),4.0),(.8,40,8.6),m,.05);box((s*6.6,-(D0+13),7.75),(4.8,31,.3),m,.03)
    box((0,-46,3.2),(34,1.6,7.4),m,.1)
    for i in range(-13,14):box((i*1.25,-45.4,7.3),(.8,.5,.9),m,.04)
    for s in(-1,1):column(s*6.2,-7.0,0,.9,.18,gd)
def temple2():temple(1)
def palace(v=0):
    W=13;m=M_('pale',(.58,.44,.30),9);mr=M_('marb',(.70,.60,.46),4);gd=rh.mat('gold',(.80,.52,.16),.28);gd.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9;rh.real(gd,6,False);shell(W,13,7,m,None)
    fl=M_('floor',(.42,.33,.24),5);dk=M_('floor',(.12,.055,.04),5)
    for q in(fl,dk):q.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.16
    for i in range(-7,8):
        for j in range(12):box((i*1.15,-1.2-j*1.15,-.05),(1.14,1.14,.1),(fl,dk)[(i+j)%2],.006)
    cm=[M_('cl%d'%i,c,3) for i,c in enumerate(((.35,.05,.035),(.06,.13,.20)))]
    for s in(-1,1):
        for i in range(4):column(s*4.0,-(5.6+i*2.5),0,6.2,.40,mr if i%2 else mr,gd)
        for i in range(3):
            x=s*5.9;V=[];n=60
            for a in range(n+1):
                for b in range(16):t=a/n;V.append((x+.12*math.sin(t*40)+.05*s*b/15*0,-(6.6+i*2.5)+(t-.5)*1.7*(1-.35*math.sin(math.pi*min(1,b/9))),6.0-b/15*5.7))
            F=[(a*16+b,a*16+b+1,(a+1)*16+b+1,(a+1)*16+b) for a in range(n) for b in range(15)];mesh('drape',V,F,cm[0])
    for i in range(3):box((0,-12.2+i*.42,.10+(2-i)*.0+(.18*(2-i))/2),(6.4-i*0+i*.9,1.2,.2+.18*(2-i)),mr,.02)
    V=[];n=90
    for a in range(n+1):
        for b in range(20):t=a/n;V.append(((t-.5)*4.4,-12.9+.10*math.sin(t*62)+.03*math.sin(t*23),5.0-b/19*4.2))
    mesh('drape',V,[(a*20+b,a*20+b+1,(a+1)*20+b+1,(a+1)*20+b) for a in range(n) for b in range(19)],cm[0]);rod((-2.5,-12.8,5.05),(2.5,-12.8,5.05),.06,gd)
    for s in(-1,1):
        x=s*3.0;column(x,-10.6,0,1.25,.13,gd);bpy.ops.mesh.primitive_uv_sphere_add(radius=.32,location=(x,-10.6,1.42));o=bpy.context.object;o.scale=(1,1,.45);o.data.materials.append(gd);lamp(x,-10.6,1.85,130)
        lamp(s*3.2,-5.0,3.2,45)
    return dict(room=1)
def room(v=0):
    m=M_('stone',(.60,.47,.32),4.5);shell(7.2,7.6,4.4,m,None,None,(-.20,.24,.62,.62));wd=wood();fl=M_('mud',(.34,.24,.155),3);box((0,-4,-.1),(9,11,.2),fl,0)
    for i in range(7):rod((-4,-2.6-i*.85,3.75),(4,-2.6-i*.85,3.75),.10,wd,n=10)
    box((1.4,-7.35,1.75),(2.4,.42,.09),wd,.02)
    for i in range(5):pot(.55+i*.43,-7.32,1.80,.55+.2*(i%3)/2)
    for i,(x,d,s) in enumerate(((-2.6,6.9,1.5),(-3.05,6.3,1.2),(-2.2,7.1,1.0),(2.9,6.7,1.5),(2.45,7.0,1.1))):pot(x,-d,0,s)
    st=M_('rug',(.30,.10,.06),2);box((.1,-5.5,.012),(2.6,2.2,.03),st,.01);box((-3.35,-5,.28),(.5,3.4,.56),m,.06);box((3.35,-5,.28),(.5,3.4,.56),m,.06);x,y=1.95,-7.25
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.10,location=(2.35,-7.3,1.86));o=bpy.context.object;o.scale=(1.3,1,.5);o.data.materials.append(_T['pot']);lamp(2.35,-7.0,2.05,26);lamp(-3.1,-4.6,1.4,12);rod((-3.1,-4.6,.5),(-3.1,-4.6,1.25),.03,wd,n=8);return dict(room=1)
def prison():
    m=M_('rock',(.30,.275,.25),3.5);m=M_('stone',(.27,.245,.22),3.8);shell(6.2,6.8,4.4,m,None,None,(-.13,.30,.52,.34));fl=M_('floor',(.20,.18,.16),3);pave(.0,fl,-4,4,1.2,7.2,.7,3);ir=rh.mat('iron',(.12,.11,.105),.5);ir.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8
    cx=.13*6.8/F_;cz=HC+.30*6.8/F_
    for i in range(4):rod((cx-.2+i*.133,-7.0,cz-.4),(cx-.2+i*.133,-7.0,cz+.6),.018,ir,n=8)
    for x in(-1.6,1.5):
        for k in range(9):bpy.ops.mesh.primitive_torus_add(major_radius=.05,minor_radius=.013,location=(x+.02*(k%2),-6.7,2.0-k*.082),rotation=(math.pi/2,0,(k%2)*1.57));bpy.context.object.scale=(1,1.5,1);bpy.context.object.data.materials.append(ir)
    f=lambda x,y:x*0+.01;turf(f,16000,(2.2,6.6),.16,(.30,.22,.09),(.55,.43,.21),6,.0032,.52,lean=1.7);pot(-2.5,-6.1,0,1.);box((2.7,-4.6,.25),(.7,3.0,.5),m,.04);lamp(2.5,-6.3,2.0,30);return dict(room=1)
def cavern():
    # inside a cave mouth, looking out
    f=add(rough(.10,.25),hills(1.9,.9,120));land(f,soil((.12,.095,.07),(.27,.215,.16)));m=soil((.10,.08,.062),(.26,.21,.165),rock=((.055,.045,.037),(.24,.195,.155)));n=260;nz=150;V=[]
    for j in range(nz):
        d=1.2+j/nz*11.5
        for i in range(n):
            a=(i/(n-1))*math.pi;k=2.9+1.0*math.sin(j*.045)+9*max(0,(j/nz-.86)/.14)**2;V.append((math.cos(a)*k*1.35,-d,math.sin(a)**.8*k*1.25-.25))
    V=A(V);q=fbm(np.arctan2(V[:,2],V[:,0])*3.5,V[:,1]*.55,7,ridge=True)-.5;q2=fbm(V[:,0]*1.6+V[:,2],V[:,1]*1.6+V[:,2]*.7,5)-.5;r=V*A([1,0,1]);r/=np.linalg.norm(r,axis=1,keepdims=True)+1e-6;V=V+r*((q*1.8+q2*.7)*(1-.86*np.clip((-V[:,1]-8.5)/3.6,0,1)))[:,None];i=np.arange(nz-1)[:,None]*n+np.arange(n-1)[None];mesh('cave',V.tolist(),np.stack([i,i+1,i+n+1,i+n],-1).reshape(-1,4).tolist(),m);stones(f,M_('rock',(.26,.215,.175),2),120,(-.7,.7),(2.5,16),(.05,.6),3,keep=side(.14))
def grave():
    f=add(rough(.05,.3),hills(3.3,.6));land(f,soil(*GREEN,veg=(.05,.08,.02),vk=.46));m=soil((.26,.21,.15),(.46,.38,.28),rock=LIME);cliff([(-1.2,13),(-.7,16),(-.28,19),(.32,19),(.72,16),(1.25,12)],m,8.5,4,2.2);turf(f,120000,(1.9,18),.17,(.05,.095,.018),(.20,.22,.07),4,.003,.30);flowers(f,1900,(2,16),((.88,.84,.76),(.70,.12,.14),(.80,.62,.14)),.17);T=[tree('olive',s,OL) for s in(2,6)]+[tree('cypress',1,(.03,.05,.02))];put(T[0],f,-.52,11,1.0);put(T[1],f,.55,12,1.05);[put(T[2],f,u,d,s) for u,d,s in((-.38,15,.8),(-.43,16,1.),(.40,16,.95))];stones(f,M_('rock',(.44,.37,.28),2),60,(-.9,.9),(4,17),(.05,.6),3,keep=side(.16))
def calvary():
    f=add(rough(.10,.4,6),lambda x,y:1.0*np.exp(-((-y-13)/6)**2)-smth(-y,17,60)*16,hills(6.4,.8,250),lambda x,y:0*x);land(f,soil((.17,.13,.10),(.37,.29,.21),rock=ROCK,veg=(.075,.075,.035),vk=.6));stones(f,M_('rock',(.36,.30,.24),2),190,(-.9,.9),(2.5,16),(.04,.55),6,keep=side(.32));turf(f,7000,(2.2,15),.15,(.15,.14,.06),(.33,.27,.14),3,.003,.54);ms=plaster();m=M_('stone',(.55,.46,.34),14);z=-13;[box((s*50+30,-150,z+6),(62,3,16),m,.1) for s in(-1,1)];hilltown(add(f,lambda x,y:6+0*x),ms,60,(-.5,.75),(158,250),6)
def redsea_():
    fn=lambda x,y:.10*(fbm(x*.5,y*.5,5)-.5)+.05*(fbm(x*3,y*3,4)-.5)+np.clip((np.abs(x)-5.5)/4,0,1)**2*1.2;land(fn,soil((.075,.055,.038),(.20,.145,.09),wet=.4));stones(fn,M_('rock',(.17,.14,.11),2),170,(-.9,.9),(3,60),(.04,.4),3,keep=side(.10));turf(fn,2600,(3,30),.3,(.05,.07,.03),(.12,.13,.05),6,.006,.55,lean=1.2)
def heaven():
    b=lambda x,y,o,z=0:1-np.abs(2*fbm(x,y,o,z,g=.5)-1)
    f=lambda x,y:(b(x*.16,y*.12,6)*.9+b(x*.5+4,y*.4,5)*.35)*(.45+.022*np.minimum(-y,900)*1.1)*smth(-y,.5,16)*1.9-1.1+smth(-y,120,700)*(-y)*.16*np.maximum(b(x*.004+1,y*.0025,7)-.62,0)*3.4*(1-.8*np.exp(-(x*F_/np.maximum(-y,1)/.22)**2))
    m,t,b_=mat('cl',Roughness=1.);b_.inputs['Base Color'].default_value=(.60,.59,.58,1);b_.inputs['Subsurface Weight'].default_value=.0;b_.inputs['Specular IOR Level'].default_value=0;land(f,m,1000,1000)
def goldm(sz=6):g=rh.mat('gold',(.80,.52,.16),.28);g.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.9;rh.real(g,sz,False);return g
def nearby(f,seed=3,palm=False,dry=False):
    turf(f,46000 if not dry else 9000,(1.9,40),.13,(.10,.12,.035),(.31,.27,.12),seed,.003,.48,lambda u,d:np.abs(u*d/F_-.5*np.sin(d*.12))>1.1);T=[tree('palm',1,(.07,.10,.03)),tree('palm',2,(.07,.10,.03))] if palm else [tree('olive',2,OL),tree('olive',5,OL),tree('cypress',1,(.03,.05,.02))]
    scatter(T,f,22 if not dry else 9,(-.95,.95),(13,100),(.8,1.3),seed,1.5,lambda u,d:abs(u)>.33);stones(f,M_('rock',(.42,.35,.27),2),80,(-.9,.9),(3,46),(.05,.4),seed,keep=side(.2))
def jerusalem(v=0):
    ox=(0,-62)[v];sh=lambda u,d:u-ox*F_/d
    H=lambda x,y:44*np.exp(-((x-ox)/150)**2)*smth(-y,150,300)*(1-.35*smth(-y,330,520))-9*np.exp(-((-y-105)/40)**2);f=add(rough(.05,.4),H,hills(5.8,.45,520));land(f,soil(*EARTH,rock=LIME,veg=(.07,.085,.03),vk=.50),900,900);ms=[M_('stone',c,30) for c in((.62,.53,.39),(.68,.59,.45),(.55,.46,.33))];B=Boxes();w=M_('stone',(.60,.50,.36),34)
    wall(B,f,[(sh(u,d),d) for u,d in((-.62,330),(-.52,235),(-.30,196),(-.06,186),(.18,190),(.42,214),(.60,300))],11,3.6,w,34);town(B,f,330,(sh(-.50,260),sh(.52,260)),(205,330),ms,4,(4,8),(6,12),lambda x,d:not(abs(x-ox+4)<46 and d>238));TX,TY,TZ=ox-4,-292,47
    pf=M_('stone',(.66,.57,.43),40);B.add((TX,TY,TZ-14),(86,62,30),pf);mr=M_('marb',(.80,.76,.67),16);gd=goldm(20)
    for i in range(23):column(TX-41+i*82/22,TY+28,TZ+1,6.2,.55,mr)
    B.add((TX,TY+28,TZ+8.0),(86,3.4,1.2),mr);B.add((TX,TY-6,TZ+2.2),(36,32,2.6),pf);B.add((TX,TY-8,TZ+18),(22,22,31),mr);B.add((TX,TY+4,TZ+13),(31,6,20),mr);B.add((TX,TY-8,TZ+34.2),(23.4,23.4,1.6),gd);B.add((TX,TY+4,TZ+23.4),(32,7,1.1),gd);B.add((TX,TY+7.2,TZ+10),(6.4,.5,13),gd)
    for s in(-1,1):
        for x in(4.7,9.8,14.2):column(TX+s*x,TY+8.2,TZ+3.6,18.5,1.05,mr,None)
    for i in range(12):B.add((TX-10.7+i*1.95,TY+3.2,TZ+35.8),(.9,.8,2.0),gd)
    B.done();nearby(f,4+v)
    if v:put(tree('olive',2,OL),f,-.36,10.5,1.15,1.);put(tree('olive',6,OL),f,-.50,15,1.25,3.)
def jerusalem2():jerusalem(1)
def egypt():
    f=add(rough(.05,.5),lambda x,y:3*(fbm(x*.012,y*.012,4)-.45)*smth(-y,60,200)*3);land(f,soil(*SAND,rock=RED));B=Boxes();s=M_('sand',(.60,.47,.30),60);st=M_('stone',(.60,.46,.29),16)
    for u,d,h,w in((-.36,560,128,205),(.40,640,112,180),(.17,900,80,130)):
        x,y=at(u,d);n=46
        for i in range(n):k=1-i/n;B.add((x,y,h*(i+.5)/n-1),(w*k,w*k,h/n+.02),s,.12)
    Y=-92;x0=1
    for sd in(-1,1):
        B.add((x0+sd*10.5,Y,8),(13,5,20),st,0,.86);B.add((x0+sd*10.5,Y,18.3),(12.4,5.6,.9),st)
        x=x0+sd*7.2;B.add((x,Y+9,9),(1.5,1.5,18),st,0,.62);B.add((x,Y+9,18.7),(.95,.95,1.5),goldm(3),0,.05)
        for i in range(6):column(x0+sd*(6+0*i),Y+16+i*5.5,0,7.4,.85,st);B.add((x0+sd*9.5,Y+14+i*6,1),(1.6,3.2,2.0),st);B.add((x0+sd*9.5,Y+15.3+i*6,2.5),(1.1,1.0,1.5),st)
        B.add((x0+sd*6,Y+30,7.9),(2.2,32,1.),st)
    B.add((x0,Y,13.4),(9,4.6,3.2),st);B.done();nearby(f,6,True,True);T=[tree('palm',1,(.07,.10,.03)),tree('palm',2,(.07,.10,.03))];scatter(T,f,46,(-.95,.95),(60,190),(1.0,1.5),9,1.2,lambda u,d:abs(u)>.24)
def babylon():
    f=add(rough(.05,.4),lambda x,y:0*x);land(f,soil(*EARTH,veg=(.07,.09,.03),vk=.5));B=Boxes();br=M_('stone',(.52,.36,.21),34);bl=M_('stone',(.045,.10,.24),14);ms=[M_('stone',c,26) for c in((.55,.40,.25),(.48,.34,.21),(.60,.46,.30))];gd=goldm(10)
    x,y=at(.10,430);h=0;w=104
    for i,(q,m) in enumerate(zip((26,17,12,11,10,10,13),(br,ms[0],br,ms[2],br,ms[0],bl))):
        B.add((x,y,h+q/2),(w,w,q),m,0,.965)
        for a in range(int(w/6)):B.add((x-w/2+3+a*6,y+w*.485,h+q*.45),(1.6,1.6,q*.86),m)
        h+=q;w*=.80
    for i in range(40):B.add((x,y+52+34-i*.9,i*1.1*.62),(9,1.2,1.4),br)
    wall(B,f,[(-1.0,150),(-.12,150)],15,5,br,20,2);wall(B,f,[(.12,150),(1.0,150)],15,5,br,20,2);X,Y=at(0,148)
    for s in(-1,1):
        B.add((X+s*9.2,Y,13),(8.4,11,28),bl);B.add((X+s*9.2,Y,27.4),(9,11.6,.9),gd)
        for a in range(4):
            for b in(-1,1):B.add((X+s*9.2-3+a*2.05,Y+b*5,28.8),(1.0,1.,2.1),bl)
        for r in range(6):
            for a in range(3):B.add((X+s*9.2-2.4+a*2.4,Y+5.6,3.5+r*3.6),(1.5,.3,1.1),gd)
    B.add((X,Y,22),(10.4,8,7),bl);B.add((X,Y+4.2,18.1),(10.6,.5,.7),gd);B.add((X,Y-2,9),(10,.4,18),_T.setdefault('dk',rh.mat('dk',(.012,.009,.007))))
    town(B,f,150,(-.8,.8),(175,370),ms,6,(6,13),(8,15),lambda q,d:abs(q-x)>70 or d<330);B.done()
    for i in range(3):
        for k in range(9):put(tree('oak',4,OAK),lambda a,b,z=9+i*8:a*0+z,-.40+k*.026,210+i*14,.95,k)
    nearby(f,7,True);T=[tree('palm',1,(.07,.10,.03)),tree('palm',2,(.07,.10,.03))];scatter(T,f,40,(-.95,.95),(50,140),(1.0,1.5),3,1.2,lambda u,d:abs(u)>.16)
def nineveh():
    f=add(rough(.05,.4),lambda x,y:26*smth(-y,190,230)*np.exp(-((x+20)/120)**4),hills(7.1,.5,520));land(f,soil(*EARTH,rock=RED,veg=(.08,.085,.03),vk=.56));B=Boxes();br=M_('stone',(.58,.41,.25),30);ms=[M_('stone',c,26) for c in((.58,.43,.27),(.52,.37,.23),(.64,.50,.33))];wall(B,f,[(-1.0,140),(-.08,132)],16,5,br,17,3);wall(B,f,[(.08,132),(1.0,140)],16,5,br,17,3);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)));X,Y=at(0,130);lm=M_('stone',(.66,.57,.43),8)
    for s in(-1,1):
        B.add((X+s*8,Y,12),(8,10,26),br);[B.add((X+s*8-3+a*2,Y+5,26.3),(1.1,1,2.),br) for a in range(4)];B.add((X+s*4.9,Y+5.8,2.4),(1.5,3.4,3.0),lm);B.add((X+s*4.9,Y+7.6,4.6),(1.2,1.1,2.4),lm);B.add((X+s*5.3,Y+5.4,4.9),(.3,3.6,2.8),lm)
    B.add((X,Y,20),(9,8,8),br);B.add((X,Y-2,8),(8,.4,16),dk);x,y=at(-.09,262);B.add((x,y,36),(110,40,20),ms[0]);B.add((x,y,50),(70,30,12),ms[2]);B.add((x,y,60),(26,22,14),br)
    for a in range(17):B.add((x-52+a*6.5,y+20.4,36),(2.2,1.6,19),ms[1])
    for a in range(24):B.add((x-53+a*4.6,y+20,46.8),(2.1,1.2,1.9),ms[0])
    town(B,f,120,(-.75,.75),(160,250),ms,3,(5,10),(7,13),lambda q,d:d<196 or abs(q-x)>62);B.done();nearby(f,9,True)
def rome():
    f=add(rough(.05,.4),lambda x,y:34*np.exp(-((x-34)/90)**2)*smth(-y,170,290)+16*np.exp(-((x+110)/90)**2)*smth(-y,150,260),hills(8.8,.5,520));land(f,soil(*EARTH,veg=(.06,.085,.025),vk=.46));B=Boxes();ms=[M_('stone',c,26) for c in((.66,.54,.40),(.60,.44,.30),(.72,.63,.50))];rf=M_('roof',(.42,.17,.085),10);mr=M_('marb',(.80,.77,.70),14);town(B,f,300,(-.75,.75),(150,340),ms,5,(6,13),(7,13),lambda q,d:not(abs(q-20)<34 and 200<d<262),rf,tall=.05)
    def fane(u,d,w,h,n):
        x,y=at(u,d);z=float(f(A([x]),A([y]))[0])
        for i in range(5):B.add((x,y,z-2+i*.7),(w+7-i*1.2,w*1.5+7-i*1.2,5),mr)
        z+=2.5;pillars(x-w/2,x+w/2,y+w*.72,z,h,.055*h+.1,n,mr);B.add((x,y-w*.1,z+h/2),(w*.86,w*1.3,h),mr);B.add((x,y,z+h+.9),(w+2.4,w*1.55,1.6),mr);V=[(x-w/2-1.4,y+w*.78,z+h+1.7),(x+w/2+1.4,y+w*.78,z+h+1.7),(x,y+w*.78,z+h+1.7+w*.22),(x-w/2-1.4,y-w*.78,z+h+1.7),(x+w/2+1.4,y-w*.78,z+h+1.7),(x,y-w*.78,z+h+1.7+w*.22)];mesh('ped',V,[(0,1,2),(3,5,4)],mr,False);mesh('rf',V,[(1,4,5,2),(0,2,5,3)],rf,False)
    fane(-.10,232,28,15,8);fane(.30,205,18,10,6);fane(-.42,186,16,9,6)
    for i in range(13):
        x=(48+i*9);y=-128;B.add((x,y,7.5),(2.3,3.2,17),ms[1]);B.add((x+4.5,y,17.1),(9.1,3.4,3.),ms[1]);B.add((x,y,24.),(1.9,2.8,12),ms[1]);B.add((x+4.5,y,30.),(9.1,3.,2.6),ms[1])
        if 13<i<20:continue
    B.done();T=[tree('cypress',1,(.03,.05,.02)),tree('oak',2,OAK),tree('cypress',2,(.03,.05,.02))];scatter(T,f,60,(-.95,.95),(60,250),(1.2,2.4),7,1.);nearby(f,8)
def ruins():
    f=add(rough(.08,.6),hills(3.2,.7));land(f,soil(*EARTH,rock=LIME,veg=(.08,.085,.035),vk=.52));m=M_('stone',(.56,.47,.34),8);mr=M_('marb',(.66,.60,.50),4);rg=np.random.default_rng(4);B=Boxes()
    for k in range(9):
        u,d=((-.42,17),(-.56,24),(.46,18),(.36,30),(-.24,36),(.60,24),(.10,52),(-.40,52),(.30,62))[k];x,y=at(u,d);z=float(f(A([x]),A([y]))[0]);r=rg.uniform(-.7,.7);L=rg.uniform(5,9);n=int(L/.62);c,s=math.cos(r),math.sin(r);hh=rg.uniform(2,5);pr=np.cumsum(rg.normal(0,.55,n))
        for i in range(n):
            top=max(0,hh+pr[i]-abs(i-n/2)*.35)
            for j in range(int(top/.42)):
                if j*.42>top-.9 and rg.random()<.4:continue
                a=(i+.5*(j%2)-n/2)*.62;B.add((x+a*c+rg.normal(0,.015),y+a*s+rg.normal(0,.03),z+j*.42),(.60,.75,.41),m,r+rg.normal(0,.03))
    for u,d,h in((-.27,20,4.6),(-.17,26,2.2),(.24,22,3.4),(.17,33,5.),(.02,44,1.6)):x,y=at(u,d);column(x,y,float(f(A([x]),A([y]))[0])-.1,h,.38,mr)
    for i in range(170):
        u=rg.uniform(-.85,.85);d=3*(60/3)**rg.random()
        if abs(u)<.20 and d<14:continue
        x,y=at(u,d);z=float(f(A([x]),A([y]))[0]);B.add((x,y,z+.12),tuple(rg.uniform(.25,.75,3)*A([1,.8,.7])),m,rg.uniform(0,3))
    B.done()
    for u,d,r in((-.33,11,.4),(.37,12.5,-.5),(.5,9.5,.2)):x,y=at(u,d);z=float(f(A([x]),A([y]))[0]);rod((x-1.3*math.cos(r),y-1.3*math.sin(r),z+.32),(x+1.3*math.cos(r),y+1.3*math.sin(r),z+.36),.36,mr,n=24)
    turf(f,52000,(1.9,40),.24,(.13,.13,.05),(.36,.31,.15),5,.003,.46);put(tree('acacia',4,(.05,.05,.03),2500),f,.50,20,1.3);stones(f,M_('rock',(.42,.35,.27),2),90,(-.9,.9),(3,40),(.05,.4),6,keep=side(.18))
def temple(v=0):
    f=add(lambda x,y:x*0-.05,hills(5.5,.5,250));land(f,soil(*EARTH));m=M_('stone',(.66,.58,.45),9);mr=M_('marb',(.76,.71,.61),4);gd=goldm(6);pave(.0,M_('pa',(.62,.56,.46),1.8),-22,22,1.6,46,1.25,2);X=(8.6,7.4)[v];B=Boxes()
    for s in(-1,1):
        for i in range(8):column(s*X,-(11+i*4.4),0,6.6,.46,mr,gd if v else None)
        B.add((s*X,-(26.5),7.25),(1.6,34,.95),m);B.add((s*(X+5.4),-26,4.4),(.9,44,9.4),m);B.add((s*(X+2.7),-26,7.9),(6.2,36,.35),m)
        for i in range(18):B.add((s*X,-(10+i*1.9),8.0),(1.5,.8,.7),m)
    Y=-56
    for i in range(9):B.add((0,Y+9-i*.75,.14+i*.28),(27-i*.7,14,.30),mr)
    z=2.6;B.add((0,Y-6,z+9.5),(15,16,19),mr);B.add((0,Y+.6,z+7.2),(22,4.4,14.4),mr);B.add((0,Y+.9,z+14.9),(23.2,5.4,1.0),gd);B.add((0,Y-6,z+19.6),(16.2,17,.9),gd);dk=_T.setdefault('dk',rh.mat('dk',(.012,.009,.007)));B.add((0,Y+3.0,z+4.6),(4.6,.5,9.2),dk);cu=M_('cl1',(.10,.09,.26),4);B.add((0,Y+3.2,z+7.2),(4.5,.2,4.0),cu)
    for s in(-1,1):B.add((s*1.55,Y+3.35,z+2.5),(1.4,.2,5.1),gd);column(s*4.0,Y+5.4,z,10.4,.72,goldm(3) if v==0 else mr,gd);column(s*7.2,Y+5.0,z,11.4,.66,mr,gd);column(s*10.,Y+5.0,z,11.4,.66,mr,gd)
    B.add((0,Y+5.1,z+12.0),(22.6,2.6,1.1),mr)
    for i in range(16):B.add((-11+i*1.47,Y+2.6,z+16.0),(.75,.7,1.3),gd)
    B.done()
    for s in(-1,1):column(s*5.6,-9.5,0,1.15,.17,gd);bpy.ops.mesh.primitive_uv_sphere_add(radius=.36,location=(s*5.6,-9.5,1.35));o=bpy.context.object;o.scale=(1,1,.45);o.data.materials.append(gd)
def temple2():temple(1)
P_={k.rstrip('_'):v for k,v in list(globals().items()) if callable(v) and k in 'meadow meadow2 garden desert desert2 mount mount2 valley field vineyard river shore sea_ city city2 village village2 camp camp2 temple temple2 palace room prison cavern grave calvary redsea_ heaven road road2 jerusalem jerusalem2 egypt babylon nineveh rome ruins'.split()}
def bake(k,test):
    t0=time.time();S=start();_T.clear();rh._ST.clear();r=P_[k]() or {};S=bpy.context.scene;R_=S.render;room_=r.get('room');cd=bpy.data.cameras.new('c');cam=link(bpy.data.objects.new('c',cd));S.camera=cam;cam.location=(0,0,HC);cam.rotation_euler=(math.pi/2,0,math.pi);cd.sensor_width=36;cd.sensor_fit='HORIZONTAL';cd.lens=F_/1.5*36;cd.shift_y=(V0+V1)/2/1.5;cd.clip_start=.3;cd.clip_end=4000
    for m in bpy.data.materials:
        if m.users and m.name.split('.')[0] in('dk','iron'):m['rv']=1
    bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,-2990,0 if k in('river','shore','sea') else -900));w=bpy.context.object;w.is_holdout=True;w.visible_diffuse=w.visible_glossy=w.visible_shadow=False;w.name='water'
    if room_:w.hide_render=True
    rh.light(1.05,.38 if not room_ else .30)
    R_.resolution_x,R_.resolution_y=(480,346) if test else (1728,1244);R_.film_transparent=True;C=S.cycles;C.use_adaptive_sampling=True;C.adaptive_threshold=.06;C.max_bounces=3;C.diffuse_bounces=2 if room_ else 1;C.glossy_bounces=1;C.denoising_quality='BALANCED';C.denoising_prefilter='FAST';R_.use_persistent_data=True;R_.threads_mode='FIXED';R_.threads=1 if not test else 2;I=R_.image_settings;I.file_format='PNG';I.color_mode='RGBA';I.color_depth='8';I.compression=10;S.view_settings.view_transform='Standard';S.view_settings.look='None';vl=S.view_layers[0];bg=next(x for x in S.world.node_tree.nodes if x.type=='BACKGROUND');G=[o for o in S.objects if o.name.startswith('glow')];d='/home/claude/rv/pl/'+('t_' if test else '')+k;L=[]
    for g in G:g.hide_render=True;g.data.color=(0,1,0)
    if room_:D=(((.34,-.9,.80),(1,0,0),2.6),((.0,1.,.35),(0,0,1),.75))
    else:D=(((.85,.55,.66),(1,0,0),1.),((-.85,.55,.66),(0,1,0),1.),((-.05,-1.,.26),(0,0,1),1.35))
    for v,c,e in D:
        l=bpy.data.lights.new('k','SUN');l.energy=e*math.pi;l.color=c;l.angle=.06 if not(room_ and c[2]) else 1.2;o=link(bpy.data.objects.new('k',l));o.rotation_euler=Vector(v).to_track_quat('Z','Y').to_euler();o.hide_render=True;L.append(o)
    def go(p,n):C.samples=n;R_.filepath=p;bpy.ops.render.render(write_still=True)
    go(d+'.png',8 if test else 13)
    for lk in list(bg.inputs[1].links):S.world.node_tree.links.remove(lk)
    bg.inputs[1].default_value=0;m=bpy.data.materials.new('LM');m.use_nodes=True;t=m.node_tree;t.nodes.clear();a=N(t,'ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(.75,.75,.75,1);b=N(t,'ShaderNodeBsdfTranslucent');b.inputs[0].default_value=(.75,.75,.75,1);x=N(t,'ShaderNodeMixShader');x.inputs[0].default_value=.12;o=N(t,'ShaderNodeOutputMaterial');t.links.new(a.outputs[0],x.inputs[1]);t.links.new(b.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0]);vl.material_override=m
    for o in L+G:o.hide_render=False
    go(d+'_n.png',8 if test else 9);t.nodes.clear();cdn=N(t,'ShaderNodeCameraData');q=N(t,'ShaderNodeMath',operation='DIVIDE',i={1:-260.});e=N(t,'ShaderNodeMath',operation='EXPONENT');u=N(t,'ShaderNodeMath',operation='SUBTRACT',i={0:1.});em=N(t,'ShaderNodeEmission');o=N(t,'ShaderNodeOutputMaterial');t.links.new(cdn.outputs['View Distance'],q.inputs[0]);t.links.new(q.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],u.inputs[1]);t.links.new(u.outputs[0],em.inputs[0]);t.links.new(em.outputs[0],o.inputs[0]);C.use_denoising=False;S.view_settings.view_transform='Raw';go(d+'_d.png',2);print('PLACE',k,round(time.time()-t0),flush=True)
if __name__=='__main__':
    os.makedirs('/home/claude/rv/pl',exist_ok=True);T='test' in sys.argv
    for k in sys.argv[1:]:
        if k=='test':continue
        if not T and os.path.exists(f'/home/claude/rv/pl/{k}_d.png'):continue
        try:bake(k,T)
        except Exception:
            import traceback;print('FAIL',k,traceback.format_exc()[-700:],flush=True)
