import sys;sys.path.insert(0,'.');from hum import *
which=sys.argv[1];random.seed(4);s=reset();s.render.threads_mode='FIXED';s.render.threads=2
o,r=human(MALE);o.data.materials.append(mat('skin',(.30,.155,.085),.55,sss=.1))
brown=((.30,.165,.085),(.17,.085,.045));wl=mat('wool',brown[0],.95,brown[1],.5,45);cream=mat('cream',(.74,.62,.44),.95,(.56,.45,.30),.4,60);red=mat('red',(.33,.05,.03),.9);lea=mat('lea',(.10,.045,.022),.7);wood=mat('wood',(.22,.115,.05),.8,(.11,.05,.02),.4,30);dark=mat('hair',(.022,.012,.007),.7)
X=[];yaw=160
def down(s,y,x):rot(r,'upperarm01.'+s,'Y',y if s=='L' else -y);rot(r,'upperarm01.'+s,'X',x)
def stride():
    rot(r,'upperleg01.L','X',16);rot(r,'lowerleg01.L','X',12);rot(r,'upperleg01.R','X',-15)
if which=='shep':
    down('R',30,-34);rot(r,'lowerarm01.R','X',-48);grip(r,'R',1);down('L',37,8);rot(r,'lowerarm01.L','X',-14);stride();yaw=158
elif which=='carry':
    for q in 'LR':down(q,28,-18);rot(r,'lowerarm01.'+q,'X',-118);rot(r,'lowerarm01.'+q,'Z',-16 if q=='L' else 16)
    stride();yaw=168
elif which=='eli':
    down('R',28,-30);rot(r,'lowerarm01.R','X',-52);grip(r,'R',1);down('L',40,-6);rot(r,'lowerarm01.L','X',-60);rot(r,'lowerarm01.L','Z',-40);yaw=152
elif which=='man':
    for q,k in(('L',-62),('R',-46)):rot(r,'upperarm01.'+q,'Y',k if q=='L' else -k);rot(r,'lowerarm01.'+q,'Y',(-22 if q=='L' else 30))
    rot(r,'upperleg01.L','X',-34);rot(r,'lowerleg01.L','X',58);rot(r,'upperleg01.R','X',10);rot(r,'lowerleg01.R','X',34);rot(r,'head','X',16);yaw=200;s.gravity=(0,0,-1.6)
elif which=='crew':
    down('R',38,-14);rot(r,'lowerarm01.R','X',-50);down('L',38,-10);rot(r,'lowerarm01.L','X',-40);yaw=0
bpy.context.view_layer.update();apply(o);collide(o)
under=mat('under',(.52,.41,.27),.95,(.38,.29,.18),.4,50)
rm={'shep':wl,'carry':wl,'eli':under,'man':mat('lin',(.72,.63,.48),.95,(.58,.49,.35),.4,50),'crew':under}[which]
g,bz=robe(o,r,rm,length={'man':.42,'eli':.10}.get(which,.20),flare=.26 if which=='man' else .12,sleeve={'man':.85}.get(which,.82),frames=30 if which=='man' else 45,wind=(260,(math.radians(-90),0,math.radians(75))) if which=='eli' else None)
b=beltring(g,bz,lea,ctr=bone(r,'spine05'));collide(g,.008);X=[o,g,b]
if which in('shep','carry','crew'):
    sc,top=scarf(o,r,cream,*((.80,.80) if which=='carry' else (.86,.92)));bd=band(sc,top,.085,red);X+=[sc,bd]
if which=='eli':
    man=mat('mantle',(.17,.115,.07),.95,(.10,.065,.038),.6,40);sc,top=scarf(o,r,man,1.40,2.02,.57,70,.021,bend=.5,crown=.07);X+=[sc]
if which=='man':X+=[hair(o,r,dark)]
if which in('shep','eli'):
    h=bone(r,'finger3-1.R',.4);
    if which=='shep':X+=[crook(h+Vector((.012,-.02,0)),wood)]
    else:V,F=tube([Vector((h.x+.012,h.y-.02,1.62*i/14))+Vector((.012*math.sin(i*1.3),.01*math.cos(i*2.1),0)) for i in range(15)],[.017]*15,12);X+=[obj('staff',V,F,wood)]
if which=='carry':
    fl=mat('fleece',(.95,.90,.80),1,(.80,.72,.58),.5,40);dk=mat('face',(.075,.05,.04),.8);n=bone(r,'neck01');z=n.z+.02;y=n.y+.075
    C=[((x,y-.16*(abs(x)/.3)**2,z-.10*(abs(x)/.3)**2),(.13,.095,.10)) for x in(-.27,-.14,0,.14,.27)];X+=[wool(C,fl,600,(.022,.04),.010)]
    e=Vector((-.40,y-.20,z-.04));R=Matrix.Rotation(math.radians(160),4,'Z')@Matrix.Rotation(math.radians(12),4,'Y');X+=[fuse([ell('h',e,(.10,.056,.064),dk,R),ell('m',e+Vector((-.075,.0,-.015)),(.05,.04,.042),dk,R)],.008,dk),ell('ear',e+Vector((.05,.06,.045)),(.028,.055,.014),dk),ell('ear2',e+Vector((.05,-.05,.045)),(.028,.055,.014),dk)]
    for q in(-1,1):
        w=bone(r,'wrist.'+('L' if q>0 else 'R'),.5)
        for k in(0,.05):V,F=tube([Vector((q*(.25+k),y-.12,z-.10)),Vector((q*(.24+k),y-.25,z-.13)),Vector((w.x+q*k*.3,w.y-.01,w.z+.03)),Vector((w.x+q*k*.3,w.y-.01,w.z-.10))],[.034,.024,.020,.026],12);X+=[obj('leg',V,F,dk)]
for q in [k for k in X if k.name.startswith('wool')]:fuzz(q,fl,7000,.014)
for q in(g,)+((sc,) if which!='man' else ()):finish(q,1,.006)
turn(X,yaw)
if which=='crew':bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b3d/crew.blend')
camera(0,{'man':1.05}.get(which,.94),{'man':2.35}.get(which,2.0));light();render(which+'.png',48)
