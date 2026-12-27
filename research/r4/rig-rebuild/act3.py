"""act3.py scene... [ONE=n] : acted scenes. Several people in one picture, touching, facing and answering each other"""
import numpy as np
import sys,os;sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from actor import *
import actor
BLK,BRN,DBR,GRY,WHT=(.018,.010,.006),(.050,.024,.011),(.030,.016,.008),(.26,.25,.235),(.55,.53,.50)
WB=(.42,.41,.39)
SPEC=dict(
 cain=lambda:Actor('man',{'chin/chin-width-incr':.7,'nose/nose-hump-incr':.6,'E:height2-decr':.2,'forehead/forehead-trans-forward' if 0 else 'head/head-square':.5},(.085,9000,.6,BLK),(.030,1.,BLK),cols={'robe':'rust'},skin='tan',seed=2),
 abel=lambda:Actor('man',{'head/head-oval':.6,'E:scale-incr':.25},(.10,9500,.8,BRN),(.012,.7,BRN),cols={'robe':'cream'},sc=.97,seed=3),
 abraham=lambda:Actor('head',{'nose/nose-hump-incr':.8,'head/head-age-incr':1.,'C:inner-decr':.5,'E:bag-incr':.5},(.045,4500,.5,WHT),(.17,1.3,WHT,.35),brow=WB,cols={'robe':'linen','sc':'rust'},age=1.,seed=4),
 isaac=lambda:Actor('lad',{'E:scale-incr':.4,'head/head-round':.4},(.07,9000,.8,DBR),None,cols={'robe':'cream'},sc=.80,seed=5),
 jacob=lambda:Actor('head',{'nose/nose-hump-incr':.5,'head/head-age-incr':1.,'E:bag-incr':.7},(.045,4500,.5,GRY),(.14,1.2,GRY,.4),brow=GRY,cols={'robe':'grey','sc':'ochre'},age=1.,seed=6),
 joseph=lambda:Actor('man',{'E:scale-incr':.4,'head/head-oval':.6},(.085,9500,.7,DBR),None,cols={'robe':coat()},sc=.95,seed=7),
 josegypt=lambda:Actor('head',{'E:scale-incr':.35,'head/head-oval':.6},None,None,cols={'robe':'white','sc':stripes((.70,.62,.46),(.08,.20,.30),70),'band':goldmat('band'),'lea':goldmat('lea')},seed=7),
 reuben=lambda:Actor('head',{'chin/chin-width-incr':.6},(.045,4500,.5,DBR),(.060,1.1,DBR),cols={'robe':'brown','sc':'linen'},seed=8),
 simeon=lambda:Actor('man',{'nose/nose-hump-incr':.9,'head/head-rectangular':.6},(.06,8000,.5,BLK),(.045,1.1,BLK),cols={'robe':'teal'},skin='tan',seed=9),
 levi=lambda:Actor('head',{'head/head-triangular':.6},(.045,4500,.5,BLK),(.030,1.,BLK),cols={'robe':'ochre','sc':'dark'},skin='tan',sc=.97,seed=10),
 judah=lambda:Actor('man',{'chin/chin-prominent-incr':.7,'C:volume-incr':.4},(.12,9500,.6,BRN),(.050,1.1,BRN),cols={'robe':'green'},sc=1.03,seed=11),
 benjamin=lambda:Actor('lad',{'E:scale-incr':.5,'head/head-round':.5},(.09,9000,.9,BRN),None,cols={'robe':'sky'},sc=.88,seed=12),
 moses=lambda:Actor('head',{'nose/nose-hump-incr':.7,'head/head-age-incr':.7,'head/head-rectangular':.4},(.05,4500,.5,GRY),(.15,1.3,GRY,.45),brow=GRY,cols={'robe':'brown','sc':'cream'},skin='tan',age=.8,sc=1.02,seed=13),
 pharaoh=lambda:Actor('head',{'chin/chin-width-incr':.5,'C:bones-incr':.7,'nose/nose-hump-incr':.3},None,None,cols={'robe':'white','sc':stripes((.62,.42,.10),(.03,.08,.28),85),'band':goldmat('band'),'lea':goldmat('lea')},skin='tan',seed=14),
 ruth=lambda:Actor('lady',{'C:bones-incr':.4,'E:scale-incr':.45,'head/head-oval':.6},(.05,4000,.3,BLK),None,cols={'robe':'ochre','veil':'rust'},seed=15),
 naomi=lambda:Actor('lady',{'head/head-age-incr':1.,'C:inner-decr':.6,'E:bag-incr':.8,'nose/nose-hump-incr':.4},(.05,4000,.3,GRY),None,brow=GRY,cols={'robe':'grey','veil':'dark'},age=1.,sc=.97,seed=16),
 orpah=lambda:Actor('lady',{'head/head-round':.6},(.05,4000,.3,DBR),None,cols={'robe':'olive','veil':'teal'},seed=17),
 boaz=lambda:Actor('head',{'chin/chin-width-incr':.5,'head/head-rectangular':.3},(.045,4500,.5,BRN),(.055,1.1,BRN),cols={'robe':'blue','sc':'cream'},sc=1.03,seed=18),
 elijah=lambda:Actor('cloak',{'nose/nose-hump-incr':.8,'C:inner-decr':.6,'head/head-age-incr':.5},(.23,13000,.9,(.12,.10,.08)),(.15,1.3,(.15,.13,.11),.9),brow=(.10,.08,.06),cols={'robe':'brown','cloak':'dark'},skin='tan',age=.7,sc=1.03,seed=19),
 ahab=lambda:Actor('cloak',{'C:volume-incr':.6,'head/head-fat-incr':.4},(.10,9000,.5,BLK),(.055,1.1,BLK),cols={'robe':'purple','cloak':'red','lea':goldmat('lea')},extra=[('king',('crown',))],seed=20),
 xerxes=lambda:Actor('cloak',{'chin/chin-width-incr':.4,'C:bones-incr':.4},(.13,10000,1.1,BLK),(.085,1.3,BLK,1.),cols={'robe':'gold','cloak':'purple','lea':goldmat('lea')},extra=[('king',('crown',))],sc=1.03,seed=21),
 esther=lambda:Actor('lady',{'C:bones-incr':.6,'E:scale-incr':.6,'mouth/mouth-lowerlip-volume-incr':.5,'mouth/mouth-upperlip-volume-incr':.5,'head/head-oval':.7},(.05,4000,.3,BLK),None,cols={'robe':'wine','veil':'gold','lea':goldmat('lea')},extra=[('king',('crown',))],seed=22),
 haman=lambda:Actor('man',{'nose/nose-hump-incr':1.,'head/head-triangular':.8,'C:inner-decr':.5},(.07,8500,.1,BLK),(.070,1.1,BLK,.2),cols={'robe':'black','lea':goldmat('lea')},seed=23),
 belsh=lambda:Actor('cloak',{'C:volume-incr':.5,'head/head-round':.4},(.12,10000,1.1,BLK),(.075,1.3,BLK,1.1),cols={'robe':'purple','cloak':'teal','lea':goldmat('lea')},extra=[('king',('crown',))],seed=24),
 daniel=lambda:Actor('man',{'head/head-age-incr':1.,'C:inner-decr':.6,'E:bag-incr':.6,'nose/nose-hump-incr':.4},(.12,10000,.35,WHT),(.14,1.3,WHT,.35),brow=WB,cols={'robe':'white'},age=1.,seed=25),
 lord1=lambda:Actor('head',{'C:volume-incr':.7},(.045,4500,.5,BLK),(.05,1.,BLK),cols={'robe':'red','sc':'gold'},seed=26),
 lord2=lambda:Actor('man',{'head/head-round':.7},(.10,9000,1.,DBR),(.04,1.,DBR),cols={'robe':'green'},seed=27),
 lady1=lambda:Actor('lady',{'head/head-oval':.4,'C:bones-incr':.5},(.05,4000,.3,BLK),None,cols={'robe':'teal','veil':'pink'},seed=28),
 son=lambda:Actor('lad',{'C:inner-decr':.7,'E:scale-incr':.3},(.13,10000,.9,BRN),(.012,.7,BRN),cols={'robe':(.17,.13,.095)},sc=.98,seed=29),
 rich=lambda:Actor('man',{'C:inner-decr':.2,'E:scale-incr':.3},(.11,10000,.7,BRN),(.010,.6,BRN),cols={'robe':'wine'},sc=.98,seed=29),
 father=lambda:Actor('head',{'head/head-age-incr':1.,'E:bag-incr':.6,'head/head-round':.3},(.045,4500,.5,WHT),(.12,1.3,WHT,.4),brow=WB,cols={'robe':'blue','sc':'cream'},age=1.,seed=30),
 elder=lambda:Actor('man',{'chin/chin-width-incr':.6,'head/head-square':.4},(.07,9000,.5,DBR),(.035,1.,DBR),cols={'robe':'green'},seed=31),
 jesus=lambda:Actor('cloak',{'head/head-oval':.6,'E:scale-incr':.25,'C:bones-incr':.2},(.23,15000,.22,(.040,.019,.009)),(.030,.95,(.030,.015,.008)),cols={'robe':'white','cloak':'red'},sc=1.02,seed=32),
 peter=lambda:Actor('man',{'chin/chin-width-incr':.6,'head/head-square':.5,'C:volume-incr':.3},(.055,9000,1.1,GRY),(.045,1.2,GRY,1.),brow=(.12,.11,.10),cols={'robe':'blue'},age=.6,sc=1.03,seed=33),
 john=lambda:Actor('man',{'E:scale-incr':.45,'head/head-oval':.7},(.17,11000,.5,BRN),None,cols={'robe':'green'},sc=.97,seed=34),
 d1=lambda:Actor('head',{'nose/nose-hump-incr':.6},(.045,4500,.5,DBR),(.05,1.,DBR),cols={'robe':'rust','sc':'linen'},seed=35),
 d2=lambda:Actor('man',{'head/head-triangular':.5},(.10,9000,.7,BLK),(.035,1.,BLK),cols={'robe':'ochre'},skin='tan',seed=36),
 d3=lambda:Actor('man',{'head/head-rectangular':.6,'nose/nose-hump-incr':.5},(.05,8500,.6,BRN),(.06,1.1,BRN),cols={'robe':'grey'},seed=37),
 d4=lambda:Actor('head',{'C:volume-incr':.5},(.045,4500,.5,BLK),(.03,1.,BLK),cols={'robe':'olive','sc':'rust'},skin='tan',seed=38),
 d5=lambda:Actor('man',{'C:inner-decr':.6},(.14,10000,.5,DBR),(.045,1.,DBR),cols={'robe':'teal'},seed=39),
 judas=lambda:Actor('man',{'nose/nose-hump-incr':.9,'C:inner-decr':.6},(.11,9500,.3,BLK),(.04,1.,BLK),cols={'robe':'dark'},skin='tan',seed=40),
 mary=lambda:Actor('lady',{'head/head-oval':.6,'E:scale-incr':.3},(.05,4000,.3,DBR),None,cols={'robe':'cream','veil':'blue'},seed=41),
 baal1=lambda:Actor('man',{'nose/nose-hump-incr':.7},(.20,11000,1.,BLK),(.08,1.2,BLK,1.),cols={'robe':'red'},skin='tan',seed=42),
 baal2=lambda:Actor('man',{'C:inner-decr':.7},(.16,10000,1.1,DBR),(.06,1.1,DBR,1.),cols={'robe':(.45,.16,.03)},seed=43),
 baal3=lambda:Actor('lad',{'head/head-square':.6},(.18,10000,1.,BLK),(.05,1.,BLK,1.),cols={'robe':'wine'},skin='dark',seed=44))
PI2=2*math.pi;sn=lambda x:math.sin(PI2*x);sm=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)));MO=[0,.55,.2,.7,.1,.45,0,.6,.35,.1,.5,.15]
def st(a,x,y,yaw,dz=0):a.zero();a.at(x,y,yaw,dz);a.P=(x,y,yaw)
def arm(a,q,f=0,o=0,e=14,tw=0,w=0):
    """f forward, o out to the side, e elbow bend, tw hand across the body"""
    z=1 if q=='L' else -1;e-=30;a.R('clavicle.'+q,'Y',7*z);a.R('upperarm01.'+q,'Y',(12-o)*z);a.R('upperarm01.'+q,'X',-f)
    if tw:a.R('upperarm01.'+q,'Z',-tw*z*.4)
    a.R('lowerarm01.'+q,'X',-e)
    if tw:a.R('lowerarm01.'+q,'Z',-tw*z)
    if w:a.R('wrist.'+q,'X',-w)
def rest(a,t=0,ph=0,k=1):
    a.R('spine03','X',.8*sn(t+ph)*k);a.R('spine03','Z',1.2*sn(t+ph+.2)*k);a.R('head','X',1.2*sn(t+ph+.35)*k)
def chest(a,q,k=0,tw=42):arm(a,q,17+5*k,-2,94,tw-4)
def look(a,nod=0,turn=0,tilt=0):
    a.R('neck01','Z',turn*.4);a.R('neck01','X',nod*.35);a.R('head','X',nod*.65);a.R('head','Z',turn*.6);a.R('head','Y',tilt)
def lean(a,x,z=0):a.R('spine05','X',x*.4);a.R('spine03','X',x*.6);a.R('spine03','Z',z)
def drop(a,ks=('lowerleg01.L','lowerleg01.R','foot.L','foot.R'),h=.07):
    bpy.context.view_layer.update();k=min((a.r.pose.bones[b].head).z for b in ks);return h-k
def kneel(a,t=1.,sitb=0):
    for q in 'LR':a.R('upperleg01.'+q,'X',-12*t-34*math.sin(t*math.pi)-46*sitb);a.R('lowerleg01.'+q,'X',100*t+30*math.sin(t*math.pi)+46*sitb);a.R('foot.'+q,'X',46*t)
    d=(a.F0-a.feet())*(1-t)+drop(a)*t;a.at(*a.P,d)
def sit(a,t=1.,h=.46):
    for q,z in(('L',1),('R',-1)):a.R('upperleg01.'+q,'X',-82*t);a.R('upperleg01.'+q,'Z',5*z*t);a.R('lowerleg01.'+q,'X',80*t);a.R('foot.'+q,'X',2*t)
    a.at(*a.P,(h-.92)*t)
def floor(a,h=.12,lift=0):
    """sitting on the ground at a low table, legs folded away"""
    for q,z in(('L',1),('R',-1)):a.R('upperleg01.'+q,'X',-128+10*(q=='R'));a.R('upperleg01.'+q,'Z',4*z);a.R('lowerleg01.'+q,'X',116-8*(q=='R'));a.R('foot.'+q,'X',14)
    a.at(*a.P,h-.92+lift)
def walkp(a,ph,A=20,K=38,le=3,ar=13,hold=()):
    s,c=math.sin(ph),math.cos(ph);a.R('spine03','Z',5*s);a.R('spine03','X',le);a.R('upperleg01.L','X',-A*s-3);a.R('lowerleg01.L','X',6+K*max(0,c));a.R('upperleg01.R','X',A*s-3);a.R('lowerleg01.R','X',6+K*max(0,-c));a.R('foot.L','X',-8*s);a.R('foot.R','X',8*s)
    for q,z in(('L',1),('R',-1)):
        if q not in hold:a.R('upperarm01.'+q,'Y',17*z);a.R('upperarm01.'+q,'X',ar*s*z);a.R('lowerarm01.'+q,'X',-14-.5*ar*(1+s*z))
    a.at(*a.P,a.F0-a.feet())
def say(a,i,f='talk',k=.62,**m):a.face(f,MO[i%12]*k,1. if i==4 else 0,m or {})
def quiet(a,i,f='calm',ph=0,**m):a.face(f,0,1. if (i+ph)%6==2 else 0,m or {})
# ---- things
def rod(p,q,r,m,r2=None,n=10):V,F=tube([Vector(p).lerp(Vector(q),i/6) for i in range(7)],[r+((r2 if r2 is not None else r)-r)*i/6 for i in range(7)],n);return obj('rd',V,F,m)
def lathe(c,P,m,seg=28):
    V=[];F=[]
    for r,z in P:
        for k in range(seg):a=k/seg*PI2;V.append(Vector(c)+Vector((r*math.cos(a),r*math.sin(a),z)))
    for i in range(len(P)-1):
        for k in range(seg):F.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    o=obj('lt',V,F,m);x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=1;return o
def boxm(c,d,m,bev=.012,rz=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Rotation(rz,4,'Z')@Matrix.Diagonal((*d,1)));me=bpy.data.meshes.new('bx');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('bx',me);bpy.context.collection.objects.link(o);me.materials.append(m);o.location=c;x=o.modifiers.new('v','BEVEL');x.width=bev;x.segments=2;return o
MM={}
def M(n,c=None,r=.9):
    if n not in MM or MM[n].name not in bpy.data.materials:MM[n]=goldmat() if n=='gold' else mat(n,c,r,tuple(v*.55 for v in c),.5,30)
    return MM[n]
WOOD=lambda:M('wood',(.20,.115,.055));STONE=lambda:M('rock',(.42,.35,.27));CLAY=lambda:M('pot',(.42,.19,.09))
def cup(at,s=1.,m=None):return lathe(at,[(.001,0),(.034*s,.002*s),(.030*s,.012*s),(.009*s,.022*s),(.009*s,.060*s),(.030*s,.080*s),(.040*s,.110*s),(.043*s,.145*s),(.038*s,.143*s),(.030*s,.095*s),(.001,.085*s)],m or M('gold'))
def jar(at,s=1.):return lathe(at,[(.001,0),(.07*s,.0),(.13*s,.10*s),(.155*s,.24*s),(.13*s,.36*s),(.065*s,.44*s),(.055*s,.49*s),(.075*s,.52*s),(.055*s,.515*s),(.045*s,.45*s)],CLAY())
def bread(at,s=1.):o=ell('br',at,(.085*s,.075*s,.028*s),M('loaf',(.52,.31,.13)),None,4);return o
def fieldstone(at,r,rng,m):
    """a found stone: worn flat on a few sides, rough all over, no two alike"""
    from mathutils import noise as mn
    o=ell('stn',at,r,m,Matrix.Rotation(rng.uniform(0,6.28),4,'Z')@Matrix.Rotation(rng.uniform(-.18,.18),4,'X'),4);me=o.data;n=len(me.vertices);P=np.empty(n*3,np.float32);me.vertices.foreach_get('co',P);P=P.reshape(-1,3);c=P.mean(0);d=P-c;S=np.abs(d).max(0);u=d/S;L0=np.linalg.norm(u,axis=1,keepdims=True)
    for k in range(9):
        v=np.array([rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1)*1.3]);v/=np.linalg.norm(v);h=rng.uniform(.60,.88);e=u@v;u=u-np.maximum(e-h,0)[:,None]*v*.93
    q=Vector((rng.uniform(0,99),rng.uniform(0,99),0));f=np.array([mn.fractal(Vector(x)*2.1+q,1.,2.,5) for x in u]);g=np.array([mn.noise(Vector(x)*9+q) for x in u]);u=u*(1+.085*f+.016*g)[:,None]*1.10;me.vertices.foreach_set('co',(c+u*S).astype(np.float32).ravel());me.update();return o
def altar(x,y,h=.72,w=.62,seed=2,wood_=True):
    rg=random.Random(seed);L=[];SH=[M('rk%d'%k,c) for k,c in enumerate(((.235,.185,.130),(.180,.142,.102),(.290,.232,.165),(.160,.138,.112)))]
    for z in range(int(h/.15)):
        a=rg.uniform(0,1.);end=a+PI2;R=1-.035*z
        while a<end-.22:
            t=min(rg.uniform(.42,.86),end-a);a+=t/2;L.append(fieldstone((x+w*.43*R*math.cos(a)*(1+.07*rg.uniform(-1,1)),y+w*.37*R*math.sin(a),.078+z*.145+rg.uniform(-.008,.008)),(.30*t*rg.uniform(.92,1.12),.12,.086*rg.uniform(.92,1.12)),rg,SH[rg.randrange(4)]));o=L[-1];q=Vector((x+w*.43*R*math.cos(a),y+w*.37*R*math.sin(a),0));a+=t/2
        L.append(ell('stn',(x,y,.08+z*.145),(w*.36,w*.30,.085),M('core',(.10,.085,.07)),None,3))
        for k in range(5):
            b=rg.uniform(0,PI2);L.append(fieldstone((x+w*.47*R*math.cos(b),y+w*.41*R*math.sin(b),.015+z*.145),(.034*rg.uniform(.7,1.3),.034,.026),rg,SH[rg.randrange(4)]))
    h=.08+(int(h/.15)-1)*.145+.062
    if wood_:
        for k in range(7):a=rg.uniform(-.5,.5);L.append(rod((x-.30+rg.uniform(-.05,.05),y-.18+k*.06,h+.05+.05*(k%2)),(x+.30,y-.18+k*.06+a*.12,h+.05+.05*((k+1)%2)),.026,WOOD()))
    return L
def table(x,y,w,d,h,cloth_=None):
    m=cloth_ or M('linenc',HUES['cream']);boxm((x,y,h-.02),(w,d,.05),WOOD());n=60;V=[];F=[]
    for i in range(n+1):
        for j,(yy,zz) in enumerate(((d/2+.012,h-.26),(d/2+.012,h+.008),(-d/2-.012,h+.008),(-d/2-.014,h-.14),(-d/2-.02,h-.30))):V.append(Vector((x-w/2-.02+(w+.04)*i/n,y+yy-(.012*math.sin(i*1.1)+.008*math.sin(i*.37)) *(j>2)*(j-2),zz)))
    for i in range(n):
        for j in range(4):F.append((i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1))
    obj('clth',V,F,m)
    for sx in(-1,1):
        for sy in(-1,1):boxm((x+sx*(w/2-.08),y+sy*(d/2-.07),h/2-.02),(.06,.06,h-.04),WOOD())
def throne(x,y):
    g=M('gold');r=M('cu',(.30,.03,.04));boxm((x,y+.05,.23),(.74,.70,.46),g,.02);boxm((x,y+.02,.49),(.60,.60,.06),r,.03);boxm((x,y+.42,.95),(.80,.09,1.35),g,.03);boxm((x,y+.368,.95),(.58,.03,1.05),r,.02)
    for s_ in(-1,1):boxm((x+s_*.38,y+.05,.66),(.09,.66,.10),g,.02);boxm((x+s_*.38,y-.26,.36),(.09,.09,.70),g,.02);ell('kn',(x+s_*.38,y+.42,1.68),(.065,)*3,g)
    for i in range(9):a=(i-4)/4*.9;rod((x+.10*math.sin(a),y+.42,1.60),(x+.44*math.sin(a),y+.42,1.60+.36*math.cos(a)),.014,g,.004)
def hold(o,a,q='R',off=(0,0,0),rot_=None):
    """put a thing in a hand; it goes where the hand goes"""
    h=a.hand(q);o.matrix_world=Matrix.Translation(h+Vector(off))@(rot_ or Matrix.Identity(4));return o
HEB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def bake(names,draft):
    import scenes3 as S3,time
    from PIL import Image
    for nm in names:
        n,way,fps,close,(cx,cz,w,h),fn=S3.Z[nm];O=('/home/claude/rv/dr3/' if draft else '/home/claude/rv/fr6/' if getattr(sys.modules.get('act3'),'HQ',False) else '/home/claude/rv/fr3/');os.makedirs(O,exist_ok=True);todo=[i for i in (([0,n-1] if way!='O' else [0,n//2,n-1]) if draft else range(n)) if draft or not os.path.exists(f'{O}{nm}_{i:02d}_n.png')]
        if not todo:continue
        lk=f'{O}{nm}.lock'
        if not draft:
            try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
            except FileExistsError:continue
        if nm=='abelgift':import sheep
        t0=time.time();s=reset();s.render.threads_mode='FIXED';s.render.threads=1 if os.environ.get('W') else 2;MM.clear();hum._ST.clear() if hasattr(hum,'_ST') else 0;random.seed(5)
        HQ_=globals().get('HQ') or getattr(sys.modules.get('act3'),'HQ',False);k=math.sqrt((160e3 if draft else (820e3 if close else 640e3) if HQ_ else 380e3)/(w*h));W=int(w*k/8+.5)*8;H=int(h*k/8+.5)*8
        pose=fn();size=max(w,h);camera(cx,cz,size,64);R_=s.render;R_.resolution_x,R_.resolution_y=W,H;light();s['rvres']=1
        for m in bpy.data.materials:
            if m.users and m.name!='LM':real(m,2.,True)
        hum.stage(2.,0,0);C=s.cycles;C.use_adaptive_sampling=True;C.adaptive_threshold=.06;C.denoiser='OPENIMAGEDENOISE';C.denoising_quality='BALANCED';C.denoising_prefilter='FAST';C.max_bounces=3;C.diffuse_bounces=1;C.glossy_bounces=2;C.transmission_bounces=1;C.transparent_max_bounces=6;R_.use_persistent_data=True;R_.hair_type='STRIP' if hasattr(R_,'hair_type') else 0
        I=R_.image_settings;I.file_format='PNG';I.color_mode='RGBA';I.color_depth='8';I.compression=10;s.view_settings.view_transform='Standard';s.view_settings.look='None';vl=bpy.context.view_layer;bg=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND');src=bg.inputs[1].links[0].from_socket;ST_=hum._ST
        if HQ_:
            # filmed under real lights: a soft warm key from the left, a cool edge from behind right, a little sky
            for o in list(bpy.data.objects):
                if o.type=='LIGHT':o.hide_render=True
            def sun(d,e,ang,col):
                l=bpy.data.lights.new('B','SUN');l.energy=e;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new('B',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
            sun((-.72,-1.1,.72),2.35,16,(1,.94,.86));sun((.9,-1.1,.25),.50,40,(.96,.97,1));sun((.95,1.0,.75),3.4,5,(.93,.97,1));sun((-.55,1.0,.9),1.5,5,(1,.97,.93))
            if bg.inputs[1].links:s.world.node_tree.links.remove(bg.inputs[1].links[0])
            for l in list(bg.inputs[0].links):s.world.node_tree.links.remove(l)
            bg.inputs[0].default_value=(.80,.88,1.,1);bg.inputs[1].default_value=.24;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.62
            C.max_bounces=5;C.diffuse_bounces=2;C.transmission_bounces=3;C.adaptive_threshold=.08
            for i in todo:
                t1=time.time();pose(i/n if way=='L' else i/(n-1),i);bpy.context.view_layer.update();C.use_denoising=True;C.samples=8 if draft else 13;R_.resolution_percentage=100;R_.filepath=f'{O}{nm}_{i:02d}{"" if draft else "_n"}.png';bpy.ops.render.render(write_still=True);print('B',nm,i,round(time.time()-t1,1),flush=True)
            if not draft:os.remove(lk)
            print('DONE',nm,W,H,round(time.time()-t0,1),flush=True);continue
        for i in todo:
            t1=time.time();pose(i/n if way=='L' else i/(n-1),i);bpy.context.view_layer.update()
            for o in ST_['l']:o.hide_render=True
            if not bg.inputs[1].links:s.world.node_tree.links.new(src,bg.inputs[1])
            C.use_denoising=True;C.samples=6 if draft else 16 if HQ_ else 9;R_.resolution_percentage=100;R_.filepath=f'{O}{nm}_{i:02d}.png';bpy.ops.render.render(write_still=True);t2=time.time()
            if draft:print('D',nm,i,round(t2-t1,1),flush=True);continue
            s.world.node_tree.links.remove(bg.inputs[1].links[0]);bg.inputs[1].default_value=0
            for o in ST_['l']:o.hide_render=False
            vl.material_override=ST_['m'];C.samples=9;R_.resolution_percentage=50;R_.filepath=f'{O}{nm}_{i:02d}_n.png';bpy.ops.render.render(write_still=True);vl.material_override=None
            for m in ():pass
            print('F',nm,i,round(t2-t1,1),round(time.time()-t2,1),flush=True)
        if not draft:os.remove(lk)
        print('DONE',nm,W,H,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    sys.modules['act3']=sys.modules['__main__'];a=sys.argv[1:];d='-d' in a;a=[x for x in a if x[0]!='-'];import scenes3
    bake(a or list(scenes3.Z),d)
