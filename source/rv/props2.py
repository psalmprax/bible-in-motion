import sys
_s=open('props.py').read();exec(_s[:_s.index("if which=='tree':")])
which=sys.argv[1]
def metal(n,c,rough=.3):
    m=mat(n,c,rough);b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Metallic'].default_value=.85;return m
gold=metal('gold',(.85,.56,.17));stone=mat('stone',(.62,.50,.35),.95,(.44,.34,.23),.8,7);pale=mat('pale',(.74,.65,.51),.95,(.60,.51,.38),.5,6);wd=mat('wd',(.24,.14,.07),.85,(.12,.065,.03),.8,12);cam=None
def lathe(c,P,m,seg=32,sub=0):
    V,F=tube([Vector((c[0],c[1],c[2]+z)) for z,_ in P],[max(q,.001) for _,q in P],seg);o=obj('l',V,F,m)
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    return o
def path(P,R,m,seg=12):
    """smooth tube through a few points"""
    A=[Vector(p) for p in P];O=[];Q=[]
    for i in range(len(A)-1):
        p0,p1,p2,p3=A[max(0,i-1)],A[i],A[i+1],A[min(len(A)-1,i+2)]
        for k in range(6):
            w=k/6;O.append(.5*((2*p1)+(p2-p0)*w+(2*p0-5*p1+4*p2-p3)*w*w+(3*p1-p0-3*p2+p3)*w**3));Q.append(R[i]*(1-w)+R[i+1]*w)
    O.append(A[-1]);Q.append(R[-1]);V,F=tube(O,Q,seg);return obj('path',V,F,m)
def beast(coat,B,legs,neck,head,extra=(),vox=.016,sm=6):
    L=[ell('b',c,q,coat,None,3) for c,q in B]
    for P,Q in legs:L.append(path(P,Q,coat,14))
    L.append(path(*neck,coat,16))
    for c,q,a in head:L.append(ell('h',c,q,coat,Matrix.Rotation(math.radians(a),4,'Y'),3))
    L+=list(extra);return fuse(L,vox,coat,sm)
eye=mat('eye',(.004,.003,.003),.12)
def leg(x,y,h,k=1,back=0):
    P=[(x,y,h),(x+(.03 if back else 0),y,h*.72),(x-(.05 if back else -.012),y,h*.45),(x+(.01 if back else 0),y,h*.14),(x+.01,y,.05),(x+.03,y,0)]
    return P,[.115*k,.085*k,.052*k,.036*k,.044*k,.052*k]
def load(n,mats=None,tone=None):
    with bpy.data.libraries.load('/home/claude/b3d/%s.blend'%n) as (a,b):b.objects=list(a.objects)
    return [k for k in b.objects if k]
def put(src,loc,yaw=0,k=1,tone=None,flat=0,skip=()):
    out=[]
    for q in src:
        if any(q.name.startswith(z) for z in skip):continue
        o=q.copy();o.data=q.data.copy();bpy.context.collection.objects.link(o);o.modifiers.clear()
        if tone and q.name.startswith('robe'):o.data.materials.clear();o.data.materials.append(mat('t%d'%R.randrange(10**6),tone,.95,tuple(c*.6 for c in tone),.5,40))
        o.matrix_world=Matrix.Translation(Vector(loc))@(Matrix.Rotation(math.radians(flat),4,'Y') if flat else Matrix.Identity(4))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(k,4)@q.matrix_world;out.append(o)
    return out
TONES=[(.24,.13,.07),(.16,.20,.22),(.34,.26,.16),(.20,.10,.08),(.12,.16,.10),(.40,.32,.22),(.28,.09,.06),(.10,.12,.20),(.45,.38,.27)]
if which=='donkey':
    c=mat('coat',(.25,.215,.19),.95,(.17,.145,.125),.4,26);pa=mat('pa',(.62,.57,.50),.95)
    beast(c,[((0,0,.86),(.42,.215,.235)),((.27,0,.90),(.22,.19,.24)),((-.32,0,.90),(.24,.21,.235))],[leg(.30,-.11,.82),leg(.22,.11,.82),leg(-.36,-.12,.84,1.05,1),leg(-.44,.12,.84,1.05,1)],([(.36,0,.98),(.52,0,1.14),(.64,0,1.30)],[.17,.125,.10]),[((.72,0,1.30),(.17,.085,.10),32),((.83,0,1.22),(.10,.068,.075),36)])
    ell('muz',(.875,0,1.185),(.062,.064,.062),pa,Matrix.Rotation(.6,4,'Y'));ell('e',(.735,-.082,1.335),(.017,.010,.017),eye)
    for y in(-.05,.06):path([(.63,y,1.38),(.60,y*1.5,1.50),(.585,y*1.7,1.63)],[.030,.042,.008],c)
    path([(.30,0,1.16),(.45,0,1.25),(.57,0,1.41)],[.022,.03,.03],eye);path([(-.54,0,.98),(-.62,0,.80),(-.63,0,.52)],[.028,.018,.03],c)
    bl=C_=ell('blanket',(-.02,0,.90),(.27,.236,.235),mat('bl',(.42,.12,.07),.95,(.55,.35,.14),.4,9),None,4);cam=(.10,.80,1.95)
if which=='camel':
    c=mat('coat',(.52,.36,.21),.95,(.40,.26,.145),.4,20)
    beast(c,[((0,0,1.32),(.60,.27,.30)),((.36,0,1.32),(.27,.23,.32)),((-.42,0,1.33),(.27,.24,.28)),((-.02,0,1.66),(.25,.16,.24)),((-.02,0,1.80),(.13,.10,.13))],[leg(.42,-.14,1.24,1.02),leg(.32,.14,1.24,1.02),leg(-.44,-.15,1.26,1.1,1),leg(-.56,.15,1.26,1.1,1)],([(.50,0,1.30),(.80,0,1.22),(1.02,0,1.46),(1.08,0,1.84)],[.20,.125,.10,.088]),[((1.17,0,1.92),(.17,.08,.09),12),((1.30,0,1.875),(.09,.062,.062),20)],vox=.02)
    ell('e',(1.18,-.077,1.955),(.016,.010,.016),eye)
    for y in(-.05,.05):path([(1.06,y,1.97),(1.03,y*1.4,2.05)],[.022,.010],c)
    path([(-.68,0,1.36),(-.76,0,1.15),(-.75,0,.86)],[.025,.016,.03],c);r_=mat('rug',(.38,.07,.05),.95,(.62,.42,.15),.4,8);ell('rug',(-.02,0,1.52),(.36,.275,.23),r_,None,4)
    for x in(-.2,.18):ell('bag',(x,-.27,1.30),(.15,.09,.19),mat('bag',(.40,.28,.16),.95,(.28,.18,.10),.5,14))
    cam=(.22,1.02,2.4)
if which in('horse','chariot'):
    c=mat('coat',(.16,.075,.035),.6,(.09,.04,.02),.2,14);bk=mat('mane',(.02,.012,.008),.8)
    def hrs(dx,dy):
        n0=set(bpy.data.objects);beast(c,[((0,0,1.18),(.52,.25,.27)),((.36,0,1.22),(.26,.225,.30)),((-.40,0,1.23),(.28,.25,.28))],[leg(.40,-.13,1.12,1.12),leg(.30,.13,1.12,1.12),leg(-.44,-.14,1.16,1.2,1),leg(-.56,.14,1.16,1.2,1)],([(.46,0,1.36),(.66,0,1.62),(.80,0,1.86)],[.22,.155,.115]),[((.90,0,1.84),(.20,.095,.115),42),((1.02,0,1.70),(.115,.07,.08),48)],vox=.019)
        ell('e',(.91,-.092,1.90),(.019,.011,.019),eye)
        for y in(-.045,.045):path([(.80,y,1.95),(.79,y*1.2,2.06)],[.030,.006],c)
        for i in range(26):
            t=i/25;x=.44+.36*t;z=1.52+.46*t;path([(x,0,z),(x-.10,-.07-.05*R.random(),z-.05),(x-.12+R.gauss(0,.02),-.13,z-.22-.05*R.random())],[.022,.018,.004],bk,6)
        for i in range(12):path([(-.66,R.gauss(0,.02),1.34),(-.82+R.gauss(0,.03),R.gauss(0,.04),1.12),(-.84+R.gauss(0,.05),R.gauss(0,.05),.60)],[.028,.026,.006],bk,6)
        for o in set(bpy.data.objects)-n0:o.location+=Vector((dx,dy,0))
    hrs(0,0)
    if which=='chariot':
        hrs(.12,.62);rd=mat('rd',(.34,.05,.035),.6,(.24,.035,.025),.3,12)
        V=[];F=[]
        for k in range(20):
            a=math.radians(-100+200*k/19);p=Vector((-1.50+.42*math.cos(a),.3+.42*math.sin(a),0));V+=[p+Vector((0,0,.62)),p+Vector((0,0,1.30-.12*abs(math.sin(a))))]
        for k in range(19):F.append((2*k,2*k+2,2*k+3,2*k+1))
        o=obj('car',V,F,rd);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.03;V,F=tube([V[2*k+1] for k in range(20)],[.028]*20,8);obj('rail',V,F,gold);box((-1.62,.3,.62),(.75,.8,.05),wd)
        for y in(-.18,.80):
            bpy.ops.mesh.primitive_torus_add(major_radius=.44,minor_radius=.032,location=(-1.62,y,.47),rotation=(math.pi/2,0,0),major_segments=48);bpy.context.object.data.materials.append(gold)
            for k in range(8):a=k/8*6.283;path([(-1.62,y,.47),(-1.62+.43*math.cos(a),y,.47+.43*math.sin(a))],[.02,.016],wd,8)
        path([(-1.2,.3,.66),(-.3,.3,.95),(.45,.3,1.22)],[.035]*3,wd);path([(.42,-.12,1.30),(.45,.3,1.34),(.5,.72,1.30)],[.03]*3,wd);cam=(-.33,1.05,3.7)
    else:cam=(.12,1.06,2.35)
if which=='lion':
    c=mat('coat',(.55,.37,.17),.9,(.43,.28,.12),.3,20);mn=mat('mane',(.28,.13,.045),1,(.16,.07,.025),.6,30)
    beast(c,[((0,0,.72),(.46,.20,.21)),((.30,0,.76),(.22,.20,.24)),((-.38,0,.74),(.22,.19,.21))],[leg(.34,-.12,.70,1.15),leg(.24,.12,.70,1.15),leg(-.38,-.13,.72,1.2,1),leg(-.50,.13,.72,1.2,1)],([(.36,0,.84),(.50,0,.94),(.60,0,1.0)],[.20,.17,.14]),[((.66,0,1.02),(.155,.125,.135),8),((.79,0,.965),(.085,.075,.065),10)]+[((x+.03,y,.04),(.085,.055,.045),0) for x,y in((.36,-.12),(.26,.12),(-.37,-.13),(-.49,.13))],vox=.015)
    m=wool([((.46,0,.95),(.17,.21,.25)),((.38,0,.78),(.17,.19,.24)),((.53,0,1.07),(.12,.16,.14))],mn,900,(.02,.045),.012,3);fuzz(m,mn,9000,.045)
    ell('e',(.755,-.088,1.055),(.014,.010,.012),eye);ell('n',(.872,0,.99),(.018,.030,.018),eye);path([(-.58,0,.80),(-.80,0,.62),(-.90,0,.36),(-1.02,0,.34)],[.028,.018,.014,.014],c);ell('tuft',(-1.05,0,.35),(.06,.035,.035),mn);cam=(-.08,.68,2.15)
if which=='animals':
    # a mixed gathering, two by two in spirit
    c=mat('ele',(.30,.275,.265),.95,(.21,.19,.185),.7,12)
    n0=set(bpy.data.objects);beast(c,[((0,0,1.65),(.95,.56,.62)),((.55,0,1.75),(.50,.47,.58)),((-.6,0,1.65),(.48,.50,.55))],[([(x,y,1.4),(x,y,.7),(x,y,.1),(x+.02,y,0)],[.27,.20,.17,.19]) for x,y in((.62,-.28),(.45,.28),(-.62,-.28),(-.80,.28))],([(.85,0,1.9),(1.15,0,2.05),(1.25,0,2.08)],[.45,.40,.36]),[((1.32,0,2.10),(.36,.33,.40),10)],[path([(1.55,0,2.0),(1.78,0,1.55),(1.80,0,1.0),(1.72,0,.52),(1.86,0,.36)],[.19,.145,.105,.075,.055],c,16)],vox=.04,sm=8)
    er=ell('ear',(1.02,-.42,2.02),(.32,.045,.44),c,Matrix.Rotation(-.35,4,'Z')@Matrix.Rotation(.2,4,'Y'),4);iv=mat('iv',(.85,.78,.62),.5);path([(1.50,-.20,1.78),(1.74,-.24,1.60),(1.98,-.22,1.66)],[.06,.045,.008],iv);ell('e',(1.50,-.285,2.16),(.028,.018,.028),eye)
    for o in set(bpy.data.objects)-n0:o.matrix_world=Matrix.Translation((-1.15,.9,0))@o.matrix_world
    g_=mat('gir',(.74,.50,.24),.9);N=g_.node_tree;t=N.nodes.new('ShaderNodeTexCoord');v=N.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=4.6;rp=N.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.05;rp.color_ramp.elements[0].color=(.80,.62,.36,1);rp.color_ramp.elements[1].position=.09;rp.color_ramp.elements[1].color=(.36,.16,.05,1);N.links.new(t.outputs['Object'],v.inputs['Vector']);N.links.new(v.outputs[0],rp.inputs[0]);N.links.new(rp.outputs[0],next(x for x in N.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    n0=set(bpy.data.objects);beast(g_,[((0,0,1.95),(.55,.27,.33)),((.35,0,2.05),(.27,.24,.36))],[leg(.42,-.14,1.9,1.05),leg(.32,.14,1.9,1.05),leg(-.36,-.14,1.85,1.1,1),leg(-.46,.14,1.85,1.1,1)],([(.45,0,2.2),(.72,0,2.95),(.92,0,3.7)],[.25,.15,.105]),[((1.02,0,3.76),(.20,.09,.105),25),((1.15,0,3.69),(.10,.065,.07),25)],vox=.026)
    ell('e',(1.05,-.088,3.80),(.018,.011,.018),eye)
    for y in(-.045,.045):path([(.93,y,3.84),(.91,y,3.98)],[.022,.026],eye)
    for o in set(bpy.data.objects)-n0:o.matrix_world=Matrix.Translation((1.35,.5,0))@Matrix.Scale(.93,4)@o.matrix_world
    fl=mat('fleece',(.95,.90,.80),1,(.80,.72,.58),.5,40);dk=mat('face',(.075,.05,.04),.8);place(sheep(fl,dk,1,0,3),(.35,-.9,0),0);place(sheep(fl,dk,.95,1,4),(1.9,-.9,0),170);cam=(.28,1.93,4.9)
if which=='snake':
    c=mat('sn',(.16,.19,.06),.4,(.30,.24,.06),.3,16);P=[];Q=[]
    for i in range(60):
        t=i/59;a=t*13;q=.42-.26*t;P.append(Vector((q*math.cos(a),q*math.sin(a)*.8,.06+.10*t*2)));Q.append(.012+.052*min(1,t*4))
    for i in range(1,16):t=i/15;P.append(P[59]+Vector((.10*math.sin(t*3),-.02*t,.55*t)));Q.append(.062-.016*t)
    for i in range(1,5):P.append(P[74]+Vector((.045*i,-.005,.02-.012*i)));Q.append((.056,.060,.045,.022)[i-1])
    V,F=tube(P,Q,16);obj('snake',V,F,c);h=P[76];ell('e',h+Vector((.02,-.05,.018)),(.012,.009,.012),gold);path([P[-1],P[-1]+Vector((.07,-.01,-.01)),P[-1]+Vector((.12,-.01,.02))],[.006,.005,.003],mat('to',(.5,.03,.03),.4),6);cam=(.02,.42,1.05)
if which=='dove':
    c=mat('dv',(.94,.93,.90),.8,(.84,.84,.83),.2,30);fuse([ell('b',(0,0,0),(.30,.13,.12),c,Matrix.Rotation(-.25,4,'Y')),ell('n',(.26,0,.09),(.13,.085,.085),c,Matrix.Rotation(-.5,4,'Y')),ell('h',(.36,0,.15),(.085,.072,.075),c)],.012,c,6);path([(.42,0,.145),(.50,0,.125)],[.022,.003],mat('bk',(.45,.22,.12),.5),8);ell('e',(.385,-.066,.168),(.010,.007,.010),eye)
    def feather(a,b,w):
        a,b=Vector(a),Vector(b);d=(b-a);u=d.cross(Vector((0,1,.15))).normalized();V=[];F=[];n=10
        for i in range(n+1):
            t=i/n;q=w*math.sin(math.pi*min(1,.12+t*.86))**.6;V+=[a+d*t-u*q+Vector((0,.012*t*t,0)),a+d*t+Vector((0,-.012,0)),a+d*t+u*q+Vector((0,.012*t*t,0))]
        for i in range(n):F+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
        obj('f',V,F,c)
    for s_,y,k in((1,-.10,1),(1,.12,.9)):
        for i in range(12):t=i/11;feather((.12-.24*t,y-.05*(1-t)*(1 if y<0 else -1),.06),(.10-.95*t*k+.18*(1-t),y*2.4,.98*k-.62*t*t),.055)
        for i in range(9):t=i/8;feather((.12-.22*t,y,.06),(.06-.50*t,y*1.7,.52*k-.26*t),.05)
    for i in range(7):t=i/6-.5;feather((-.26,0,-.05),(-.66,t*.35,-.13+t*.12),.05)
    cam=(-.12,.36,1.5)
if which=='temple':
    fl=mat('floor',(.80,.72,.58),.9,(.68,.60,.47),.4,6)
    for i in range(6):box((0,0,.10+i*.2),(9.2-i*.5,4.4-i*.4,.2),fl,.02)
    z=1.2;box((0,.75,z+2.5),(6.4,2.3,5.0),pale,.04);box((0,-.45,z+4.95),(6.9,1.6,.55),stone,.05);box((0,.4,z+5.35),(7.2,3.2,.28),pale,.05)
    for x in(-2.75,-1.65,1.65,2.75):
        lathe((x,-1.0,z),[(0,.36),(.12,.36),(.14,.30),(.25,.27),(3.9,.225),(4.0,.27),(4.1,.24),(4.35,.36),(4.6,.40),(4.72,.40)],pale,28);lathe((x,-1.0,z+4.02),[(0,.235),(.06,.27),(.12,.235)],gold,28)
    for x in(-.55,.55):
        lathe((x*1.9,-1.05,z),[(0,.34),(.14,.34),(.18,.26),(3.7,.23),(3.9,.33),(4.2,.36),(4.45,.24),(4.7,.40)],metal('br',(.55,.32,.13),.35),28)
    c=arch((0,-.6,z),1.5,3.4,.9,stone);w=[o for o in bpy.data.objects if o.name.startswith('box')][6];cut(w,c);box((-.36,-.22,z+1.35),(.70,.06,2.7),gold,.02);box((.36,-.22,z+1.35),(.70,.06,2.7),gold,.02);g=glow((1,.72,.32),.9);box((0,-.12,z+1.7),(1.5,.02,3.4),g,0)
    for x in(-.36,.36):
        for k in range(4):box((x,-.26,z+.42+k*.62),(.46,.03,.44),metal('gd2',(.95,.68,.26),.25),.03)
    for i in range(15):box((-3.5+i*.5,-.95,z+5.6),(.22,.22,.28),pale,.02)
    cam=(0,3.55,9.6)
if which=='city':
    def twr(x,y,w,h,m):
        o=box((x,y,h/2),(w,w,h),m,.04);box((x,y,h+.06),(w*1.14,w*1.14,.14),pale,.02)
        for a in range(4):
            for e in(-1,1):box((x-w*.5+w*(a+.5)/4*1.02,y+e*w*.52,h+.24),(w*.15,w*.12,.24),m,.01)
        return o
    g=glow((1,.66,.28),1.0)
    for i in range(46):
        x=R.uniform(-3.7,3.7);y=R.uniform(.9,3.4);h=1.25+(y-.9)*.62+R.random()*.6-abs(x)*.10;w=R.uniform(.55,1.0);m=R.choice((pale,stone,mat('pl%d'%i,(.70+R.random()*.1,.58+R.random()*.08,.42),.95,(.58,.47,.33),.4,6)));box((x,y,h/2),(w,w*.9,h),m,.03);box((x,y,h+.03),(w*1.06,w*.96,.07),pale,.01)
        if R.random()<.8:box((x+R.uniform(-.15,.15),y-w*.45-.004,h-.32),(.10,.02,.18),g,0)
    for i in range(3):lathe((-2.0+i*2.1,2.6+.3*i,2.3+.5*(i%2)),[(0,.42),(.25,.42),(.45,.34),(.62,.18),(.70,.01)],pale,24,1)
    b=box((-2.35,0,.72),(3.4,.42,1.44),stone,.03);b=box((2.35,0,.72),(3.4,.42,1.44),stone,.03)
    for i in range(34):
        x=-4.0+i*.242
        if abs(x)>.7:box((x,-.16,1.55),(.13,.10,.20),stone,.01)
    for i in range(170):
        x=R.uniform(-4,4);z_=R.uniform(.08,1.35)
        if abs(x)>.95:box((x,-.222-i*.0004,z_),(R.uniform(.16,.34),.03,.11),R.choice((stone,pale)),.02)
    for x,h in((-.82,2.3),(.82,2.3),(-4.0,2.0),(4.0,2.0)):twr(x,-.05,.62,h,stone)
    t=box((0,0,1.0),(1.1,.5,2.0),stone,.03);c=arch((0,-.2,0),.74,1.35,1.2,stone);cut(t,c);box((0,.12,.65),(.8,.05,1.4),mat('gate',(.16,.085,.04),.8,(.08,.04,.02),.6,10),0)
    for k in range(3):box((0,.09,.25+k*.36),(.76,.02,.04),metal('ir',(.2,.18,.16),.5),0)
    cam=(0,2.25,9.2)
if which=='ark':
    n=40;V=[];F=[];q=13
    for i in range(n):
        t=i/(n-1)*2-1;x=t*4.2;w=1.15*(1-abs(t)**4)+.04;top=1.55+.55*abs(t)**3;kl=.05+.75*abs(t)**4
        for k in range(q):a=k/(q-1)*2-1;V.append(Vector((x,w*math.copysign(abs(a)**.45,a),kl+(top-kl)*abs(a)**2.4)))
    for i in range(n-1):
        for k in range(q-1):F.append((i*q+k,i*q+k+1,(i+1)*q+k+1,(i+1)*q+k))
    pl=mat('pl',(.27,.15,.075),.85,(.15,.08,.04),.8,6);o=obj('hull',V,F,pl);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.06;x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=1;w2=mat('w2',(.36,.22,.115),.85,(.21,.12,.06),.6,8)
    for j in range(8):
        P=[]
        for i in range(n):t=i/(n-1)*2-1;w=1.15*(1-abs(t)**4)+.04;top=1.55+.55*abs(t)**3;kl=.05+.75*abs(t)**4;a=1-j*.075;P.append(Vector((t*4.2,-w*a**.45-.035,kl+(top-kl)*a**2.4)))
        V,F=tube(P,[.022 if j else .06]*n,8);obj('pk',V,F,w2)
    h=box((0,0,2.05),(5.6,1.7,1.15),pl,.02);V=[Vector((x,y,z)) for x in(-3.0,3.0) for y,z in((-1.05,2.58),(0,3.35),(1.05,2.58))];o=obj('roof',V,[(0,1,4,3),(1,2,5,4),(0,3,5,2),(0,2,1),(3,4,5)],w2,False);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.07
    for i in range(24):path([(-2.95+i*.257,-1.10,2.59),(-2.95+i*.257,-.02,3.40)],[.022,.022],pl,6)
    for i in range(9):box((-2.4+i*.6,-.86,2.15),(.24,.03,.34),mat('dk',(.012,.009,.007)),0)
    for k in range(5):box((0,-.865,1.64+k*.21),(5.6,.02,.02),w2,0)
    cam=(0,1.65,9.0)
if which=='tent':
    m=mat('gt',(.115,.075,.055),1,(.24,.17,.12),.5,5);m2=mat('gt2',(.52,.40,.27),1,(.40,.29,.19),.5,6);nx,ny=60,36
    def sh(w,d,ps,m,ox=0,oy=0):
        V=[];F=[]
        for j in range(ny+1):
            for i in range(nx+1):
                x=(i/nx-.5)*w;y=(j/ny-.5)*d;z=max(p[2]*math.exp(-(((x-p[0])/p[3])**2+((y-p[1])/p[4])**2)**.62) for p in ps);e=max(abs(x)/(w/2),abs(y)/(d/2));V.append(Vector((x+ox,y+oy,max(.02,.34+z*1.0-.30*e**3+.015*math.sin(x*18)))))
        for j in range(ny):
            for i in range(nx):F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
        o=obj('tent',V,F,m);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.03;x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=1
    sh(4.2,2.6,[(-1.1,-.4,1.55,1.5,1.3),(.1,-.4,1.75,1.4,1.3),(1.25,-.4,1.5,1.5,1.3)],m)
    dk=mat('in',(.03,.02,.014));V=[];F=[]
    for i in range(41):x=-1.55+i*3.1/40;h=.95+.42*max(math.exp(-((x-p)/.55)**2) for p in(-1.1,.1,1.25));V+=[Vector((x,-1.02,0)),Vector((x,-.98,h))]
    for i in range(40):F.append((2*i,2*i+2,2*i+3,2*i+1))
    obj('open',V,F,dk);V=[];F=[]
    for i in range(41):x=-1.9+i*1.05/40;V+=[Vector((x,-1.16+.05*math.sin(i*1.1),0)),Vector((x,-1.10,.95+.35*math.exp(-((x+1.1)/.6)**2)))]
    for i in range(40):F.append((2*i,2*i+2,2*i+3,2*i+1))
    obj('flap',V,F,m2)
    for x in(-1.1,.1,1.25):path([(x,-1.08,0),(x,-1.06,1.45)],[.03,.03],wd)
    for x,k in((-2.6,-1),(2.6,1)):path([(x,-1.3,.0),(k*1.75,-.9,.72)],[.012,.012],m2,6)
    g=glow((1,.55,.2),1.2);ell('lamp',(.55,-1.08,.75),(.05,.03,.075),g);box((.62,-1.15,.03),(1.3,.4,.05),mat('rg',(.42,.09,.06),.95,(.62,.40,.14),.3,7),.01);lathe((-.35,-1.15,0),[(0,.10),(.15,.17),(.32,.13),(.42,.07),(.48,.09)],mat('pot',(.42,.19,.09),.8,(.30,.12,.06),.3,20),24,1);cam=(0,.92,5.1)
if which=='altar':
    for i in range(70):
        l=i//14;a=(i%14)/14*6.283+l*.22;q=.17+R.random()*.05;p=ell('st',(.62*math.cos(a)*(1-l*.05),.46*math.sin(a),.12+l*.19),(q,q*.85,.115),stone,Matrix.Rotation(a,4,'Z'),3);rock(p,.10,.16,i%7+40)
    for i in range(16):
        x=R.uniform(-.45,.45);y=R.uniform(-.25,.25);p=ell('tp',(x,y,1.0),(.24,.2,.08),stone,None,3);rock(p,.06,.15,i%5+60)
    for i in range(11):
        a=R.uniform(-.35,.35)+(math.pi/2 if i%3==0 else 0);c=Vector((R.uniform(-.12,.12),R.uniform(-.15,.15),1.10+i*.035));d=Vector((math.cos(a),math.sin(a),R.uniform(-.05,.05)))*.55;path([c-d,c,c+d],[.05,.055,.045],wd,10)
    cam=(0,.72,1.75)
if which=='crosses':
    bl=[ell('r',c,q,stone,None,3) for c,q in(((0,.3,-.2),(3.0,1.2,1.15)),((-.9,.3,.2),(1.3,.9,.75)),((1.1,.3,.15),(1.4,.9,.72)),((0,.3,.45),(1.1,.8,.72)))];m=mat('hill',(.36,.29,.21),.95,(.22,.17,.12),1,5);o=fuse(bl,.05,m,3);rock(o,-.35,.6,1);o.modifiers[-1].texture.weight_1=-1;o.modifiers[-1].texture.weight_2=1;rock(o,.10,.12,2,'CLOUDS')
    for x,z,h,k in((0,.95,2.5,1),(-1.55,.62,2.0,.82),(1.6,.6,2.0,.82)):
        t=z+h;box((x,.05,z+h/2-.2),(.16*k,.14*k,h+.4),wd,.02);box((x,-.03,t-.50*k),(1.35*k,.12*k,.15*k),wd,.02);path([(x-.10*k,-.10,t-.42*k),(x+.10*k,-.10,t-.58*k)],[.02,.02],mat('rp',(.35,.26,.15),1),6)
    cam=(0,2.05,6.7)
if which=='throne':
    for i in range(4):box((0,-.2+i*.18,.09+i*.18),(3.0-i*.42,1.8-i*.3,.18),pale,.02)
    z=.72;box((0,.3,z+.30),(1.05,.85,.60),gold,.04);box((0,.68,z+1.15),(1.05,.14,1.7),gold,.05);rd=mat('cu',(.33,.03,.05),.9,(.25,.02,.035),.3,14);box((0,.24,z+.64),(.84,.74,.10),rd,.05);box((0,.60,z+1.25),(.78,.06,1.15),rd,.04)
    for x in(-.52,.52):box((x,.25,z+.86),(.12,.8,.10),gold,.03);path([(x,-.10,z),(x,-.12,z+.5),(x,-.10,z+.86)],[.06,.045,.055],gold);ell('kn',(x,-.14,z+.93),(.075,.075,.075),gold);path([(x,.68,z),(x,.68,z+2.05)],[.055,.05],gold);ell('kt',(x,.68,z+2.13),(.08,.08,.10),gold)
    c=ell('sun',(0,.66,z+2.02),(.40,.06,.40),gold,None,4)
    for k in range(9):a=math.pi*k/8;path([(.36*math.cos(a),.66,z+2.02+.36*math.sin(a)),(.60*math.cos(a),.66,z+2.02+.60*math.sin(a))],[.03,.004],gold,8)
    cam=(0,1.68,3.6)
if which=='manger':
    hay=mat('hay',(.72,.54,.22),.95,(.55,.38,.13),.3,30);lin=mat('lin',(.90,.86,.77),.95,(.78,.72,.60),.4,40)
    for y in(-.26,.26):
        for k in range(3):box((0,y*(1+k*.10),.36+k*.115),(1.15,.03,.105),wd,.01)
    for x in(-.56,.56):
        box((x,0,.48),(.035,.50,.34),wd,.01)
        for y in(-1,1):path([(x,y*.30,0),(x,-y*.18,.62)],[.035,.03],wd,8)
    V=[];F=[]
    for i in range(5200):
        x=R.gauss(0,.26);y=R.gauss(0,.12);z_=.60+.10*math.exp(-(x/.3)**2)+R.gauss(0,.03)
        if abs(x)>.62:continue
        p=Vector((x,y,z_));d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.35))).normalized()*R.uniform(.06,.15);u=d.cross(Vector((R.random(),R.random(),1))).normalized()*.0045;n=len(V);V+=[p-u,p+u,p+d+u,p+d-u];F.append((n,n+1,n+2,n+3))
    obj('hay',V,F,hay,False);ell('hb',(0,0,.58),(.52,.23,.12),hay)
    b=fuse([ell('b',(.05,-.06,.76),(.25,.105,.095),lin),ell('b2',(-.17,-.06,.775),(.12,.10,.095),lin)],.010,lin,4);t=bpy.data.textures.new('w','WOOD');t.noise_scale=.05;ell('head',(-.29,-.085,.795),(.072,.066,.072),mat('sk',(.42,.23,.14),.55,sss=.1));ell('cap',(-.315,-.075,.805),(.068,.075,.078),lin)
    cam=(0,.50,1.45)
if which=='bush':
    lf=[mat('l%d'%i,c,.7) for i,c in enumerate(((.10,.13,.04),(.17,.20,.07),(.55,.24,.05),(.95,.50,.10)))];tips=[]
    for i in range(30):
        a=R.uniform(-1.25,1.25);b=R.uniform(-.8,.8);l=R.uniform(.6,1.15);d=Vector((math.sin(a),math.sin(b)*.6,math.cos(a)*.95+.2));P=[(0,0,0),tuple(d*l*.4+Vector((0,0,.05))),tuple(d*l*.75+Vector((R.gauss(0,.06),0,.05))),tuple(d*l)];path(P,[.028,.018,.012,.004],wd,7);tips+=[d*l*t for t in(.5,.65,.8,.95,1.0)]
    for q,m in enumerate(lf):
        V=[];F=[]
        for i in range((5200,4600,1500,900)[q]):
            p=R.choice(tips)+Vector((R.gauss(0,.09),R.gauss(0,.09),R.gauss(0,.08)));d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(.2,.8))).normalized();u=d.cross(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))).normalized();l=R.uniform(.04,.08);n=len(V);V+=[p,p+d*l*.5+u*.014,p+d*l,p+d*l*.5-u*.014];F.append((n,n+1,n+2,n+3))
        obj('lv',V,F,m,False)
    cam=(0,.62,2.35)
if which=='well':
    for l in range(5):
        for i in range(16):
            a=i/16*6.283+l*.19;p=box((0,0,0),(.27,.17,.165),R.choice((stone,pale)),.03);p.matrix_world=Matrix.Translation((.68*math.cos(a),.68*math.sin(a),.09+l*.175))@Matrix.Rotation(a+math.pi/2,4,'Z')
    for i in range(16):a=i/16*6.283;p=box((0,0,0),(.30,.26,.09),pale,.025);p.matrix_world=Matrix.Translation((.68*math.cos(a),.68*math.sin(a),.93))@Matrix.Rotation(a+math.pi/2,4,'Z')
    ell('wt',(0,0,.70),(.60,.60,.01),mat('wt',(.01,.02,.03),.05))
    for x in(-.80,.80):path([(x,0,0),(x,0,2.0)],[.06,.05],wd)
    path([(-.95,0,1.92),(.95,0,1.92)],[.05,.05],wd);path([(0,0,1.90),(.0,0,1.30)],[.014,.014],mat('rp',(.45,.34,.20),1),6);ell('rl',(0,0,1.92),(.20,.09,.09),mat('rp2',(.45,.34,.20),1));pot=mat('pot',(.42,.19,.09),.8,(.30,.12,.06),.3,20)
    lathe((0,0,.98),[(0,.08),(.05,.13),(.20,.15),(.30,.12),(.32,.13)],wd,24);lathe((-1.12,-.45,0),[(0,.10),(.15,.17),(.32,.14),(.44,.07),(.52,.10)],pot,28,1);lathe((1.10,-.5,0),[(0,.08),(.12,.14),(.26,.11),(.36,.055),(.42,.08)],pot,28,1);cam=(0,1.02,2.7)
if which=='tomb':
    m=mat('rock',(.46,.39,.30),.95,(.26,.21,.155),1,5);bl=[ell('r',(x,y,z),(a,b,c),m,None,3) for x,y,z,a,b,c in((0,.6,.3,1.9,1.1,1.35),(-1.0,.5,.2,1.1,.9,1.1),(1.1,.5,.2,1.2,.9,1.15),(.1,.7,1.0,1.1,.8,.95),(-1.8,.5,-.1,.8,.7,.8),(1.9,.5,-.1,.8,.7,.8))];o=fuse(bl,.032,m,3)
    for i,(am,sc) in enumerate(((-.40,.80),(-.18,.34),(-.06,.13))):rock(o,am,sc,1+i);t=o.modifiers[-1].texture;t.weight_1=-1;t.weight_2=1;o.modifiers[-1].mid_level=.3
    apply(o);c=arch((-.15,-.4,-.05),.86,1.32,2.2,m);cut(o,c);box((-.15,.55,.6),(1.1,.05,1.5),glow((1,.86,.58),.85),0);fr=arch((-.15,-.62,-.02),1.12,1.48,.22,pale);cut(fr,arch((-.15,-.6,-.1),.80,1.32,.6,m))
    bpy.ops.mesh.primitive_cylinder_add(radius=.62,depth=.20,vertices=64,location=(.92,-.80,.60),rotation=(math.pi/2,0,0));w=bpy.context.object;w.data.materials.append(pale);x=w.modifiers.new('b','BEVEL');x.width=.03;x.segments=3;x=w.modifiers.new('u','SUBSURF');x.subdivision_type='SIMPLE';x.levels=x.render_levels=3;rock(w,.05,.2,8,'CLOUDS');bpy.ops.mesh.primitive_torus_add(major_radius=.40,minor_radius=.018,location=(.92,-.905,.60),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(stone)
    box((-.15,.15,.18),(.62,.5,.10),pale,.02);box((.35,-.70,.0),(2.6,.5,.10),stone,.02);cam=(.05,1.42,4.9)
if which=='scroll':
    pp=mat('pp',(.80,.66,.43),.95,(.68,.53,.32),.4,8);ink=mat('ink',(.07,.04,.025),.9);t=box((0,.1,.36),(1.7,.75,.06),wd,.015)
    for x in(-.72,.72):
        for y in(-.18,.36):path([(x,y,0),(x,y,.35)],[.04,.045],wd)
    n=60;V=[];F=[]
    for i in range(n+1):
        u=i/n*2-1;V+=[Vector((u*.44,-.12,.405+.05*abs(u)**6+.012*math.sin(u*3))),Vector((u*.44,.24,.56+.05*abs(u)**6+.012*math.sin(u*3)))]
    for i in range(n):F.append((2*i,2*i+2,2*i+3,2*i+1))
    o=obj('page',V,F,pp);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.006
    for s_ in(-1,1):path([(s_*.475,-.15,.45),(s_*.475,.06,.535),(s_*.475,.27,.62)],[.055]*3,pp,20);path([(s_*.475,-.24,.41),(s_*.475,.36,.66)],[.018,.018],wd);
    for c_ in range(3):
        for l in range(9):
            y=-.075+l*.034;x0=-.36+c_*.255;x=x0
            while x<x0+.20:w=R.uniform(.012,.03);box((x+w/2,y,.4265+(y+.12)*.4167),(w,.0085,.002),ink,0);x+=w+.009
    pot=mat('pot',(.46,.21,.10),.75,(.33,.14,.07),.3,18);lathe((.70,.05,.39),[(0,.05),(.015,.075),(.05,.07),(.065,.035)],pot,24,1);ell('fl',(.70,-.02,.52),(.016,.014,.05),glow((1,.62,.2),6));lathe((-.70,.1,.39),[(0,.045),(.03,.06),(.09,.05),(.11,.03)],pot,24,1);path([(-.70,.1,.46),(-.66,.1,.62),(-.58,.1,.80)],[.006,.007,.018],mat('q',(.88,.85,.78),.9),7);cam=(0,.42,1.95)
if which=='tablets':
    gr=mat('gr',(.52,.49,.45),.95,(.36,.34,.31),.8,9);dk=mat('dk',(.10,.09,.08));bs=ell('b',(0,.1,-.05),(.95,.45,.24),stone,None,3);rock(bs,.2,.3,3)
    for s_ in(-1,1):
        P=[(-.27,0),(.27,0)]+[(.27*math.cos(math.pi*i/14),.62+.27*math.sin(math.pi*i/14)) for i in range(15)];V=[];k=len(P)
        for y in(-.045,.045):V+=[Vector((x,y,z)) for x,z in P]
        o=obj('tb',V,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],gr,False);x=o.modifiers.new('b','BEVEL');x.width=.018;x.segments=3
        M=Matrix.Translation((s_*.29,-.02,.14))@Matrix.Rotation(s_*.06,4,'Y')@Matrix.Rotation(-.10,4,'X');o.matrix_world=M
        for l in range(6):
            z=.76-l*.115;x=-.19+(.05 if l==0 else 0)
            while x<.17-(.05 if l==0 else 0):w=R.uniform(.02,.055);q=box((0,0,0),(w,.012,.042),dk,0);q.matrix_world=M@Matrix.Translation((x+w/2,-.045,z));x+=w+.022
    cam=(0,.56,1.6)
if which=='wheat':
    g_=[mat('w%d'%i,c,.8) for i,c in enumerate(((.62,.44,.15),(.76,.57,.23),(.50,.34,.11)))]
    for i in range(430):
        x=R.uniform(-1.5,1.5);y=R.uniform(-.5,.6);h=R.uniform(.72,1.0);b=R.gauss(.06,.05);m=R.choice(g_);path([(x,y,0),(x+b*.3,y,h*.55),(x+b,y,h)],[.007,.006,.004],m,4);d=Vector((b*.8+.03,0,.16));t=Vector((x+b,y,h))
        for k in range(7):ell('gr',t+d*(k/7)+Vector(((k%2-.5)*.026,0,0)),(.011,.011,.021),m,Matrix.Rotation((k%2-.5)*.7,4,'Y'),1)
        for k in range(4):path([t+d*.7,t+d*1.0+Vector((R.gauss(0,.03),0,.11))],[.002,.001],m,3)
    cam=(0,.58,3.0)
if which=='vine':
    lf=[mat('l%d'%i,c,.6,tuple(x*.6 for x in c),0,9) for i,c in enumerate(((.12,.20,.05),(.20,.30,.09),(.32,.38,.14)))];gp=mat('gp',(.13,.03,.13),.28)
    for x in(-1.15,0,1.15):path([(x,0,0),(x,0,1.45)],[.045,.04],wd)
    path([(-1.4,0,1.38),(1.4,0,1.38)],[.03,.03],wd);path([(-1.4,0,.92),(1.4,0,.92)],[.012,.012],wd)
    for x in(-.62,.55):path([(x,0,0),(x+.10,-.05,.35),(x-.05,.03,.75),(x+.08,0,1.36)],[.075,.06,.05,.035],wd);path([(x,0,1.3),(x-.5,-.04,1.42),(x-.9,0,1.34)],[.035,.025,.012],wd);path([(x,0,1.3),(x+.5,-.04,1.44),(x+.9,0,1.34)],[.035,.025,.012],wd)
    pts=[Vector((R.uniform(-1.45,1.45),R.gauss(-.02,.10),1.36+R.gauss(0,.13)-(.28*R.random() if R.random()<.4 else 0))) for i in range(620)]
    for q in range(3):
        V=[];F=[]
        for p in pts[q::3]:
            a=R.random()*6.28;t=R.uniform(-.7,.2);k=R.uniform(.05,.09);X_=Vector((math.cos(a),0,math.sin(a)));Y_=Vector((-math.sin(a),t,math.cos(a))).normalized();n=len(V);out=[(0,-.2),(.5,-.75),(.55,-.2),(1,.1),(.5,.35),(.35,.95),(0,.7),(-.35,.95),(-.5,.35),(-1,.1),(-.55,-.2),(-.5,-.75)];V.append(p-Vector((0,.012,0)));V+=[p+(X_*u+Y_*v)*k for u,v in out];F+=[(n,n+1+i,n+1+(i+1)%12) for i in range(12)]
        obj('lv',V,F,lf[q],False)
    for x,z in((-1.02,1.18),(-.55,1.10),(-.18,1.20),(.28,1.12),(.74,1.18),(1.12,1.10)):
        for i in range(38):t=R.random();q=.095*(1-t)**.7;a=R.random()*6.28;ell('g',(x+q*math.cos(a),-.12+q*math.sin(a)*.7,z-t*.30),(.027,)*3,gp,None,2)
    cam=(0,.80,2.95)
if which=='crowd':
    A=load('crew');B=load('woman');T_=load('teacher');i=0
    for y,n_,x0 in((1.1,6,-2.3),(.45,5,-1.95),(-.25,4,-1.55)):
        for k in range(n_):x=x0+k*.92+R.uniform(-.12,.12);put(B if (i%3==1) else A,(x,y+R.uniform(-.1,.1),0),R.uniform(-28,28)+(180 if i%3!=1 else 28),R.uniform(.92,1.04),TONES[i%9]);i+=1
    put(A,(1.95,-.35,0),165,.64,TONES[5]);cam=(.0,1.12,5.3)
if which=='family':
    A=load('crew');B=load('woman');put(A,(-.42,.05,0),168,1,TONES[0]);put(B,(.36,0,0),8,.95);put(A,(.02,-.35,0),185,.58,TONES[2]);cam=(0,.93,2.15)
if which=='heal':
    A=load('crew');K=load('kneel');T_=load('teacher');put(T_,(.42,.1,0),20,1);put(K,(-.42,-.15,0),-10,1);cam=(.05,1.06,2.4)
if which=='lying':
    A=load('crew');M=Matrix.Translation((-.92,0,.16))@Matrix.Rotation(math.radians(90),4,'Y')
    for o in put(A,(0,0,0),-90,1,TONES[8]):o.matrix_world=M@o.matrix_world
    mt=mat('mt',(.45,.30,.15),.95,(.60,.44,.24),.5,10);box((0,0,.04),(2.1,.78,.07),mt,.03);ell('pl',(-.86,0,.13),(.17,.27,.08),mat('pi',(.70,.62,.48),.95));c=sheet(1.35,1.15,.03,(.32,0,.62),mat('bk',(.22,.27,.33),.95,(.15,.19,.24),.5,20))
    for o in list(bpy.data.objects):
        if o is not c and o.type=='MESH' and o.users_collection:collide(o,.01)
    cloth(c,35,mass=.3,bend=.4);finish(c,1,.012);cam=(0,.35,2.25)
if which=='soldiers':
    A=load('soldier')
    for x,y,yaw in((-.95,.1,6),(.05,-.25,-3),(1.0,.15,-10)):put(A,(x,y,0),yaw,1)
    cam=(.05,1.22,3.1)
if which=='ship':
    w2=mat('w2',(.36,.22,.12),.85,(.20,.11,.055),.6,12);sail=mat('sail',(.78,.67,.48),.95,(.64,.52,.35),.4,10);st=mat('st',(.40,.075,.045),.95,(.30,.05,.03),.4,10);rope=mat('rope',(.18,.12,.07),.9);n=44;m_=9;V=[];F=[];rl=[]
    def H_(t):return .72*(1-abs(t)**3)+.02,1.15+.75*max(0,-t)**2.2+.85*max(0,t)**2.6,.02+.85*abs(t)**4
    for i in range(n):
        t=i/(n-1)*2-1;w,top,kl=H_(t)
        for k in range(2*m_+1):a=k/m_-1;V.append(Vector((t*2.9,w*math.copysign(abs(a)**.5,a),kl+(top-kl)*abs(a)**2)))
        rl.append(Vector((t*2.9,-w,top)))
    q=2*m_+1
    for i in range(n-1):
        for k in range(q-1):F.append((i*q+k,i*q+k+1,(i+1)*q+k+1,(i+1)*q+k))
    o=obj('hull',V,F,wd);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.05;x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=1
    for j in range(7):
        P=[]
        for i in range(n):t=i/(n-1)*2-1;w,top,kl=H_(t);a=1-j*.09;P.append(Vector((t*2.9,-w*a**.5-.03,kl+(top-kl)*a**2)))
        V,F=tube(P,[.05 if j==0 else .016]*n,8);obj('pk',V,F,w2)
    path([(2.86,0,1.95),(3.15,0,2.45),(2.95,0,2.85),(2.70,0,2.75)],[.09,.07,.05,.03],w2);box((-2.15,0,1.75),(1.0,.85,.55),wd,.02);box((-2.15,0,2.06),(1.15,1.0,.07),w2,.02);path([(.15,0,.2),(.15,0,4.6)],[.085,.05],w2);path([(-1.75,-.08,4.12),(2.05,-.08,4.20)],[.05,.05],w2)
    nx,nz=60,44;V=[];F=[]
    for j in range(nz+1):
        for i in range(nx+1):u=i/nx;v=j/nz;b_=math.sin(math.pi*u)*math.sin(math.pi*min(1,v*.9+.06));V.append(Vector((-1.68+3.66*u+.0*v,-.12-.75*b_,4.10+.08*u-2.05*v+.10*math.sin(math.pi*u)*v)))
    for j in range(nz):
        for i in range(nx):F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
    o=obj('sail',V,F,sail);o.data.materials.append(st);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.015
    for p,k in zip(o.data.polygons,range(len(F))):p.material_index=1 if (k%nx)//6%2 else 0
    for a,b in(((.15,0,4.5),(-2.8,0,1.95)),((.15,0,4.5),(2.9,0,2.1)),((-1.6,-.1,2.05),(-2.0,-.6,1.4)),((1.95,-.1,2.1),(2.3,-.4,1.5))):path([a,b],[.013,.013],rope,6)
    cam=(.1,2.3,6.6)
if cam:camera(*cam)
render(which+'.png',int(sys.argv[2]) if len(sys.argv)>2 else 40)
