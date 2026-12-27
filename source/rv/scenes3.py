"""scenes3.py: the acted scenes. name -> (frames, way, speed, close?, (centre x, centre z, width, height), builder)
way: L loops, P plays forward and back, O plays once and rests. builder() sets the stage and returns pose(t 0..1, frame)."""
from act3 import *
def C(n):a=SPEC[n]();a.nm=n;return a
def hang(a,t=0,k=1):
    for q in 'LR':arm(a,q,4+2*k*t,2,12)
def gest(a,u,q='R',lo=22,hi=48,e=62,o=8,tw=0):arm(a,q,lo+(hi-lo)*u,o,e-14*u,tw)
def both_out(a,f=30,o=28,e=40,u=0):
    for q in 'LR':arm(a,q,f+6*u,o+6*u,e)
def fold(a,f=10,e=78,tw=54):
    for q in 'LR':arm(a,q,f,-4,e,tw)
def pray(a,f=20,e=88):
    for q in 'LR':arm(a,q,f,-6,e,30)
def face_hands(a,f=50,e=112):
    for q in 'LR':arm(a,q,f,-4,e,22)
def basket(x,y,z,s=1.):
    m=M('wick',(.42,.27,.12));L=[lathe((x,y,z),[(.001,0),(.13*s,0),(.17*s,.06*s),(.19*s,.13*s),(.20*s,.15*s),(.18*s,.15*s),(.16*s,.10*s),(.001,.08*s)],m)];rg=random.Random(4)
    for k in range(16):a=rg.uniform(0,6.28);r=.12*s*math.sqrt(rg.random());L.append(ell('frt',(x+r*math.cos(a),y+r*math.sin(a),z+.14*s+rg.uniform(0,.05)*s),(.042*s,)*3,M(('figs',(.16,.05,.12)) if 0 else 'fr%d'%(k%3),((.34,.05,.03),(.42,.30,.06),(.15,.22,.05))[k%3],.5),None,2))
    return L
def sheafo(n=60,L=.62):
    rg=random.Random(7);m=M('straw',(.62,.44,.17));o=[]
    for k in range(n):
        a=rg.uniform(0,6.28);r=.045*math.sqrt(rg.random());s=1.9;p=Vector((r*math.cos(a),r*math.sin(a),0));u=Vector((r*s*math.cos(a)+rg.uniform(-.03,.03),r*s*math.sin(a)+rg.uniform(-.03,.03),L*.55*rg.uniform(.9,1.1)));d=Vector((r*1.5*math.cos(a),r*1.5*math.sin(a),-L*.42*rg.uniform(.9,1.1)));o.append(rod(d,p,.0030,m,None,5));o.append(rod(p,u,.0030,m,None,5));o.append(ell('ear',u,(.008,.008,.028),m,None,2))
    o.append(rod((0,0,-.02),(0,0,.02),.052,M('cord',(.30,.19,.08))));return group(o)
def group(o):
    e=bpy.data.objects.new('grp',None);bpy.context.scene.collection.objects.link(e)
    for x in o:x.parent=e
    return e
def staff(L=1.75,crook=False):
    o=[rod((0,0,-L*.62),(0,0,L*.38),.015,WOOD(),.013)]
    if crook:V,F=tube([Vector((.07*math.sin(a)+.0,0,L*.38+.07-.07*math.cos(a) if 0 else L*.38+.07*(1-math.cos(a)))) for a in [k/14*4.2 for k in range(15)]],[.013]*15,10);o.append(obj('crk',V,F,WOOD()))
    return group(o)
def bundle(n=6,L=.62):
    rg=random.Random(3);return group([rod((-L/2,rg.uniform(-.06,.06),rg.uniform(-.05,.05)),(L/2,rg.uniform(-.06,.06),rg.uniform(-.05,.05)),.022,WOOD()) for _ in range(n)]+[rod((-.12,0,-.075),(-.12,0,.075),.012,M('cord',(.30,.19,.08))),rod((.12,0,-.075),(.12,0,.075),.012,M('cord',(.30,.19,.08)))])
def knife():
    b=M('blade',(.55,.55,.56),.25);_pr2(b).inputs['Metallic'].default_value=.9;return group([boxm((0,0,.13),(.032,.006,.20),b,.003),rod((0,0,-.06),(0,0,.04),.014,WOOD())])
from actor import _pr2
MADE_=[]
def lying(a,x,y,z,yaw,roll=0):a.root.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Rotation(math.radians(roll),4,'Z')@Matrix.Diagonal((a.sc*actor.NW[0],a.sc*actor.NW[1],a.sc,1))
R3=lambda ax,d:Matrix.Rotation(math.radians(d),4,ax)
Z={}
def scene(n,way,fps,close,box):
    def w(f):Z[f.__name__]=(n,way,fps,close,box,f);return f
    return w
E1=lambda u:sm(u)
# ================= Genesis 1-4
@scene(10,'O',4,0,(.05,.92,1.7,2.0))
def adam():
    a=Actor('lad',{'head/head-oval':.6,'E:scale-incr':.25},(.10,9500,.7,BRN),(.010,.7,BRN),cols={'robe':'linen'},sc=1.02,seed=50)
    def f(t,i):
        st(a,.05,0,18);k=1-sm(t*1.25);kneel(a,k);lean(a,34*k+2);look(a,20*k-14*sm(t*1.4-.4))
        for q in 'LR':arm(a,q,46*k+18*(1-k)*sm(t*2-1),4+16*(1-k),24+18*(1-k))
        a.face({'pray':k,'awe':(1-k)*.8},0)
    return f
@scene(6,'P',4,1,(0,1.36,.98,1.10))
def adameve():
    a=Actor('lad',{'head/head-oval':.6,'E:scale-incr':.25},(.10,9500,.7,BRN),(.010,.7,BRN),cols={'robe':'linen'},sc=1.02,seed=50);b=Actor('lady',{'C:bones-incr':.4,'E:scale-incr':.5,'head/head-oval':.6,'mouth/mouth-lowerlip-volume-incr':.4},(.34,13000,.5,DBR),None,cols={'robe':'cream'},hide=('sheet',),seed=51)
    def f(t,i):
        st(a,-.23,.03,42);st(b,.23,-.02,-42);rest(a,t*.5);rest(b,t*.5,.3);look(a,8,6);look(b,-6,-6,3*t);arm(a,'L',34,0,62,18);arm(b,'R',34,0,60,18);arm(a,'R',6,2,16);arm(b,'L',8,2,20);say(a,i,'smile',.4) if i%8<4 else quiet(a,i,'smile');quiet(b,i,'joy',3)
    return f
@scene(6,'P',4,0,(0,.92,1.75,1.95))
def abelgift():
    import sheep as Q;sheep=Q.sheep;Q.WL=mat('wool',(.95,.90,.80),1,(.80,.72,.58),.5,30);Q.SK=mat('skin',(.085,.058,.046),.8,(.05,.034,.027),.4,20);Q.eye=mat('eye',(.01,.007,.005),.15)
    a=C('abel');altar(.42,.05,.60,.60);k0=set(bpy.data.objects);sheep(None,0,.36,.42,.02,24,2500);[setattr(o,'location',o.location+Vector((0,0,.62))) for o in set(bpy.data.objects)-k0]
    def f(t,i):
        st(a,-.34,-.06,52);kneel(a,1);lean(a,4-6*t);look(a,-16-10*t)
        for q in 'LR':arm(a,q,64+16*t,16,34)
        quiet(a,i,{'awe':.35,'smile':.5})
    return f
@scene(6,'P',4,0,(0,.98,1.75,2.05))
def caingift():
    a=C('cain');altar(.42,.05,.60,.60);basket(.42,.02,.66,1.05);s=sheafo()
    def f(t,i):
        st(a,-.32,-.05,58);lean(a,7);look(a,12-6*t,-14*t);arm(a,'L',38,4,50,16);arm(a,'R',40,2,54,22);quiet(a,i,{'cold':.8,'stern':.6});hold(s,a,'R',(.02,-.03,.02),R3('Y',62))
    return f
@scene(10,'O',3.2,1,(0,1.42,.86,.98))
def cainface():
    a=C('cain')
    def f(t,i):
        st(a,0,0,16-10*t);hang(a);lean(a,2+7*t);look(a,-8+24*t,10*t);a.face({'calm':1-t,'angry':sm(t*1.3),'sad':.25*(1-abs(2*t-1))},.0,1. if i==3 else 0)
    return f
@scene(6,'P',4.5,1,(0,1.36,1.25,1.10))
def cainabel():
    a=C('cain');b=C('abel')
    def f(t,i):
        st(a,-.27,.02,50);st(b,.27,0,-46);rest(a,t*.5);rest(b,t*.5,.4);look(a,4,8);look(b,-2,-8);gest(a,t,'R',26,42,66,4,10);arm(a,'L',6,2,14);hang(b,t);say(a,i,{'cold':.7});quiet(b,i,'smile',2)
    return f
@scene(8,'O',5,0,(0,.99,1.7,2.10))
def cainstrike():
    a=C('cain');b=C('abel');s=ell('stn',(0,0,0),(.085,.07,.06),STONE(),None,3)
    def f(t,i):
        st(a,-.36,.10,72);st(b,.34,0,58);u=sm(t);lean(a,6-10*u,-14*u);arm(a,'R',30+128*u,10,40+28*u);arm(a,'L',34*u,8,40);look(a,4,0);hang(b);look(b,8,14);a.face({'angry':1-u,'rage':u},0);quiet(b,i,'calm');hold(s,a,'R',(.02,-.02,.05))
        for q,z in(('L',1),('R',-1)):a.R('upperleg01.'+q,'X',-14*z*u);a.R('lowerleg01.'+q,'X',10*u)
    return f
@scene(6,'P',3.5,0,(0,.90,2.05,1.95))
def abeldown():
    a=C('cain');b=C('abel')
    def f(t,i):
        st(a,-.12,.34,14);lean(a,12+5*t);look(a,24);both_out(a,34,10,52,t)
        for q in 'LR':a.R('wrist.'+q,'Z',(20 if q=='L' else -20))
        a.face({'fear':.75,'sad':.6},0);b.zero();lying(b,-.80,-.20,.13,-90,14);b.R('head','Z',24);arm(b,'L',8,30,16);arm(b,'R',20,40,30);b.face('pray')
    return f
@scene(6,'P',4.5,1,(0,1.38,1.02,1.10))
def caincry():
    a=C('cain')
    def f(t,i):
        st(a,0,0,-14);lean(a,-3-3*t);look(a,-20-6*t,-6);both_out(a,48,10,78,t);say(a,i,{'grief':.55,'fear':.6},.7)
    return f
# ================= Genesis 22
@scene(8,'L',7,0,(0,.98,1.75,2.08))
def abisaac():
    a=C('abraham');b=C('isaac');w=bundle();s=staff(1.7)
    def f(t,i):
        st(a,-.36,.12,64);st(b,.40,-.06,60);walkp(a,PI2*t,15,30,3,10,('R',));walkp(b,PI2*t+1.2,18,34,10,6,('L','R'));arm(a,'R',36,4,34);arm(b,'L',84,34,128,0);arm(b,'R',84,34,128,0);look(a,6);look(b,-6);hold(s,a,'R',(.0,-.01,.0));h=(b.hand('L')+b.hand('R'))/2;w.matrix_world=Matrix.Translation(h+Vector((-.03,.04,.02)))@R3('Z',-26)
        quiet(a,i,{'sad':.6});quiet(b,i,'calm',2)
    return f
@scene(6,'P',4.5,1,(0,1.30,1.30,1.14))
def isaacask():
    a=C('abraham');b=C('isaac')
    def f(t,i):
        st(a,-.27,.06,42);st(b,.33,-.04,-50);rest(a,t*.5);look(a,22,14);look(b,-22-4*t,-10);arm(a,'L',22+3*t,2,22,6);arm(a,'R',6,2,16);gest(b,t,'R',22,40,64,2,10);arm(b,'L',4,2,14);say(b,i,{'plead':.6},.55);quiet(a,i,{'sad':.9,'smile':.15},1)
    return f
@scene(12,'O',4,0,(.04,1.02,2.0,2.12))
def abraise():
    a=C('abraham');b=C('isaac');altar(.42,.12,.60,.98,5);k=knife()
    def f(t,i):
        st(a,-.50,.20,50);u=sm(t*2.2);v=sm(t*2.4-1.35);lean(a,8-10*v);look(a,16-40*v,12-22*v);arm(a,'R',52+96*u-26*v,14,34+22*u);arm(a,'L',58,2,30,6);b.zero();lying(b,-.42,.06,.755,-90,8);b.R('head','X',-6);arm(b,'L',26,-4,74,30);arm(b,'R',26,-4,74,30);b.face('pray');a.face({'grief':1-v,'awe':v},.25*v);hold(k,a,'R',(0,-.01,.01),R3('Y',160))
        for q in 'LR':b.R('upperleg01.'+q,'X',-62);b.R('lowerleg01.'+q,'X',104)
    return f
@scene(6,'P',3.2,1,(0,1.26,1.0,1.14))
def abembrace():
    a=C('abraham');b=C('isaac')
    def f(t,i):
        st(a,-.17,.05,62);st(b,.15,.02,-64);lean(a,10+2*t);look(a,18,10,6);look(b,-4,12,-10);arm(a,'L',30,4,56,44);arm(a,'R',34,0,62,32);arm(b,'R',52,6,60,40);arm(b,'L',50,4,60,30);a.face({'joy':.5,'grief':.45},.0);b.face({'pray':.7,'smile':.6})
    return f
# ================= Genesis 37, 45
@scene(6,'P',4,0,(0,.99,1.75,2.08))
def coatgift():
    a=C('jacob');b=C('joseph')
    def f(t,i):
        st(a,-.40,.04,54);st(b,.36,-.04,-16-14*t);look(a,2,6);both_out(a,40,6,48,t);lean(a,4);both_out(b,16,40+16*t,16,t);look(b,6-10*t,-12*t);quiet(a,i,'joy');quiet(b,i,'joy',3)
    return f
@scene(6,'P',4.5,1,(0,1.40,1.02,1.08))
def josdream():
    b=C('joseph')
    def f(t,i):
        st(b,0,0,12);rest(b,t*.5);look(b,-4,6*t);gest(b,t,'R',34,62,64,14);arm(b,'L',26,8,70,8);say(b,i,'joy',.45)
    return f
@scene(6,'P',3.6,1,(.03,1.40,2.0,1.06))
def brothers():
    A=[(C('reuben'),-.56,.16,34),(C('simeon'),-.16,-.02,18),(C('levi'),.24,.10,-8),(C('judah'),.62,.02,-26)]
    def f(t,i):
        for k,(a,x,y,w) in enumerate(A):
            st(a,x,y,w);rest(a,t*.5,k*.3);look(a,6,(-1)**k*(8+7*t),(-1)**k*3);fold(a) if k in(1,3) else hang(a);fs=({'angry':.8},{'angry':1.},{'cold':1.},{'angry':.7,'cold':.3})[k];say(a,i+k*3,fs,.4) if k==1 else quiet(a,i,fs,k*3)
    return f
@scene(6,'P',5.5,0,(0,.98,1.95,2.06))
def stript():
    b=C('joseph');A=C('simeon');B_=C('judah')
    def f(t,i):
        st(b,0,-.02,4);lean(b,-4,8*(t-.5));look(b,-6,20*(t-.5),6);both_out(b,20,52,30,t);say(b,i,{'fear':1.},.6);st(A,-.56,.03,68);st(B_,.56,.05,-68);lean(A,12+4*t);lean(B_,12+4*(1-t))
        for a in(A,B_):arm(a,'L',62,2,30,8);arm(a,'R',64,2,28,8);look(a,2);a.face('rage',.2)
    return f
@scene(6,'P',4.5,1,(0,1.52,.96,1.26))
def joscry():
    b=C('joseph')
    def f(t,i):
        st(b,0,0,-8);lean(b,-4);look(b,-26-4*t,-4);both_out(b,122,8,34,t);say(b,i,{'fear':.6,'plead':.8},.8)
    return f
@scene(6,'P',3,1,(0,1.26,1.0,1.10))
def jacobmourn():
    a=C('jacob');m=coat();n=26;V=[Vector(((j/(n-1)-.5)*(.17+.27*(k/(n-1))**.7)+.02*math.sin(k*.4),-.05*(.5+k/n)*math.sin(j*.95+.12*k)-.10*math.sin(k/(n-1)*2.6),.07-.50*k/(n-1)-.035*math.cos(j*.7))) for k in range(n) for j in range(n)];o=obj('robe',V,[(k*n+j,k*n+j+1,(k+1)*n+j+1,(k+1)*n+j) for k in range(n-1) for j in range(n-1)],m)
    def f(t,i):
        st(a,0,0,14);lean(a,16+5*t);look(a,22+4*t,0,6);arm(a,'L',26,0,84,32);arm(a,'R',26,0,84,32);a.face('grief',.2*MO[i%12]);h=(a.hand('L')+a.hand('R'))/2;o.matrix_world=Matrix.Translation(h+Vector((0,-.06,.0)))@R3('Z',14)
    return f
@scene(6,'P',4.2,1,(0,1.40,.94,1.06))
def josegypt():
    b=C('josegypt')
    def f(t,i):
        st(b,0,0,-10);lean(b,4+3*t);look(b,2,0,4*t);chest(b,'R',t);arm(b,'L',30+10*t,18,44);say(b,i,{'smile':.30,'sad':.15},.7)
    return f
@scene(6,'P',3.2,0,(0,.99,1.9,2.06))
def joembrace():
    a=C('josegypt');b=C('benjamin');c=C('reuben');d=C('judah')
    def f(t,i):
        st(a,-.18,-.04,64);st(b,.14,-.05,-66);lean(a,8+2*t);look(a,16,8,6);look(b,-2,10,-8);arm(a,'L',34,6,58,46);arm(a,'R',38,-2,64,34);arm(b,'R',52,6,60,40);arm(b,'L',50,4,60,30);a.face({'joy':.5,'grief':.5});b.face({'pray':.6,'smile':.7});st(c,-.68,.30,40);st(d,.64,.28,-34);rest(c,t*.5);rest(d,t*.5,.4);pray(c);hang(d);quiet(c,i,{'grief':.5,'awe':.4});quiet(d,i,'awe',2)
    return f
# ================= Exodus 5, 7
@scene(6,'P',4.5,1,(0,1.40,1.42,1.14))
def letgo():
    a=C('moses');b=C('pharaoh')
    def f(t,i):
        st(a,-.32,0,54);st(b,.34,.02,-44);rest(a,t*.5);look(a,-2,8);look(b,-8,-4);gest(a,t,'R',30,48,62,12);arm(a,'L',8,2,18);arm(b,'L',30+6*t,14,84,10);arm(b,'R',8,0,62,34);say(a,i,{'stern':.9});quiet(b,i,'cold',3)
    return f
@scene(6,'P',4.2,0,(0,1.06,1.55,2.12))
def pharno():
    b=C('pharaoh');throne(0,.30)
    def f(t,i):
        st(b,0,.14,-14);sit(b,1,.52);look(b,-4,-10);gest(b,t,'R',46,78,30,12);arm(b,'L',30,10,52);say(b,i,{'cold':.6,'angry':.5},.6)
    return f
@scene(10,'O',5,0,(0,1.02,2.0,2.10))
def rodcast():
    a=C('abraham' if 0 else 'd1');m=C('moses');s=staff(1.2)
    def f(t,i):
        st(m,-.52,.16,40);st(a,-.06,0,60);look(m,2,10);gest(m,.8,'R',48,70,44,8);arm(m,'L',6,2,16);u=sm(t*1.6);v=max(0,min(1,(t-.42)/.5));lean(a,4+16*u);arm(a,'R',96-46*u,8,20);arm(a,'L',14+12*u,10,24);look(a,2+22*u);a.face('stern');m.face('stern',.3*MO[i])
        if v<=0:hold(s,a,'R',(0,-.01,0),R3('Y',70*u))
        else:p=a.hand('R');s.matrix_world=Matrix.Translation(p.lerp(Vector((.46,-.18,.03)),v)+Vector((0,0,.18*math.sin(v*math.pi)*(v<1))))@R3('Y',70+20*v)@R3('Z',30*v)
    return f
# ================= Ruth
@scene(6,'P',3.4,0,(.20,.96,2.1,2.02))
def cling():
    a=C('naomi');b=C('ruth');c=C('orpah')
    def f(t,i):
        st(a,-.14,.0,50);st(b,.14,-.03,-62);lean(b,10);look(b,14,16,-10);arm(b,'R',56,4,66,42);arm(b,'L',52,2,66,34);look(a,14,6,4);arm(a,'L',48,2,72,34);arm(a,'R',20,4,40);b.face({'grief':.8,'pray':.5});a.face({'sad':1.});st(c,.72,.24,118);lean(c,8);look(c,16+4*t);face_hands(c,54,112);c.face('grief')
    return f
@scene(6,'P',4.2,1,(0,1.32,1.30,1.10))
def ruthvow():
    a=C('naomi');b=C('ruth')
    def f(t,i):
        st(b,-.25,0,46);st(a,.25,.02,-46);rest(b,t*.5);look(b,-2,8,4*t);look(a,6,-6,-3);arm(b,'L',40+6*t,2,66,24);arm(b,'R',40,2,66,16);arm(a,'R',40,2,62,24);arm(a,'L',8,2,20);say(b,i,{'plead':.7,'smile':.3},.6);quiet(a,i,{'sad':.6,'awe':.25},2)
    return f
@scene(6,'P',4,0,(0,.82,1.7,1.75))
def glean():
    b=C('ruth');s=sheafo(50,.55);S_=[]
    rg=random.Random(2)
    for k in range(46):x=rg.uniform(-.8,.8);y=rg.uniform(-.2,.5);S_.append(rod((x,y,0),(x+rg.uniform(-.04,.04),y,rg.uniform(.06,.16)),.004,M('straw',(.62,.44,.17)),None,5))
    def f(t,i):
        st(b,-.1,.05,40);u=sm(t);lean(b,52-12*u);look(b,6+6*u)
        for q in 'LR':b.R('upperleg01.'+q,'X',-20);b.R('lowerleg01.'+q,'X',34)
        b.at(*b.P,b.F0-b.feet());arm(b,'R',34+6*u,2,18+44*u);arm(b,'L',36,-2,96,34);b.face('calm',0,1. if i==5 else 0);hold(s,b,'L',(.02,-.02,.03),R3('Y',66))
    return f
@scene(6,'P',4.2,0,(0,.98,1.75,2.05))
def boazruth():
    a=C('boaz');b=C('ruth')
    def f(t,i):
        st(a,-.36,.05,50);st(b,.38,-.05,-54);kneel(b,1);lean(b,14-6*t);look(b,-16-6*t,-4);pray(b,22,84);rest(a,t*.5);look(a,16,4);gest(a,t,'L',34,56,40,8);arm(a,'R',8,2,18);say(a,i,'smile',.5);quiet(b,i,{'awe':.5,'smile':.4},2)
    return f
# ================= 1 Kings 18
@scene(6,'P',4.6,1,(0,1.42,1.10,1.14))
def elijahcall():
    a=C('elijah')
    def f(t,i):
        st(a,0,0,14);rest(a,t*.5);look(a,-4,10*t-4);gest(a,t,'R',60,96,40,18);arm(a,'L',30+8*t,22,40);say(a,i,{'stern':1.},.8)
    return f
@scene(8,'L',6.5,0,(0,1.06,2.2,2.24))
def baaldance():
    A=[(C('baal1'),-.74,-.05,30,0),(C('baal2'),0,-.34,0,.33),(C('baal3'),.74,-.02,-30,.66)];altar(0,.35,.70,.80,9)
    def f(t,i):
        for a,x,y,w,p in A:
            st(a,x,y,w+26*sn(t+p));lean(a,-6+10*sn(t+p+.2),12*sn(t+p));look(a,-20+8*sn(t+p),0,14*sn(t+p));arm(a,'L',120+24*sn(t+p),18,34+20*sn(t+p));arm(a,'R',120-24*sn(t+p),18,34-20*sn(t+p));k=max(0,sn(t+p));l=max(0,-sn(t+p));a.R('upperleg01.L','X',-34*k);a.R('lowerleg01.L','X',50*k);a.R('upperleg01.R','X',-34*l);a.R('lowerleg01.R','X',50*l);a.at(x,y,w+26*sn(t+p),a.F0-a.feet()+.06*abs(sn(t+p)));a.face({'grief':.5,'rage':.6},.4*MO[(i*2+int(p*9))%12])
    return f
@scene(6,'P',4.4,0,(0,1.02,2.0,2.12))
def pourwater():
    a=C('d2');b=C('elijah');altar(.10,.12,.64,.80,11);j=jar((0,0,0),.72);w=M('water',(.45,.58,.62),.08);W_=[]
    def f(t,i):
        for o in W_:bpy.data.objects.remove(o)
        W_.clear();st(a,-.52,.04,66);lean(a,4);look(a,8);arm(a,'L',86,2,26,14);arm(a,'R',84,2,34,14);a.face('calm');h=(a.hand('L')+a.hand('R'))/2;j.matrix_world=Matrix.Translation(h+Vector((-.02,-.02,-.10)))@R3('Y',104+6*t);p=h+Vector((.30,-.02,-.14))
        rg=random.Random(i)
        for k in range(5):
            q=[p+Vector((.02+.05*u+rg.uniform(-.004,.004)+k*.008-.016,rg.uniform(-.02,.02)*u*1.5+k*.006-.012,-.58*u*u-.06*u)) for u in [z/9 for z in range(10)]];V,F=tube(q,[.013*(1-.4*z/9)*rg.uniform(.7,1.2) for z in range(10)],8);W_.append(obj('water',V,F,w))
        for k in range(16):W_.append(ell('drp',(p.x+rg.gauss(.09,.10),p.y+rg.gauss(-.05,.08),.72+abs(rg.gauss(0,.07))),(.008,)*3,w,None,2))
        st(b,.70,.10,-58);look(b,4);gest(b,t,'R',62,72,26,6);arm(b,'L',8,2,18);say(b,i,{'stern':.7},.5)
    return f
@scene(6,'P',3.6,0,(0,1.10,1.75,2.30))
def elijahpray():
    b=C('elijah');altar(.40,.16,.66,.76,11)
    def f(t,i):
        st(b,-.36,-.02,40);lean(b,-6-3*t);look(b,-22-5*t);both_out(b,116+12*t,20,26,t);say(b,i,{'plead':.7,'awe':.4},.5)
    return f
@scene(10,'O',5,0,(0,.92,2.1,1.95))
def falldown():
    A=[(C('d1'),-.62,.12,46,0),(C('peter'),.02,-.05,16,.10),(C('d4'),.64,.10,-32,.05)]
    def f(t,i):
        for a,x,y,w,p in A:
            u=sm((t-p)*1.5);st(a,x,y,w);kneel(a,u,.95*u);lean(a,4+96*u);look(a,-14*(1-u)+4*u);both_out(a,40+92*u,8,40-14*u);a.face({'awe':1-u,'pray':u},.3*(1-u))
    return f
# ================= Esther 5, 7
@scene(10,'O',4,0,(.02,1.06,2.0,2.14))
def estherking():
    k=C('xerxes');e=C('esther');throne(.46,.30);s=group([rod((0,0,-.30),(0,0,.36),.012,M('gold')),ell('kn',(0,0,.38),(.032,)*3,M('gold')),ell('kn',(0,0,-.30),(.022,)*3,M('gold'))])
    def f(t,i):
        u=sm(t*1.6);v=sm(t*2-.9);st(k,.46,.14,-40);sit(k,1,.52);look(k,2,-8);arm(k,'R',30+44*u,8,46-28*u);arm(k,'L',30,10,52);k.face({'smile':u,'cold':.4*(1-u)});hold(s,k,'R',(0,0,0),R3('Z',-30)@R3('X',30+48*u) if 0 else R3('Y',-30-46*u));st(e,-.62+.08*v,-.05,56);look(e,8-14*v);arm(e,'R',12+58*v,2,16+4*v);arm(e,'L',26,-2,86,36);e.face({'plead':1-.6*v,'smile':v})
    return f
@scene(6,'P',4.2,1,(0,1.36,.92,1.02))
def estherface():
    e=C('esther')
    def f(t,i):
        st(e,0,0,16);rest(e,t*.5);look(e,-4,4*t,3*t);chest(e,'R',t);arm(e,'L',24+8*t,10,56,8);say(e,i,{'plead':.75},.6)
    return f
@scene(6,'P',3.6,0,(0,.98,2.35,1.80))
def banquet():
    k=C('xerxes');e=C('esther');h=C('haman');table(0,-.25,2.1,.62,.74,M('winec',(.24,.035,.05)));c=[cup((x,-.20,.75),1.05) for x in(-.78,.30,.86)];[bread((x,-.32,.79),1.) for x in(-.35,.55)];lathe((-.05,-.28,.75),[(.001,0),(.06,0),(.16,.05),(.17,.06),(.05,.03),(.001,.03)],M('gold'));[ell('grp%d'%q,(-.05+.045*math.cos(q*1.9)*(1+q%3*.5),-.28+.04*math.sin(q*1.9),.82+.012*(q%4)),(.024,)*3,M('grape',(.13,.03,.12),.3),None,2) for q in range(14)]
    def f(t,i):
        st(e,-.70,.32,24);sit(e,1,.50);st(k,0,.34,-6);sit(k,1,.52);st(h,.72,.32,-26);sit(h,1,.50);look(k,2,-14+4*t);look(e,2,12);look(h,2,-12);say(k,i,'smile',.5);quiet(e,i,{'smile':.4,'plead':.3},2);quiet(h,i,{'smile':1.},4);arm(k,'R',52+14*t,4,62,6);c[1].matrix_world=Matrix.Translation(k.hand('R')+Vector((0,-.02,-.05))-Vector((.30,-.20,.75)));arm(k,'L',34,4,50,10);arm(e,'R',22,2,58,16);arm(e,'L',22,2,60,20);arm(h,'R',24,2,60,12);arm(h,'L',22,4,54,16)
    return f
@scene(6,'P',5,1,(0,1.42,1.0,1.12))
def kingrage():
    k=C('xerxes')
    def f(t,i):
        st(k,0,0,-16);lean(k,6);look(k,4,-6+8*t);gest(k,t,'R',64,86,36,10);arm(k,'L',16,8,50);say(k,i,'rage',.5)
    return f
@scene(6,'P',5,0,(0,.98,1.75,2.02))
def haman():
    h=C('haman');e=C('esther')
    def f(t,i):
        st(e,-.42,.06,40);lean(e,-4);look(e,10,8);chest(e,'R',.5);arm(e,'L',30,-2,70,24);e.face({'fear':.35,'cold':.5});st(h,.36,-.05,-58);kneel(h,1);lean(h,8+4*t);look(h,-16,-6);both_out(h,70+8*t,2,30,t);say(h,i,{'fear':1.,'plead':.4},.6)
    return f
# ================= Daniel 5
@scene(6,'P',3.8,0,(0,1.02,2.7,1.95))
def belfeast():
    k=C('belsh');a=C('lord1');b=C('lady1');table(0,-.28,2.5,.62,.74,M('winec',(.17,.04,.20)));c=[cup((x,-.22,.75),1.15) for x in(-.95,-.15,.62,1.05)];[bread((x,-.36,.79),1.) for x in(-.6,.3)];[lathe((x,-.30,.75),[(.001,0),(.07,0),(.18,.06),(.19,.07),(.05,.03),(.001,.03)],M('gold')) for x in(-.38,.85)];C2=C('lord2')
    def f(t,i):
        for q,x,w in((a,-.92,20),(k,-.10,0),(b,.52,-14),(C2,1.02,-28)):st(q,x,.34,w);sit(q,1,.52)
        k.at(-.10,.34,0,(.60-.92));look(k,-8*t,6);look(a,0,12);look(b,-4,-12);look(C2,-2,-10);k.face('joy',.5*MO[i]);a.face('joy',.3*MO[(i+4)%12]);b.face('smile');C2.face('joy',.4*MO[(i+7)%12]);arm(k,'R',96+14*t,14,42);arm(k,'L',34,6,54,8);arm(a,'R',30+18*t,8,70,4);arm(a,'L',34,4,54,10);arm(b,'R',22,2,60,14);arm(b,'L',22,2,56,14);arm(C2,'L',74-12*t,16,44);arm(C2,'R',30,4,54,10)
        for o,q,x in((c[0],a,-.95),(c[1],k,-.15),(c[3],C2,1.05)):o.matrix_world=Matrix.Translation(q.hand('L' if q is C2 else 'R')+Vector((0,-.02,-.04))-Vector((x,-.22,.75)))
    return f
@scene(12,'O',2.6,0,(0,.50,1.6,.95))
def wallhand():
    """a man's hand, writing on the plaster; the letters stay"""
    a=Actor('man',{},None,None,cols={'robe':'white'},seed=60);[setattr(o,'hide_render',True) for k,o in a.O.items() if k!='body'];[setattr(o,'hide_render',True) for o in a.st];B=a.O['body']
    # keep only the right hand and wrist
    g={v.name:v.index for v in B.vertex_groups};keep={g[k] for k in g if k.endswith('.R') and any(w in k for w in('finger','metacarpal','wrist','lowerarm02'))};vg=B.vertex_groups.new(name='KEEP');vg.add([v.index for v in B.data.vertices if sum(x.weight for x in v.groups if x.group in keep)>.55],1.,'REPLACE');m=B.modifiers.new('k','MASK');m.vertex_group='KEEP'
    gl=bpy.data.materials.new('glow');gl.use_nodes=True;gl['rv']=1;b=_pr2(gl);b.inputs['Base Color'].default_value=(1,.80,.38,1);b.inputs['Emission Color'].default_value=(1,.70,.25,1);b.inputs['Emission Strength'].default_value=1.
    W_='\u05de\u05e0\u05d0 \u05de\u05e0\u05d0 \u05ea\u05e7\u05dc \u05d5\u05e4\u05e8\u05e1\u05d9\u05df';fnt=bpy.data.fonts.load(HEB);L=[];x=.70
    for ch in W_:
        if ch==' ':x-=.055;continue
        c=bpy.data.curves.new('t','FONT');c.body=ch;c.font=fnt;c.size=.22;c.extrude=.004;c.bevel_depth=.0015;o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);o.data.materials.append(gl);bpy.context.view_layer.update();w=o.dimensions.x or .05;x-=w+.016;o.matrix_world=Matrix.Translation((x-c.offset_x,.0,.46))@R3('X',90);L.append((o,x))
    P=[]
    def f(t,i):
        n=min(len(L),int(round((i+.5)/11*len(L))));
        for k,(o,x) in enumerate(L):o.hide_render=k>=n
        a.zero();a.at(0,0,0);a.R('upperarm01.R','X',-92);a.R('wrist.R','X',8);tip=a.hand('R');T_=Vector((L[min(n,len(L)-1)][1]+.02,-.10,.50+.03*math.sin(i*2.1)));Rm=R3('Y',-34)@R3('X',-24);a.root.matrix_world=Matrix.Translation(T_)@Matrix.Scale(1.7,4)@Rm@R3('Z',180)@Matrix.Translation(-tip)@Matrix.Diagonal((actor.NW[0],actor.NW[1],1,1))
        if i>=11:B.hide_render=True
    return f
@scene(6,'P',5.5,1,(0,1.42,1.0,1.10))
def belfear():
    k=C('belsh')
    def f(t,i):
        st(k,0,0,-12+3*sn(i*.37));lean(k,-6-3*t);look(k,-10,-12+3*(i%2));both_out(k,40,14+2*(i%2),70,t);say(k,i,{'fear':1.1},.35)
    return f
@scene(6,'P',4.4,1,(.02,1.42,1.34,1.16))
def danread():
    a=C('daniel');k=C('belsh')
    def f(t,i):
        st(a,-.36,0,44);st(k,.40,.06,-48);rest(a,t*.5);look(a,-6,6);look(k,-10,-4);gest(a,t,'L',104,124,34,10);arm(a,'R',10,3,34);say(a,i,{'stern':.8,'sad':.2},.6);k.face({'fear':.75});chest(k,'R',t);arm(k,'L',10,4,24)
    return f
# ================= Luke 15
@scene(6,'P',4.4,1,(0,1.38,1.30,1.10))
def askfather():
    a=C('rich');b=C('father')
    def f(t,i):
        st(a,-.28,0,50);st(b,.27,.03,-44);rest(a,t*.5);look(a,-2,6);look(b,8,-4);gest(a,t,'R',34,56,52,8);arm(a,'L',8,2,20);say(a,i,{'cold':.5,'stern':.3});quiet(b,i,'sad',2);chest(b,'L',t);arm(b,'R',8,2,18)
    return f
@scene(6,'P',3,0,(0,.56,1.35,1.40))
def sonlow():
    a=C('son')
    def f(t,i):
        st(a,-.10,.05,58);floor(a,.21);lean(a,24+4*t);look(a,20+5*t,4);arm(a,'L',66,2,34,14);arm(a,'R',60,0,40,22);a.face({'grief':.7,'sad':.4},0,1. if i==5 else 0)
    return f
@scene(6,'P',4.4,1,(0,1.38,.94,1.06))
def sonsay():
    a=C('son')
    def f(t,i):
        st(a,0,0,-12);rest(a,t*.5);lean(a,4);look(a,-8-6*t,-6*t);chest(a,'R',t);arm(a,'L',24+6*t,10,52);say(a,i,{'plead':.9,'sad':.3},.55)
    return f
@scene(12,'O',5,0,(.02,.99,2.3,2.08))
def runembrace():
    a=C('son');b=C('father')
    def f(t,i):
        t=.50+.50*t;v=1;u=.25+.75*sm((t-.5)/.42);st(a,-.40+.18*u,0,66);st(b,.80-.62*v,.02,-66)
        if v<1:
            walkp(b,PI2*v*1.5,30,50,12,0,('L','R'));both_out(b,74,20,22);look(b,-6);b.face('joy',.4)
        else:lean(b,8);look(b,16*u,8*u,-8*u);arm(b,'R',74-14*u,6+2*u,22+44*u,44*u);arm(b,'L',74-20*u,4,22+44*u,34*u);b.face({'joy':.6,'grief':.4},.2)
        lean(a,8+6*u);look(a,18-6*u,8*u,8*u);arm(a,'L',10+44*u,4,20+40*u,40*u);arm(a,'R',10+40*u,4,20+42*u,28*u);a.face({'grief':.9})
    return f
@scene(6,'P',4,0,(0,1.0,2.35,1.84))
def homefeast():
    a=C('rich');b=C('father');c=C('mary');table(0,-.26,2.1,.62,.74);k=[cup((x,-.20,.75),.95,CLAY()) for x in(-.70,.08,.80)];[bread((x,-.32,.79),1.15) for x in(-.35,-.22,.42)];lathe((.18,-.32,.75),[(.001,0),(.08,0),(.20,.05),(.21,.06),(.06,.03),(.001,.03)],CLAY());ell('roast',(.18,-.32,.84),(.15,.09,.075),M('roast',(.24,.10,.04),.4))
    def f(t,i):
        for q,x,w in((c,-.72,24),(b,-.02,14),(a,.62,-18)):st(q,x,.33,w);sit(q,1,.51)
        look(b,4,14);look(a,6,-14);look(c,0,14);say(b,i,'joy',.4);quiet(a,i,{'joy':.6,'grief':.25},1);quiet(c,i,'joy',4);arm(b,'L',60,18,30,6);arm(b,'R',52+12*t,4,60,8);arm(a,'R',22,2,60,12);arm(a,'L',22,2,58,14);both_out(c,34,4,70,t);k[1].matrix_world=Matrix.Translation(b.hand('R')+Vector((0,-.02,-.05))-Vector((.08,-.20,.75)))
    return f
@scene(6,'P',4.6,1,(0,1.40,1.40,1.12))
def elderson():
    a=C('elder');b=C('father')
    def f(t,i):
        st(a,-.30,0,28);st(b,.28,.03,-52);look(a,2,-10+8*t);look(b,-2,-6,-3);gest(a,t,'R',36,62,48,18);arm(a,'L',12,4,40);say(a,i,'angry',.55);arm(b,'R',56+6*t,2,34,4);arm(b,'L',30,4,56);quiet(b,i,{'plead':.8},2)
    return f
# ================= the Last Supper
@scene(6,'P',3.4,0,(0,1.0,3.1,1.62))
def supper():
    j=C('jesus');A=[(C('peter'),-.62,.40,26),(C('d1'),-1.16,.36,34),(C('john'),.52,.42,-24),(C('d3'),1.12,.36,-34)];table(0,-.28,2.95,.62,.74);[cup((x,-.20+.05*(k%2),.75),.85,CLAY()) for k,x in enumerate((-1.2,-.75,.30,.85,1.25))];[bread((x,-.33,.79),1.) for x in(-.9,-.42,.62,1.05)];L=bread((0,0,0),1.25);lathe((.02,-.34,.75),[(.001,0),(.08,0),(.20,.04),(.21,.055),(.06,.03),(.001,.03)],CLAY())
    for x in(-.24,.44):lathe((x,-.40,.75),[(.001,0),(.05,0),(.06,.02),(.03,.035),(.001,.03)],CLAY());ell('fl',(x+.0,-.40,.805),(.010,.010,.024),M('flamey',(1.,.72,.30)))
    def f(t,i):
        st(j,0,.40,0);sit(j,1,.56);look(j,8-6*t,6*t);arm(j,'L',26+6*t,0,66,22);arm(j,'R',26+6*t,0,66,22);say(j,i,{'sad':.35},.45);L.matrix_world=Matrix.Translation((j.hand('L')+j.hand('R'))/2+Vector((0,-.05,.04)))
        for k,(a,x,y,w) in enumerate(A):st(a,x,y,w);sit(a,1,.52);rest(a,t*.5,k*.3);lean(a,4+3*(k%2));look(a,2,(10,16,-8,-14)[k]*.8);quiet(a,i,({'sad':.6},{'awe':.5},{'sad':.8},{'awe':.35,'sad':.4})[k],k*3);arm(a,'R',22,2,62+12*(k%2),14);arm(a,'L',24+14*(k==1)*t,2,60,18)
    return f
@scene(12,'O',3.2,1,(0,1.36,.96,1.08))
def breadbreak():
    j=C('jesus');a=halfloaf(-1);b=halfloaf(1);cr=[ell('cr',(0,0,0),(.006,.005,.004),M('crumb',(.74,.60,.40)),None,2) for _ in range(9)]
    def f(t,i):
        u=1-sm(t*2.4);v=sm(t*2.6-1.35);st(j,0,0,0);look(j,16-34*sm(math.sin(min(1,t*2.1)*math.pi)),0);arm(j,'L',22,-2+2*v,74,30-12*v);arm(j,'R',22,-2+2*v,74,30-12*v);j.face({'pray':sm(math.sin(min(1,t*2.1)*math.pi)),'sad':.4,'smile':.15},.3*MO[i]*(t>.6));m=(j.hand('L')+j.hand('R'))/2+Vector((0,-.05,.05));d=.036*v
        a.matrix_world=Matrix.Translation(m+Vector((-d,0,0)))@R3('Y',-26*v)@R3('X',34);b.matrix_world=Matrix.Translation(m+Vector((d,0,0)))@R3('Y',26*v)@R3('X',34);rg=random.Random(i)
        for c in cr:c.matrix_world=Matrix.Translation(m+Vector((rg.uniform(-.04,.04),rg.uniform(-.02,.02),-rg.uniform(.02,.16)*v)));c.hide_render=v<.2
    return f
@scene(6,'P',3.8,1,(0,1.40,.96,1.10))
def cupraise():
    j=C('jesus');c=cup((0,0,0),1.25,CLAY())
    def f(t,i):
        st(j,0,0,6);rest(j,t*.5);look(j,-2-4*t);arm(j,'L',18+12*t,-2,74-2*t,32);arm(j,'R',18+12*t,-2,74-2*t,32);say(j,i,{'sad':.3,'smile':.2},.5);c.matrix_world=Matrix.Translation((j.hand('L')+j.hand('R'))/2+Vector((0,-.035,-.03)))
    return f
@scene(6,'P',4.2,1,(0,1.40,1.12,1.08))
def isiti():
    a=C('judas');j=C('jesus')
    def f(t,i):
        st(j,-.26,.03,34);st(a,.28,0,-44);look(j,4,8);look(a,6,-8+4*t);arm(j,'L',26,2,70,18);arm(j,'R',10,2,24);chest(a,'R',t);arm(a,'L',10,2,20);say(a,i,{'cold':.6,'fear':.3},.5);quiet(j,i,{'sad':.9},2)
    return f
# ================= Pentecost
@scene(6,'P',3.6,0,(0,1.0,2.7,2.10))
def upperroom():
    A=[(C('mary'),0,.02,0,0),(C('peter'),-.56,.08,20,1),(C('john'),.56,.06,-20,2),(C('d1'),-1.05,.22,34,3),(C('d3'),1.05,.22,-32,4)]
    def f(t,i):
        for a,x,y,w,k in A:
            st(a,x,y,w);rest(a,t*.5,k*.21);look(a,-18-6*t,0,(-1)**k*4)
            if k==0:kneel(a,1);pray(a,24+5*t,86)
            elif k in(1,2):both_out(a,58+10*t,24,44,t)
            else:pray(a,22,86)
            a.face(({'awe':.8,'joy':.4},{'awe':1.},{'joy':.7,'awe':.4},{'pray':1.,'smile':.4},{'awe':.9})[k],.35*MO[(i+k*3)%12]*(k!=3))
    return f
@scene(6,'P',4.8,1,(0,1.44,1.90,1.16))
def peterspeaks():
    p=C('peter');a=C('john');b=C('d1')
    def f(t,i):
        st(p,0,-.06,6);rest(p,t*.5);look(p,-4,8*t-4);gest(p,t,'R',86,112,34,24);arm(p,'L',34+6*t,16,44);say(p,i,{'joy':.35,'stern':.4},.8);st(a,-.56,.22,16);st(b,.54,.24,-16);look(a,-2,12);look(b,-2,-10);hang(a);hang(b);quiet(a,i,'smile',1);quiet(b,i,{'smile':.5},5)
    return f
@scene(6,'P',4,1,(.09,1.38,2.10,1.06))
def amazed():
    A=[(C('d4'),-.52,.10,28),(C('orpah'),-.08,-.03,8),(C('d5'),.34,.10,-10),(C('boaz'),.70,.0,-30)]
    def f(t,i):
        for k,(a,x,y,w) in enumerate(A):st(a,x,y,w);rest(a,t*.5,k*.3);look(a,-8,(-1)**k*8*t,(-1)**k*3);(chest(a,'R',t) if k%2 else gest(a,t,'R',24,40,62,6));arm(a,'L',8,2,20);a.face(({'awe':1.},{'awe':.9,'joy':.2},{'fear':.45,'awe':.5},{'awe':1.})[k],.45*MO[(i*2+k*4)%12])
    return f
# ================= 1 Samuel 17 (David and Goliath)
@scene(6,'P',4,0,(0,1.36,2.6,2.7))
def goliathcry():
    g=Actor('man',{'C:volume-incr':.8,'E:scale-incr':.2},(.055,9000,.7,BLK),(.07,1.2,BLK),cols={'robe':(.24,.075,.05)},sc=1.32,seed=40);warrior(g)
    def f(t,i):
        st(g,0,.0,-8);rest(g,t*.5);look(g,-6,-6+6*t);gest(g,t,'R',60,96,40,18);arm(g,'L',30+8*t,22,40);say(g,i,{'stern':1.},.8)
    return f
@scene(8,'O',5,0,(0,1.30,2.6,2.7))
def davidrun():
    g=Actor('man',{'C:volume-incr':.8,'E:scale-incr':.2},(.055,9000,.7,BLK),(.07,1.2,BLK),cols={'robe':(.24,.075,.05)},sc=1.32,seed=40);warrior(g)
    d=Actor('lad',{'E:scale-incr':.4,'head/head-round':.4},(.07,9000,.8,DBR),None,cols={'robe':'sky'},sc=.80,seed=41)
    def f(t,i):
        st(g,-.52,.06,34);st(d,.50,.04,-30);look(g,-4,-8);look(d,-2,8)
        gest(g,t,'R',40,70,50,14,8);arm(g,'L',20+14*t,10,30)
        rest(d,t*.4,.3);gest(d,sm(t*1.6),'R',60,120,70,22,14);arm(d,'L',10,4,30)
        say(g,i,{'angry':.8,'stern':.4},.7);quiet(d,i,'calm',ph=2)
    return f
@scene(8,'O',5,0,(0,1.10,2.4,2.5))
def stonehit():
    g=Actor('man',{'C:volume-incr':.8,'E:scale-incr':.2},(.055,9000,.7,BLK),(.07,1.2,BLK),cols={'robe':(.24,.075,.05)},sc=1.32,seed=40);warrior(g)
    d=Actor('lad',{'E:scale-incr':.4,'head/head-round':.4},(.07,9000,.8,DBR),None,cols={'robe':'sky'},sc=.80,seed=41)
    def f(t,i):
        st(g,-.52,.06,34);st(d,.50,.04,-30);u=sm(max(0,(t-.35)*1.6))
        gest(d,sm(t*2),'R',60,120,70,22,14);arm(d,'L',10,4,30);look(d,-2,8)
        kneel(g,u,.95*u);lean(g,4+96*u);look(g,-14*(1-u)+4*u);both_out(g,40+92*u,8,40-14*u);g.face({'awe':1-u,'pray':u},.3*(1-u))
    return f
# ================= Genesis 8-9 (Noah) and Luke 2 (Christmas)
@scene(6,'P',4,0,(0,1.02,1.9,2.0))
def noahpray():
    altar(.42,.05,.60,.60)
    n=Actor('man',{'head/head-age-incr':.8,'E:bag-incr':.3},(.10,9000,.6,WHT),(.12,1.,WHT),cols={'robe':(.46,.40,.30)},age=.8,seed=50)
    def f(t,i):
        st(n,-.30,-.04,30);kneel(n,1);lean(n,4-6*t);look(n,-14-6*t)
        for q in 'LR':arm(n,q,50+16*t,18,50)
        n.face({'pray':1.,'awe':.6},0)
    return f
@scene(6,'P',4,0,(0,1.10,1.95,2.1))
def noahrainbow():
    n=Actor('man',{'head/head-age-incr':.8,'E:bag-incr':.3},(.10,9000,.6,WHT),(.12,1.,WHT),cols={'robe':(.46,.40,.30)},age=.8,seed=50)
    def f(t,i):
        st(n,0,-.04,-4);rest(n,t*.5);look(n,-14,8*t-4);gest(n,t,'R',60,100,50,18);arm(n,'L',30,22,40);say(n,i,{'joy':.5,'calm':.4},.6)
    return f
def swaddle(x,y,z):
    """linen wound round and round a small child, wide at the shoulders and narrow at the feet"""
    from mathutils import noise as mn
    V=[];F=[];n=120;K=48
    for i in range(n):
        u=i/(n-1);r=.074*(1-.42*u)*min(1,math.sqrt(max(0,1-(1-min(1,u*7))**2))+.30)*math.sqrt(max(.0,1-max(0,(u-.88)/.12)**2)+.02);
        for k in range(K):
            a=k/K*PI2;w=(u*9+a/PI2*(1 if a<math.pi else 1))%1;rr=r*(1+.055*(w**.5)-.03)+.0025*mn.noise(Vector((u*18,math.cos(a)*2,math.sin(a)*2)));V.append((x+.345*u,y+rr*math.cos(a)*1.02,z+rr*math.sin(a)*.86))
    F=[(i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k) for i in range(n-1) for k in range(K)];return obj('swad',V,F,M('swad',(.80,.75,.64)))
def infant(x,y,z):
    """a sleeping newborn: only the head is seen, the rest is in the linen"""
    a=Actor('lad',{'head/head-round':1.,'head/head-fat-incr':1.,'C:volume-incr':1.,'E:scale-incr':.3},None,None,brow=None,cols={'robe':'white'},skin='fair',sc=.60,seed=300)
    if MADE_ and MADE_[-1] is a:MADE_.pop()
    H=a.head
    for k,o in a.O.items():
        if k not in('body','eyeL','eyeR'):o.hide_render=True
    B=a.O['body'];g_=B.vertex_groups.new(name='keep');g_.add([int(i) for i in np.where((a.V[:,2]>H[2]-.150)&(np.abs(a.V[:,0]-H[0])<.11))[0]],1.,'REPLACE');x_=B.modifiers.new('mk','MASK');x_.vertex_group='keep';B.modifiers.move(len(B.modifiers)-1,0)
    a.zero();a.face({'calm':1.},0,1.);bpy.context.view_layer.update()
    k=a.sc;a.root.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(-90),4,'Y')@Matrix.Rotation(math.radians(38),4,'Z')@Matrix.Diagonal((k,k,k,1))@Matrix.Translation(-Vector((float(H[0]),float(H[1])+.075,float(H[2])-.02)));return a
@scene(6,'P',4,1,(0,1.14,1.9,1.9))
def manger():
    a=Actor('lady',{'head/head-oval':.6,'E:scale-incr':.3},(.05,4000,.3,DBR),None,cols={'robe':(.075,.15,.30),'veil':(.10,.19,.36)},seed=41);baby=infant(.04-.155,-.36,.445);b=Actor('man',{'head/head-square':.4,'nose/nose-hump-incr':.4},(.11,10000,.7,DBR),(.085,1.2,DBR,.7),cols={'robe':(.30,.20,.12)},skin='olive',age=.35,seed=301)
    wd=M('wood',(.30,.19,.10));x,y=.04,-.36
    for q in(-1,1):boxm((x+q*.27,y,.18),(.05,.05,.36),wd,.008);boxm((x,y+q*.12,.33),(.62,.03,.14),wd,.008)
    boxm((x,y,.29),(.60,.24,.04),wd,.008);rg=random.Random(3);st_=M('straw2',(.62,.44,.18))
    for k in range(70):p=Vector((x+rg.uniform(-.28,.28),y+rg.uniform(-.11,.11),.37+rg.uniform(0,.03)));d=Vector((rg.uniform(-1,1),rg.uniform(-.6,.6),rg.uniform(-.1,.35))).normalized()*.07;rod(p-d,p+d,.0028,st_,n=5)
    swaddle(x-.115,y,.440)
    def f(t,i):
        st(a,-.44,.05,30);kneel(a,1,.95);look(a,12,10-4*t);chest(a,'R',t);arm(a,'L',36+8*t,8,50);quiet(a,i,{'smile':.6})
        st(b,.44,.10,-28);rest(b,t*.5);lean(b,8+2*t);look(b,16,-6);arm(b,'R',26+10*t,10,46);arm(b,'L',12,6,30);quiet(b,i,{'smile':.45},ph=3)
    return f
# ================= Luke 10 (Good Samaritan), John 20 (the empty tomb), Jonah 4 (under the booth)
@scene(6,'P',4,0,(0,.92,2.2,1.9))
def samaritan():
    w=Actor('man',{'E:scale-incr':-.1},(.08,9000,.7,BLK),(.06,1.,BLK),cols={'robe':(.55,.48,.40)},seed=80)
    s=Actor('man',{'E:scale-incr':.2,'head/head-oval':.4},(.10,9000,.6,DBR),(.07,1.,DBR),cols={'robe':(.20,.30,.44)},skin='tan',seed=81)
    def f(t,i):
        st(s,.22,.26,-24);kneel(s,1,.55);lean(s,16+4*t);look(s,20,-10);arm(s,'R',44+8*t,8,34);arm(s,'L',40,12,44+6*t);quiet(s,i,{'sad':.5},ph=2)
        w.zero();lying(w,-.80,-.16,.13,-90,14);w.R('head','Z',14);arm(w,'L',14+6*t,16,40);arm(w,'R',8,12,20);w.face({'grief':.6},.1)
    return f
@scene(6,'P',4,0,(0,1.02,2.0,2.2))
def emptytomb():
    m=C('mary')
    ang=[Actor('man',{'E:scale-incr':.2,'head/head-oval':.5},(.16,10000,.6,((.30,.20,.10),(.10,.06,.03))[k]),None,cols={'robe':(.97,.97,.95)},skin=('fair','dark')[k],sc=1.03,seed=90+k) for k in range(2)]
    def f(t,i):
        st(m,-.02,-.30,-10);kneel(m,1,.6);look(m,-14,8-6*t);arm(m,'L',58+8*t,16,50);arm(m,'R',52,12,60);quiet(m,i,'awe',ph=1)
        for k,a in enumerate(ang):
            z=k*2-1;st(a,z*.50,.16,-z*24);rest(a,t*.5,k*.5);look(a,10,-z*(8-4*t))
            if k:gest(a,t,'R',46,74,40,18);arm(a,'L',14,8,30);say(a,i,{'smile':.3},.6)
            else:arm(a,'L',20+6*t,18,40);arm(a,'R',14,8,30);quiet(a,i,{'smile':.3},ph=2)
    return f
@scene(8,'O',5,0,(0,1.00,2.3,2.2))
def gourd():
    j=Actor('man',{'head/head-age-incr':.5},(.10,9000,.6,BLK),(.10,1.,BLK),cols={'robe':(.52,.38,.26)},seed=70)
    def f(t,i):
        st(j,0,-.04,-10);sit(j,1,.46);look(j,-10-4*t,-10+t*6)
        arm(j,'R',40+30*t,20,70);arm(j,'L',22,10,30);quiet(j,i,'grief',ph=0)
    return f
# ================= Genesis 7 (the ark), Genesis 28 (Jacob's ladder), Mark 4 (the storm stilled)
@scene(6,'P',4,0,(0,1.00,2.8,2.2))
def noahark():
    boxm((.10,.62,.40),(1.8,.5,.82),M('ark',(.42,.30,.16)),.02)
    n=Actor('man',{'head/head-age-incr':.8,'E:bag-incr':.3},(.10,9000,.6,WHT),(.12,1.,WHT),cols={'robe':(.46,.40,.30)},age=.8,seed=50)
    def f(t,i):
        st(n,-.34,-.02,20);rest(n,t*.5);look(n,-10,8*t-4);gest(n,t,'R',50,110,60,16);arm(n,'L',24,12,40);say(n,i,{'stern':.6},.6)
    return f
@scene(6,'P',4,0,(0,1.20,2.9,2.7))
def ladder():
    j=Actor('man',{'E:scale-incr':.1},(.10,9000,.6,BLK),(.10,1.,BLK),cols={'robe':(.52,.38,.26)},seed=100)
    rails=[]
    for x in (-.30,.30):
        pts=[Vector((x,.55,z)) for z in [k*.13 for k in range(21)]]
        V,F=tube(pts,[.03]*len(pts),8);rails.append(obj('rail%d'%(x>0),V,F,M('wood',(.40,.28,.14))))
    for k in range(20):
        boxm((0,.55,.13+k*.13),(.62,.03,.03),M('wood',(.40,.28,.14)),.004)
    ang=[Actor('man',{'E:scale-incr':.2},(.10,9000,.6,DBR),(.12,1.,DBR),cols={'robe':(.97,.97,.95)},seed=110+k) for k in range(2)]
    def f(t,i):
        lying(j,-.10,.06,.13,-90,8);look(j,0,-10,0)
        st(ang[0],.14,.52,0,dz=.25+.80*t);arm(ang[0],'L',40,16,30);arm(ang[0],'R',40,16,30)
        st(ang[1],-.14,.52,0,dz=.85+.60*t);arm(ang[1],'L',40,16,30);arm(ang[1],'R',40,16,30)
    return f
@scene(8,'P',4,0,(0,1.00,2.8,2.4))
def stormcalm():
    boxm((0,.50,.14),(2.2,.8,.32),M('boat',(.46,.32,.18)),.04)
    j=C('jesus');p=C('peter');d=C('d2')
    def f(t,i):
        st(j,0,.44,0,dz=.30);gest(j,t,'R',60,120,80,30);look(j,-6,-8)
        st(p,-.48,.30,-30,dz=.30);kneel(p,1,.95);look(p,-14,-6);arm(p,'L',30,12,50)
        st(d,.48,.30,30,dz=.30);rest(d,t*.4);look(d,4,-10);arm(d,'R',22,8,30);quiet(d,i,'fear')
    return f
# ================= Daniel 6 (the lions' den), Matthew 14 (walking on the water), Luke 19 (Zacchaeus)
@scene(6,'P',4,0,(0,1.00,2.6,2.4))
def liondens():
    boxm((0,.70,.08),(2.0,.30,.20),M('stone',(.50,.44,.36)),.03)
    d=C('daniel');k=C('belsh')
    def f(t,i):
        st(d,0,.30,0);kneel(d,1,.9);lean(d,-6*t);look(d,-18,0);arm(d,'R',50+18*t,14,50);arm(d,'L',50+18*t,14,50)
        st(k,.46,.82,-150);rest(k,t*.4);look(k,-8,-14);gest(k,t,'L',40,90,60,20);quiet(k,i,'grief',ph=1)
    return f
@scene(6,'P',4,0,(0,1.00,2.8,2.4))
def walkwater():
    boxm((0,.60,-.03),(3.2,2.6,.04),M('sea',(.18,.36,.52)),.01)
    boxm((0,1.05,.04),(2.2,.6,.22),M('boat',(.46,.32,.18)),.04)
    j=C('jesus');p=C('peter')
    def f(t,i):
        st(j,.10,.30,0,dz=0);gest(j,t,'R',60,120,80,30);look(j,-6,-8)
        st(p,-.26,.55,-25,dz=0);arm(p,'L',40,20,40);arm(p,'R',40,20,40);look(p,-10,-10+6*t);quiet(p,i,'fear')
    return f
@scene(6,'P',4,0,(0,1.20,2.6,2.6))
def zacch():
    bk=M('bark',(.20,.14,.09));rg=np.random.default_rng(4);V=[];F=[];T=Vector((.52,.62,0))
    pts=[T+Vector((.05*math.sin(k*.9),.03*math.cos(k*1.3),k*.105)) for k in range(12)];v,f=tube(pts,[.21-.055*min(1,k/2.)-.0022*k for k in range(12)],16);obj('trunk',v,f,bk)
    for k in range(6):an=k*1.05+.2;rod(T+Vector((.07*math.cos(an),.07*math.sin(an),.16)),T+Vector((.36*math.cos(an),.26*math.sin(an),-.03)),.062,bk,.022)
    for dx,dy,dz in((-.62,.22,.95),(.60,.24,.90),(-.22,.42,1.25),(.26,.40,1.20)):
        p0=T+Vector((0,0,1.08));p2=T+Vector((dx,dy,1.05+dz));p1=(p0+p2)/2+Vector((dx*.22,0,-.10));P3=[p0.lerp(p1,j/8).lerp(p1.lerp(p2,j/8),j/8) for j in range(9)];v,f=tube(P3,[.095-.0072*j for j in range(9)],12);obj('limb',v,f,bk)
    rod((.18,.50,1.02),(.90,.52,1.08),.062,bk,.045)
    for k in range(13):
        a=k*2.4;q=T+Vector((0,0,1.15+.05*k));e=q+Vector((math.cos(a)*(.62+.2*rg.random()),.25+.35*abs(math.sin(a)),.25+.6*rg.random()));rod(q,e,.032,bk,.010,n=7)
        for j in range(430):
            c=np.array(e)*.65+np.array(q)*.35+rg.normal(0,.16,3)*np.array([1.2,.8,.9]);u=rg.normal(0,1,3);u/=np.linalg.norm(u);w=np.cross(u,rg.normal(0,1,3));w/=np.linalg.norm(w);l=rg.uniform(.05,.09);n=len(V)
            if c[1]<.50 and abs(c[0]-.5)<.27 and c[2]<2.55:continue
            V+=[c,c+u*l*.5+w*l*.33,c+u*l,c+u*l*.5-w*l*.33];F.append((n,n+1,n+2,n+3))
    obj('leaves',[tuple(x) for x in V],F,M('leaf3',(.10,.17,.05),.6))
    z=Actor('lad',{'E:scale-incr':.4,'head/head-round':.4},(.07,9000,.8,BLK),None,cols={'robe':(.80,.62,.18)},sc=.8,seed=120)
    j=C('jesus')
    def f(t,i):
        st(z,.50,.50,0,dz=1.04);look(z,-6,8*t-4);arm(z,'R',40,16,40);arm(z,'L',26,10,30);quiet(z,i,'joy')
        st(j,-.22,.30,25,dz=0);look(j,-22,-8);gest(j,t,'R',60,120,70,24)
    return f
def halfloaf(sg,seed=1):
    """half of a round barley loaf: floured crust outside, torn crumb inside"""
    def mt(n,c0,c1,sc,bmp,rough=.9):
        m=bpy.data.materials.new(n);m.use_nodes=True;m['rv']=1;t=m.node_tree;L=t.links.new;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');q=t.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=9;q.inputs['Roughness'].default_value=.65;tc=t.nodes.new('ShaderNodeTexCoord');L(tc.outputs['Object'],q.inputs[0]);r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[0].color=(*c0,1);e[1].position=.62;e[1].color=(*c1,1);L(q.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.01,.006,.003);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=bmp;L(q.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
    from mathutils import noise;V=[];F=[];R_=.098;nr,na=14,40;nz=lambda x,y,z:noise.noise(Vector((x,y,z)))
    for top in(1,0):
        for i in range(nr+1):
            r=i/nr
            for j in range(na+1):
                a=-math.pi/2+math.pi*j/na;x=r*R_*math.cos(a);y=r*R_*math.sin(a);tear=.011*nz(y*38+seed,3,1)+.006*nz(y*110,top*2.,5);x=x+tear*(1-min(1,x/.03)) if x<.03 else x
                h=.040*(1-r**2.6)**.6*(1+.22*nz(x*30,y*30,seed)) if top else -.012*(1-r**6)**.5
                V.append((sg*x,y,h))
    W=na+1;o=(nr+1)*W
    for q in(0,o):
        for i in range(nr):
            for j in range(na):k=q+i*W+j;F.append((k,k+W,k+W+1,k+1))
    n1=len(F)
    # the torn face joins the top and bottom edges along the diameter
    E0=[i*W+na for i in range(nr,-1,-1)]+[i*W for i in range(1,nr+1)];m=6;base=len(V)
    for k in E0:
        a,b=Vector(V[k]),Vector(V[k+o])
        for z in range(m+1):
            u=z/m;p=a.lerp(b,u);V.append((p.x-sg*(.010*abs(nz(p.y*60,p.z*60,7))+.004)*math.sin(u*3.1416),p.y,p.z))
    for i in range(len(E0)-1):
        for z in range(m):k=base+i*(m+1)+z;F.append((k,k+1,k+m+2,k+m+1))
    ob=obj('loaf',V,F,mt('crust',(.30,.135,.045),(.66,.45,.24),34,.004));ob.data.materials.append(mt('crumbin',(.55,.38,.20),(.80,.65,.44),150,.003,1.))
    for k,q in enumerate(ob.data.polygons):q.material_index=1 if k>=n1 else 0
    return ob
def warrior(a):
    import armour;armour.warrior(a)
# ================= the prophets and teachers, each his own man
@scene(6,'P',4.4,1,(0,1.42,1.10,1.14))
def saymoses():
    a=Actor('cloak',{'nose/nose-hump-incr':.5,'C:inner-decr':.4,'head/head-age-incr':.4},(.20,13000,.6,WHT),(.20,1.4,WHT,.7),brow=(.3,.29,.27),cols={'robe':'linen','cloak':'rust'},skin='tan',age=.75,sc=1.04,seed=201)
    def f(t,i):st(a,0,0,-12);rest(a,t*.5);look(a,-6,6-10*t);gest(a,t,'L',50,92,30,22);arm(a,'R',34+6*t,14,46);say(a,i,{'stern':.7},.8)
    return f
@scene(6,'P',4.4,1,(0,1.42,1.10,1.14))
def sayisaiah():
    a=Actor('cloak',{'head/head-oval':.6,'nose/nose-hump-incr':.3},(.17,13000,.5,DBR),(.09,1.2,DBR,.6),brow=(.03,.018,.01),cols={'robe':'white','cloak':'blue'},skin='olive',age=.35,sc=1.,seed=202)
    def f(t,i):st(a,0,0,10);rest(a,t*.5);look(a,-10,-6+12*t);both_out(a,40,24,46,t);say(a,i,{'awe':.7},.8)
    return f
@scene(6,'P',4.2,1,(0,1.42,1.10,1.14))
def sayjeremiah():
    a=Actor('head',{'C:inner-decr':.6,'head/head-diamond' if 0 else 'head/head-oval':.3},(.10,9500,.7,BRN),(.075,1.1,BRN),brow=(.04,.02,.01),cols={'robe':'grey','sc':'rust'},skin='tan',age=.3,sc=.99,seed=203)
    def f(t,i):st(a,0,0,16);rest(a,t*.5);look(a,2,-8+8*t);gest(a,t,'R',30,52,78,10);arm(a,'L',16+6*t,10,70,30);say(a,i,'grief',.7)
    return f
@scene(6,'P',4.8,1,(0,1.42,1.10,1.14))
def saywarn():
    a=Actor('man',{'nose/nose-hump-incr':.6,'C:inner-decr':.5},(.13,11000,.9,BRN),(.11,1.3,BRN,.9),brow=(.04,.02,.01),cols={'robe':'ochre'},skin='dark',age=.4,sc=1.02,seed=204)
    def f(t,i):st(a,0,0,-16);rest(a,t*.5);lean(a,5);look(a,-2,8-6*t);gest(a,t,'R',70,104,26,14);arm(a,'L',12,8,40);say(a,i,{'stern':1.},.9)
    return f
@scene(6,'P',4.4,1,(0,1.42,1.10,1.14))
def sayezekiel():
    a=Actor('head',{'head/head-square':.4,'nose/nose-hump-incr':.5},(.12,9500,.6,GRY),(.17,1.3,GRY,.7),brow=(.14,.13,.12),cols={'robe':'teal','sc':'sand'},skin='olive',age=.6,sc=1.01,seed=205)
    def f(t,i):st(a,0,0,8);rest(a,t*.5);look(a,-14,-4+8*t);gest(a,t,'L',74,110,24,20);arm(a,'R',30+6*t,20,50);say(a,i,{'awe':.8},.8)
    return f
@scene(6,'P',4.4,0,(0,1.02,2.0,2.10))
def saywide():
    a=Actor('cloak',{'head/head-oval':.4,'nose/nose-hump-incr':.5},(.15,12000,.7,DBR),(.13,1.3,DBR,.8),brow=(.03,.02,.01),cols={'robe':'cream','cloak':'green'},skin='dark',age=.4,sc=1.03,seed=206)
    def f(t,i):st(a,0,0,-10);rest(a,t*.5);look(a,-6,6-12*t);both_out(a,58,34,34,t);say(a,i,{'stern':.6},.8)
    return f
# ================= more people: the ones who really met Jesus, more fathers, more prophets
def meet(j,a,t,i,mood,jm={'calm':1.}):
    st(j,-.31,.03,36);st(a,.32,0,-42);rest(j,t*.5);rest(a,t*.5,.4);look(j,3,8)
@scene(6,'P',4.4,1,(0,1.40,1.42,1.14))
def jcent():
    j=C('jesus');a=Actor('man',{'chin/chin-width-incr':.6,'head/head-square':.5,'nose/nose-hump-incr':.5},(.05,9000,.4,DBR),(.012,.7,DBR),cols={'robe':(.30,.035,.03)},skin='fair',age=.4,sc=1.04,seed=401);warrior(a)
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('shield','studs'):o.hide_render=True
    def f(t,i):
        meet(j,a,t,i,0);look(a,12+4*t,-10);chest(a,'R',t);arm(a,'L',10,4,24);arm(j,'R',30+8*t,10,56,10);arm(j,'L',6,2,18);say(a,i,{'plead':.6,'sad':.3},.55);quiet(j,i,{'smile':.25,'calm':.6},2)
    return f
@scene(6,'P',4.4,1,(0,1.40,1.42,1.14))
def jpilate():
    j=C('jesus');a=Actor('cloak',{'head/head-rectangular':.5,'nose/nose-hump-incr':.7,'chin/chin-prominent-incr':.4},(.05,9000,.5,GRY),None,brow=(.12,.10,.09),cols={'robe':'white','cloak':'purple'},skin='fair',age=.5,sc=1.02,seed=402)
    def f(t,i):
        meet(j,a,t,i,0);look(j,8,6);look(a,-6,-10+4*t);gest(a,t,'R',18,30,88,16);arm(a,'L',10,4,30);pray(j,4,58);say(a,i,{'cold':.6,'stern':.4},.6);quiet(j,i,{'sad':.5,'calm':.5},2)
    return f
@scene(6,'P',4.4,1,(0,1.38,1.36,1.12))
def jnico():
    j=C('jesus');a=Actor('head',{'head/head-age-incr':1.,'nose/nose-hump-incr':.9,'E:bag-incr':.8,'C:inner-decr':.5},(.045,4500,.5,WHT),(.16,1.35,WHT,.5),brow=WB,cols={'robe':(.06,.09,.16),'sc':'white'},skin='olive',age=1.,sc=.97,seed=403)
    def f(t,i):
        meet(j,a,t,i,0);look(a,-4,-12);gest(a,t,'R',14,24,96,14);arm(a,'L',18,2,82,30);arm(j,'R',26+18*t,8,66,10);arm(j,'L',8,2,20);say(a,i,{'fear':.2,'plead':.4},.55);quiet(j,i,{'smile':.35},2)
    return f
@scene(6,'P',4.6,1,(0,1.40,1.36,1.12))
def jyoung():
    j=C('jesus');a=Actor('man',{'E:scale-incr':.4,'head/head-oval':.7,'mouth/mouth-lowerlip-volume-incr':.3},(.09,11000,1.3,BLK),None,cols={'robe':(.05,.22,.20),'lea':goldmat('lea')},skin='olive',sc=.99,seed=404)
    def f(t,i):
        meet(j,a,t,i,0);lean(a,5);look(a,-5,-10);both_out(a,14,10,88,t);arm(j,'R',20+14*t,8,70,14);arm(j,'L',6,2,16);say(a,i,{'plead':.7},.6);quiet(j,i,{'sad':.35,'smile':.2},2)
    return f
@scene(6,'P',4.6,1,(0,1.40,1.36,1.12))
def jpeter():
    j=C('jesus');a=C('peter')
    def f(t,i):
        st(j,.31,.03,-36);st(a,-.32,0,42);rest(j,t*.5);rest(a,t*.5,.4);look(j,2,-8);look(a,4,10-4*t);arm(j,'R',18+10*t,12,84,6);arm(j,'L',8,2,18);arm(a,'L',6,2,16);chest(a,'R',t);say(j,i,{'calm':.6,'smile':.2},.55);quiet(a,i,{'sad':.7,'plead':.3},2)
    return f
@scene(6,'P',4.4,1,(0,1.34,1.36,1.16))
def solomon():
    a=Actor('cloak',{'head/head-oval':.5,'nose/nose-hump-incr':.4},(.12,10000,.9,GRY),(.10,1.3,GRY,.9),brow=(.14,.12,.10),cols={'robe':'cream','cloak':'blue','lea':goldmat('lea')},extra=[('king',('crown',))],skin='olive',age=.6,sc=1.02,seed=405);b=Actor('lad',{'E:scale-incr':.3,'head/head-oval':.5},(.08,9500,1.2,BLK),None,cols={'robe':(.42,.20,.07)},skin='olive',sc=.90,seed=406)
    def f(t,i):
        st(a,-.29,.05,38);st(b,.32,-.03,-46);rest(a,t*.5);rest(b,t*.5,.3);look(a,12,10);look(b,-14,-8+3*t);gest(a,t,'R',22,36,76,14);arm(a,'L',34+3*t,4,20,4);pray(b,6,66);say(a,i,{'calm':.7,'smile':.2},.6);quiet(b,i,{'awe':.35},2)
    return f
@scene(6,'P',4.6,1,(0,1.04,1.40,1.20))
def dadboy():
    a=Actor('man',{'chin/chin-width-incr':.4,'E:scale-incr':.2},(.05,9000,.3,BLK),(.03,1.1,BLK),cols={'robe':(.44,.30,.13)},skin='deep',age=.3,sc=1.,seed=407);b=Actor('lad',{'E:scale-incr':.7,'head/head-round':.7},(.035,9000,.3,BLK),None,cols={'robe':'white'},skin='deep',sc=.66,seed=408)
    def f(t,i):
        st(a,-.26,.05,52);st(b,.27,-.02,-50);rest(b,t*.5);rest(a,t*.5);kneel(a,1);look(a,6,8);look(b,-10,-6);arm(a,'L',44+3*t,0,28,6);gest(a,t,'R',30,54,64,8);hang(b,t);say(a,i,{'smile':.45},.6);quiet(b,i,{'joy':.35},2)
    return f
@scene(6,'P',4.4,1,(0,1.22,1.36,1.20))
def eliboy():
    a=Actor('head',{'head/head-age-incr':1.,'E:bag-incr':.9,'nose/nose-hump-incr':.5,'head/head-fat-incr':.4},(.045,4500,.5,WHT),(.20,1.4,WHT,.6),brow=WB,cols={'robe':'sand','sc':'cream'},skin='tan',age=1.,sc=.98,seed=409);b=Actor('lad',{'E:scale-incr':.55,'head/head-round':.6},(.09,9500,.9,BRN),None,cols={'robe':'linen'},skin='olive',sc=.74,seed=410)
    def f(t,i):
        st(a,-.27,.06,42);st(b,.33,-.03,-48);rest(a,t*.5);rest(b,t*.5,.3);look(a,20,12);look(b,-20,-8);arm(a,'L',22+3*t,2,22,6);gest(a,t,'R',18,34,80,14);pray(b,10,70);say(a,i,{'calm':.6,'sad':.2},.55);quiet(b,i,{'awe':.4},2)
    return f
@scene(6,'P',4.4,1,(0,1.16,1.10,1.16))
def psalmist():
    a=Actor('head',{'C:inner-decr':.6,'head/head-oval':.5,'E:bag-incr':.3},(.05,5000,.6,DBR),(.05,1.2,DBR,.8),cols={'robe':(.20,.17,.15),'sc':(.40,.33,.24)},skin='tan',age=.35,sc=1.,seed=411)
    def f(t,i):
        st(a,0,0,22);kneel(a,1);lean(a,4+4*t);look(a,-14+10*t,-6,4);pray(a,26+6*t,96);say(a,i,{'grief':.8,'plead':.4},.6)
    return f
@scene(6,'P',4.2,1,(.02,1.38,2.10,1.06))
def crowdawe():
    A=[(Actor('man',{'chin/chin-width-incr':.4},(.045,9000,.3,BLK),(.03,1.1,BLK),cols={'robe':(.10,.24,.30)},skin='deep',sc=1.02,seed=412),-.62,.10,30),(C('naomi'),-.24,-.05,14),(Actor('lad',{'E:scale-incr':.5,'head/head-round':.4},(.08,9000,1.1,DBR),None,cols={'robe':(.46,.18,.08)},sc=.88,seed=413),.14,-.12,-4),(Actor('head',{'head/head-age-incr':1.,'nose/nose-hump-incr':.7},(.045,4500,.5,WHT),(.12,1.2,WHT,.5),brow=WB,cols={'robe':'grey','sc':(.20,.05,.05)},age=1.,skin='olive',seed=414),.42,.10,-14),(Actor('lady',{'head/head-oval':.6,'E:scale-incr':.4},(.05,4000,.3,BLK),None,cols={'robe':'cream','veil':'sky'},skin='dark',seed=415),.74,.0,-32)]
    def f(t,i):
        for k,(a,x,y,w) in enumerate(A):
            st(a,x,y,w);rest(a,t*.5,k*.23);look(a,-7-3*t*(k%2),(-1)**k*6*t,(-1)**k*2)
            if k==0:gest(a,t,'R',26,44,64,6)
            elif k==1:pray(a,16,92)
            elif k==4:chest(a,'R',t)
            else:hang(a,t)
            arm(a,'L',8,2,20) if k!=1 else 0;a.face(({'awe':1.},{'joy':.5,'awe':.4},{'joy':.7,'awe':.5},{'fear':.3,'awe':.7},{'awe':.9})[k],.4*MO[(i*2+k*5)%12])
    return f
@scene(6,'P',4.4,0,(0,1.02,1.8,2.10))
def sayold():
    a=Actor('cloak',{'head/head-age-incr':1.,'nose/nose-hump-incr':.7,'E:bag-incr':.7,'C:inner-decr':.6},(.16,12000,.4,WHT),(.24,1.4,WHT,.6),brow=WB,cols={'robe':'grey','cloak':'brown'},skin='olive',age=1.,sc=.99,seed=416);s_=staff(1.85)
    def f(t,i):
        st(a,0,0,-14);rest(a,t*.5);lean(a,4);look(a,-4,10-8*t);arm(a,'L',34,10,60);gest(a,t,'R',56,86,34,12);bpy.context.view_layer.update();hold(s_,a,'L',(0,0,0));say(a,i,{'stern':.7,'sad':.2},.8)
    return f
@scene(6,'P',4.4,1,(0,1.42,1.10,1.14))
def saykush():
    a=Actor('cloak',{'chin/chin-width-incr':.4,'C:bones-incr':.5},(.04,9500,.3,BLK),(.045,1.2,BLK,.9),brow=(.01,.008,.006),cols={'robe':(.62,.50,.30),'cloak':'teal'},skin='deep',age=.35,sc=1.03,seed=417)
    def f(t,i):st(a,0,0,14);rest(a,t*.5);look(a,-6,-8+10*t);gest(a,t,'R',62,96,40,16);arm(a,'L',20+8*t,14,66,10);say(a,i,{'stern':.5,'awe':.3},.8)
    return f
@scene(6,'P',4.6,1,(0,1.42,1.10,1.14))
def sayyoung():
    a=Actor('man',{'E:scale-incr':.35,'head/head-oval':.6,'C:bones-incr':.3},(.10,11000,1.3,DBR),(.016,.8,DBR),cols={'robe':(.62,.54,.42)},skin='olive',sc=.99,seed=418)
    def f(t,i):st(a,0,0,-10);rest(a,t*.5);look(a,-10+4*t,8-10*t);both_out(a,46,16,56,t);say(a,i,{'plead':.5,'awe':.4},.75)
    return f
@scene(6,'P',4.6,1,(0,1.42,1.06,1.14))
def kingold():
    k=Actor('cloak',{'C:volume-incr':.5,'head/head-square':.5,'nose/nose-hump-incr':.6,'E:bag-incr':.5},(.12,10000,1.,GRY),(.15,1.4,GRY,1.),brow=(.12,.10,.09),cols={'robe':(.15,.022,.035),'cloak':'gold','lea':goldmat('lea')},extra=[('king',('crown',))],skin='tan',age=.7,sc=1.03,seed=419)
    def f(t,i):st(k,0,0,18);rest(k,t*.5);lean(k,3);look(k,2,8-10*t);gest(k,t,'L',50,84,46,12);arm(k,'R',22,4,70,16);say(k,i,{'stern':1.,'cold':.3},.6)
    return f
