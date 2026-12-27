import sys
_t=open('props2.py').read();exec(_t[:_t.index("if which=='donkey':")])
w=which;glw=glow((1,.66,.28),1.0);sand=mat('sand',(.76,.60,.36),.95,(.62,.47,.27),.5,5);mud=mat('mud',(.56,.36,.21),.95,(.42,.26,.14),.6,6);blue=mat('blue',(.03,.12,.38),.35,(.02,.08,.26),.3,10);marb=mat('marb',(.82,.79,.72),.6,(.70,.67,.60),.2,5);roof=mat('roof',(.46,.17,.08),.85,(.32,.11,.05),.5,14);dk=mat('dk',(.05,.035,.025))
def pal(x,y,z,h,q=.10,m=marb):lathe((x,y,z),[(0,q*1.5),(.05,q*1.5),(.08,q*1.05),(h-.12,q*.85),(h-.08,q*1.2),(h,q*1.5)],m,18)
def houses(n,ms,x0=3.7,y0=.9,y1=3.2,base=1.0,win=True,cap=pale):
    for i in range(n):
        x=R.uniform(-x0,x0);y=R.uniform(y0,y1);h=base+(y-y0)*.55+R.random()*.5-abs(x)*.08;q=R.uniform(.5,.95);box((x,y,h/2),(q,q*.9,h),R.choice(ms),.03);box((x,y,h+.03),(q*1.06,q*.96,.07),cap,.01)
        if win and R.random()<.8:box((x+R.uniform(-.15,.15),y-q*.45-.004,h-.32),(.10,.02,.18),glw,0)
def wall(m,h,cap,step=.26,x1=4.1,gap=.75):
    for s in(-1,1):box((s*(x1+gap)/2,0,h/2),(x1-gap,.42,h),m,.03)
    for i in range(int(2*x1/step)+1):
        x=-x1+i*step
        if abs(x)>gap:box((x,-.16,h+.10),(step*.55,.10,.20),cap,.01)
def pyr(x,y,s,h,m):
    n=16
    for i in range(n):t=i/n;box((x,y,h*(t+.5/n)),(s*(1-t),s*(1-t),h/n*1.01),m,.01)
if w=='egypt':
    pyr(-1.9,4.6,4.4,3.3,sand);pyr(1.5,5.6,3.6,2.7,sand);pyr(3.6,4.9,2.1,1.5,sand);houses(16,[sand,pale],3.9,1.1,2.4,.55,True)
    for s in(-1,1):
        V=[V3 for V3 in(Vector((s*.55,-.3,0)),Vector((s*1.95,-.3,0)),Vector((s*1.95,.5,0)),Vector((s*.55,.5,0)),Vector((s*.62,-.12,2.1)),Vector((s*1.78,-.12,2.1)),Vector((s*1.78,.35,2.1)),Vector((s*.62,.35,2.1)))];obj('py',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],sand,False);box((s*1.2,.1,2.16),(1.30,.66,.14),pale,.04)
        for k,(z,h) in enumerate(((.55,.55),(1.25,.5))):
            for i in range(4):q=s*(.82+i*.26);yy=-.3+.18*z/2.1-.03;box((q,yy,z),(.10,.03,h*.8),(blue,mat('rd',(.45,.08,.04),.8),gold)[(i+k)%3],.01)
        pal(s*2.4,-.5,0,1.5,.14,sand);V,F=tube([Vector((s*.40,-.95,0)),Vector((s*.40,-.95,2.3)),Vector((s*.40,-.95,2.55))],[.13,.085,.003],4);obj('ob',V,F,pale,False)
    box((0,.05,1.25),(1.2,.4,.30),pale,.03);box((0,.18,.55),(1.1,.05,1.15),dk,0)
    for x in(-3.3,3.4):
        path([(x,-.3,0),(x+.10,-.3,.8),(x+.05,-.3,1.5)],[.07,.055,.045],wd)
        for i in range(12):a=i/12*6.283;path([(x+.05,-.3,1.5),(x+.05+.35*math.cos(a),-.3+.3*math.sin(a),1.68),(x+.05+.62*math.cos(a),-.3+.5*math.sin(a),1.38)],[.03,.05,.006],mat('pl',(.10,.19,.05),.7),6)
    cam=(0,1.75,9.7)
if w=='babylon':
    z=0
    for l in range(6):q=3.3-l*.5;box((-1.1,4.2,z+.33),(q,q*.8,.66),(mud,mud,mat('b2',(.40,.20,.11),.95),mud,pale,blue)[l],.03);box((-1.1,4.2,z+.67),(q*1.03,q*.83,.07),pale,.01);z+=.66
    houses(30,[mud,stone,mud],3.9,.9,2.9,.95);wall(mud,1.45,pale)
    for s in(-1,1):
        box((s*.88,-.05,1.15),(.72,.62,2.3),blue,.03);box((s*.88,-.05,2.34),(.80,.70,.10),gold,.02)
        for i in range(4):box((s*.88-.27+i*.18,-.30,2.46),(.10,.10,.18),blue,.01)
        for k in range(4):box((s*.88,-.37,.40+k*.48),(.34,.03,.16),gold,.03);box((s*.88,-.365,.62+k*.48),(.66,.02,.03),marb,0)
        for i in range(5):box((s*(1.55+i*.52),-.225,.75),(.26,.03,.18),gold,.03)
        for i in range(24):x=s*R.uniform(1.4,3.9);ell('gd',(x,.35+R.random()*.3,1.55+R.random()*.35),(.18,.15,.13),mat('hg',(.10,.19,.05),.8),None,2)
    t=box((0,0,.95),(1.1,.5,1.9),blue,.03);cut(t,arch((0,-.2,0),.72,1.3,1.2,blue));box((0,.12,.6),(.8,.05,1.3),dk,0);box((0,-.26,1.72),(1.0,.03,.12),gold,.01);cam=(0,2.15,9.1)
if w=='nineveh':
    gr=mat('gr',(.50,.44,.38),.95,(.36,.31,.27),.8,6);houses(34,[gr,stone],3.8,.9,3.3,1.25);box((0,3.0,1.6),(2.6,1.2,3.2),gr,.04);box((0,3.0,3.28),(2.75,1.3,.14),pale,.02)
    for i in range(9):box((-1.2+i*.3,2.4,3.45),(.16,.12,.22),gr,.01)
    wall(gr,1.95,gr,.22)
    for x in(-3.9,-2.4,2.4,3.9,-.95,.95):
        box((x,-.08,1.25),(.62,.6,2.5),gr,.03)
        for i in range(3):box((x-.22+i*.22,-.32,2.6),(.13,.10,.22),gr,.01)
    t=box((0,0,1.15),(1.3,.5,2.3),gr,.03);cut(t,arch((0,-.2,0),.8,1.5,1.2,gr));box((0,.12,.7),(.85,.05,1.5),dk,0)
    for s in(-1,1):
        x=s*.98;fuse([ell('b',(x,-.62,.62),(.24,.42,.24),pale),ell('c',(x,-.98,.72),(.21,.18,.28),pale),ell('h',(x,-1.08,1.18),(.14,.14,.18),pale)]+[path([(x+q,y,.5),(x+q,y,0)],[.075,.085],pale,10) for q in(-.11,.11) for y in(-1.0,-.4)],.022,pale,3);lathe((x,-1.07,1.30),[(0,.15),(.16,.16),(.20,.12)],pale,16);box((x,-1.20,1.0),(.16,.06,.26),pale,.03)
        for k in range(6):path([(x+s*.14,-.75,.78),(x+s*.20,-.45,1.05+k*.06),(x+s*.18,-.05,.90+k*.11)],[.03,.04,.008],pale,6)
    cam=(0,2.05,8.9)
if w=='rome':
    houses(20,[marb,stone],3.9,1.6,3.4,.8)
    for i in range(12):x=R.uniform(-3.8,3.8);y=R.uniform(1.3,3);h=.8+R.random()*.8;box((x,y,h/2),(.8,.7,h),marb,.02);V=[Vector((x+a*.46,y+b*.42,h)) for a in(-1,1) for b in(-1,1)]+[Vector((x-.46,y,h+.26)),Vector((x+.46,y,h+.26))];obj('rf',V,[(0,2,5,4),(1,4,5,3),(0,4,1),(2,3,5)],roof,False)
    for k in range(3):box((-1.9,.4,.07+k*.12),(2.9-k*.2,1.7-k*.2,.13),marb,.01)
    for i in range(6):pal(-3.05+i*.46,-.20,.42,1.35,.10)
    box((-1.9,.45,1.05),(2.2,.9,1.3),marb,.02);box((-1.9,.25,1.86),(2.75,1.35,.16),marb,.02);V=[Vector((-3.3,-.45,1.94)),Vector((-.5,-.45,1.94)),Vector((-1.9,-.45,2.45)),Vector((-3.3,1.0,1.94)),Vector((-.5,1.0,1.94)),Vector((-1.9,1.0,2.45))];obj('pd',V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],marb,False)
    for l in range(3):
        n=34
        for i in range(n):
            a=math.pi*(1.0+i/(n-1));x=1.95+1.45*math.cos(a);y=1.4+1.1*math.sin(a);z=l*.60;q=box((0,0,0),(.13,.13,.60),marb,.01);q.matrix_world=Matrix.Translation((x,y,z+.3))@Matrix.Rotation(a,4,'Z')
        V=[Vector((1.95+1.28*math.cos(a),1.4+.95*math.sin(a),zz)) for zz in(l*.6,l*.6+.6) for a in [math.pi*(1+i/40) for i in range(41)]];obj('in',V,[(i,i+1,i+42,i+41) for i in range(40)],dk if l<2 else stone,True);P=[Vector((1.95+1.50*math.cos(a),1.4+1.15*math.sin(a),l*.6+.6)) for a in [math.pi*(1+i/40) for i in range(41)]];V,F=tube(P,[.055]*41,8);obj('rg',V,F,marb)
    lathe((.2,3.4,1.5),[(0,.75),(.5,.75),(.55,.70),(.85,.55),(1.1,.28),(1.18,.02)],marb,36)
    for i in range(7):t=arch((-.35+i*0,0,0),.1,.1,.1,marb) if False else None
    cam=(0,1.6,8.8)
if w=='jerusalem':
    houses(40,[pale,stone,mat('j1',(.80,.68,.50),.95,(.66,.55,.39),.5,6)],3.8,.9,2.9,1.0);box((.9,3.9,1.25),(4.6,2.0,2.5),stone,.05);box((.9,3.9,2.55),(4.7,2.1,.12),pale,.02);box((1.0,4.1,3.45),(1.9,1.2,1.8),marb,.03);box((1.0,4.1,4.40),(2.0,1.3,.14),gold,.02)
    for i in range(9):box((.1+i*.225,3.5,4.54),(.12,.08,.16),gold,.01)
    for x in(.25,.65,1.35,1.75):pal(x,3.38,2.6,1.7,.10,marb)
    box((1.0,3.47,3.25),(.42,.05,1.2),gold,.01)
    for i in range(8):pal(-1.2+i*.28,2.95,2.6,.55,.05,marb)
    box((-.22,2.95,3.18),(2.2,.2,.08),marb,.01);wall(stone,1.35,stone)
    for i in range(150):
        x=R.uniform(-4,4);z_=R.uniform(.08,1.25)
        if abs(x)>.95:box((x,-.222-i*.0004,z_),(R.uniform(.16,.34),.03,.11),R.choice((stone,pale)),.02)
    for x,h in((-.85,2.1),(.85,2.1),(-3.9,2.3),(3.9,1.9)):
        box((x,-.05,h/2),(.6,.6,h),stone,.03)
        for i in range(4):box((x-.22+i*.147,-.33,h+.09),(.09,.08,.18),stone,.01)
    t=box((0,0,.95),(1.1,.5,1.9),stone,.03);cut(t,arch((0,-.2,0),.74,1.3,1.2,stone));box((0,.12,.62),(.8,.05,1.35),wd,0)
    for x in(-2.9,-2.5,3.0):V,F=tube([Vector((x,-.45,0)),Vector((x,-.45,.5)),Vector((x,-.45,1.1)),Vector((x,-.45,1.7))],[.06,.19,.15,.01],14);obj('cy',V,F,mat('cy',(.05,.10,.035),.9,(.09,.16,.05),1,9))
    cam=(0,2.35,9.4)
if w=='ruins':
    bu=mat('bu',(.20,.16,.13),.95,(.09,.07,.06),.8,6);ms=[stone,bu,mat('r1',(.42,.34,.26),.95,(.22,.17,.13),.8,7)]
    for i in range(30):x=R.uniform(-3.7,3.7);y=R.uniform(.7,3.0);h=R.uniform(.4,1.7);q=R.uniform(.5,.95);o=box((x,y,h/2),(q,q*.9,h),R.choice(ms),.03);c=box((x+R.uniform(-.3,.3),y-.1,h+.05),(q*.8,q*1.6,h*.7),ms[1],0);P_=Vector((x,y-.1,h+.05));c.data.transform(Matrix.Translation(P_)@Matrix.Rotation(R.uniform(.4,.9)*R.choice((-1,1)),4,'Y')@Matrix.Translation(-P_));bpy.context.view_layer.update();cut(o,c)
    for s in(-1,1):
        for i in range(12):
            h=max(.12,1.3-abs(math.sin(i*1.9+s))*1.0);box((s*(.9+i*.27),0,h/2),(.28,.40,h),R.choice((ms[0],ms[2])),.03)
    for x,h in((-.85,1.8),(.85,1.1)):box((x,-.05,h/2),(.6,.6,h),ms[2],.05)
    for i in range(120):x=R.uniform(-4,4);q=R.uniform(.08,.26);P_=Vector((x,R.uniform(-.9,.2),q*.3));p=box(P_,(q*1.4,q,q*.8),R.choice(ms),.03);p.data.transform(Matrix.Translation(P_)@Matrix.Rotation(R.random()*3,4,Vector((R.random(),R.random(),R.random()+.1)))@Matrix.Translation(-P_))
    for x in(-2.3,-1.7,1.9):
        path([(x,-.3,0),(x+.2,-.3,.7),(x+.9,-.3,1.3)],[.05,.05,.04],bu)
    cam=(0,1.5,8.8)
camera(*cam);render(w+'.png',int(sys.argv[2]) if len(sys.argv)>2 else 32)
