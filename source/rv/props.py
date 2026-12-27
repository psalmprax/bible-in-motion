import sys;sys.path.insert(0,'.');from hum import *
which=sys.argv[1];s=reset();random.seed(11);R=random
def rock(o,amp,scale,seed=0,typ='VORONOI'):
    t=bpy.data.textures.new('t%d'%seed,typ);t.noise_scale=scale
    if typ=='CLOUDS':t.noise_depth=5
    x=o.modifiers.new('d','DISPLACE');x.texture=t;x.strength=amp;x.mid_level=.4;return o
def box(c,d,m,bev=.03):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation(Vector(c))@Matrix.Diagonal((*d,1)));me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('box',me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if bev:x=o.modifiers.new('v','BEVEL');x.width=bev;x.segments=2
    return o
def cut(o,c):
    x=o.modifiers.new('k','BOOLEAN');x.operation='DIFFERENCE';x.object=c;x.solver='EXACT';c.hide_render=True;c.hide_viewport=True
def arch(c,w,h,depth,m):
    V=[];F=[];n=14;P=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(math.pi*i/n),h-w/2+w/2*math.sin(math.pi*i/n)) for i in range(n+1)]
    for y in(-depth/2,depth/2):V+=[Vector((c[0]+x,c[1]+y,c[2]+z)) for x,z in P]
    k=len(P);F=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)];return obj('arch',V,F,m,False)
def glow(col,st):
    m=bpy.data.materials.new('g');m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=st;b.inputs['Base Color'].default_value=(*col,1);return m
light()
if which=='tree':
    bark=mat('bark',(.20,.13,.085),.95,(.07,.045,.03),1,14);tips=[]
    def grow(p,d,r,l,k):
        P=[p.copy()];Q=[r];q=p.copy()
        for i in range(6):
            d=(d+Vector((R.gauss(0,.16),R.gauss(0,.16),R.gauss(.05,.12)))).normalized();q=q+d*l/6;P.append(q.copy());Q.append(r*(1-.075*(i+1)))
        V,F=tube(P,Q,14 if k<2 else 7);obj('limb',V,F,bark)
        if k>=2:tips.extend(P[2:])
        if k<4:
            for i in range(3 if k<3 else 2):
                e=(d+Vector((R.gauss(0,.75),R.gauss(0,.6),R.gauss(.12,.35)))).normalized();grow(P[R.choice((4,5,6))],e,Q[-1]*.72,l*(.72 if k else .8),k+1)
    for a in((-.10,0,.6),(.10,.03,.75),(.0,-.05,.7)):
        d=Vector((a[0]*4,a[1]*3,1)).normalized();grow(Vector((a[0]*.7,a[1],0)),d,.17,1.0,0)
    for i in range(7):
        a=i/7*6.28;V,F=tube([Vector((.1*math.cos(a),.1*math.sin(a),.35)),Vector((.22*math.cos(a),.2*math.sin(a),.1)),Vector((.42*math.cos(a+.2),.35*math.sin(a+.2),-.03))],[.12,.10,.05],10);obj('root',V,F,bark)
    L=[mat('leaf%d'%i,c,.6,c2,0,9) for i,(c,c2) in enumerate((((.13,.17,.06),(.08,.12,.04)),((.20,.24,.10),(.13,.17,.06)),((.34,.38,.20),(.22,.27,.12))))]
    for q,m in enumerate(L):
        V=[];F=[]
        for i in range(17000):
            p=R.choice(tips)+Vector((R.gauss(0,.13),R.gauss(0,.13),R.gauss(0,.11)));d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(-.1,.8))).normalized();u=d.cross(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))).normalized();l=R.uniform(.045,.085);w=.0105;n=len(V);V+=[p,p+d*l*.5+u*w,p+d*l,p+d*l*.5-u*w];F.append((n,n+1,n+2,n+3))
        obj('leaves',V,F,m,False)
    zz=[p.z for p in tips];xx=[p.x for p in tips];h=max(zz)+.15;print('tree',h,min(xx),max(xx));z=max(h,max(xx)-min(xx)+.35)*1.02;camera((min(xx)+max(xx))/2,z/2-.03,z)
if which=='cave':
    m=mat('rock',(.42,.34,.26),.95,(.20,.155,.12),1,5);bl=[ell('r',(x,y,z),(a,b,c),m,None,3) for x,y,z,a,b,c in((0,.6,.3,1.75,1.1,1.25),(-.9,.5,.15,1.0,.9,.9),(1.0,.5,.1,1.05,.9,.95),(.25,.7,.9,.95,.8,.95),(-.45,.6,.8,.75,.7,.75),(-1.55,.5,-.1,.7,.7,.6),(1.65,.5,-.1,.7,.7,.62))]
    o=fuse(bl,.030,m,3)
    for i,(am,sc) in enumerate(((-.42,.80),(-.20,.34),(-.07,.13))):
        rock(o,am,sc,1+i);t=o.modifiers[-1].texture;t.weight_1=-1;t.weight_2=1;t.noise_intensity=1.1;t.distance_metric='DISTANCE_SQUARED';o.modifiers[-1].mid_level=.3
    rock(o,.05,.07,9,'CLOUDS');apply(o)
    c=ell('hole',(0,-.55,.12),(.52,1.75,1.12),m,None,5);rock(c,.22,.4,4,'CLOUDS');apply(c);cut(o,c);dk=mat('dark',(.012,.009,.007));box((0,.62,.3),(1.2,.05,1.9),dk,0)
    for i in range(26):
        x=R.choice((-1,1))*R.uniform(.5,1.9);q=R.uniform(.05,.2);p=ell('st',(x,-.55-R.random()*.45,q*.3),(q*1.3,q,q*.8),m,Matrix.Rotation(R.random()*3,4,'Z'),3);rock(p,q*.6,q*.9,20+i)
    camera(0,2.42,4.9)
if which=='house':
    st=mat('stone',(.62,.50,.35),.95,(.44,.34,.23),.8,7);pl=mat('plas',(.74,.63,.47),.95,(.60,.49,.35),.5,5);wd=mat('wd',(.20,.115,.06),.8,(.10,.055,.03),.6,20);g=glow((1,.60,.24),1.0);dkw=[]
    def block(c,d,m):o=box(c,d,m,.05);x=o.modifiers.new('sub','SUBSURF');x.subdivision_type='SIMPLE';x.levels=x.render_levels=5;rock(o,.05,.22,int(c[0]*10)+30,'CLOUDS');return o
    A=block((-.55,0,.8),(1.7,1.4,1.6),pl);B=block((.95,.12,.62),(1.35,1.2,1.24),st);C_=block((-.2,.25,2.05),(1.15,.9,1.0),pl)
    for c,d in(((-.55,0,1.64),(1.84,1.54,.14)),((.95,.12,1.28),(1.46,1.32,.12)),((-.2,.25,2.59),(1.28,1.04,.12))):block(c,d,st)
    for bx,(x,z,w,h) in((A,(-.35,0,.52,1.05)),(A,(-1.02,.78,.26,.42)),(B,(.72,.55,.26,.40)),(B,(1.24,.55,.26,.40)),(C_,(-.42,1.86,.22,.38)),(C_,(.04,1.86,.22,.38))):
        fy=-.7 if bx is A else (-.48 if bx is B else -.20);c=arch((x,fy,z),w,h,.5,st);cut(bx,c);y=fy+.20;box((x,y,z+h/2),(w*1.1,.02,h*1.1),g,0)
        if z<.1:arch((x+.0,y-.03,z),.001,.3,.01,wd)
    for i in range(5):V,F=tube([Vector((-1.36+i*.4,-.95,1.52)),Vector((-1.36+i*.4,.6,1.52))],[.035,.035],10);obj('beam',V,F,wd)
    for i in range(6):box((.98,-.62-i*.17,1.02-i*.0),(0.0001,.0001,.0001),wd,0)
    for i in range(4):box((-.35,-.86-i*.17,.17-i*.045),(.9-i*.02,.2,.09),st,.02)
    lf=mat('cyp',(.055,.10,.045),.9,(.03,.055,.025),0,20)
    for x,y,h in((-1.72,.1,2.5),(-2.02,.35,1.9),(1.92,.3,2.7)):
        V=[];F=[]
        for i in range(9000):
            t=R.random()**.8;a=R.random()*6.28;q=.24*math.sin(math.pi*min(1,t*.9+.12))**.8*(R.random()**.35);p=Vector((x+q*math.cos(a),y+q*math.sin(a),t*h));d=Vector((math.cos(a)*.35+R.gauss(0,.25),math.sin(a)*.35+R.gauss(0,.25),1)).normalized();u=d.cross(Vector((R.gauss(0,1),R.gauss(0,1),.1))).normalized();n=len(V);V+=[p,p+d*.05+u*.014,p+d*.12,p+d*.05-u*.014];F.append((n,n+1,n+2,n+3))
        obj('cy',V,F,lf,False)
    pot=mat('pot',(.42,.19,.09),.8,(.30,.12,.06),.3,20)
    for x,y,k in((.12,-.85,1),(.34,-.78,.75)):
        P=[(0,.10),(.12,.14),(.28,.17),(.40,.12),(.46,.075),(.50,.10)];V,F=tube([Vector((x,y,z*k)) for z,_ in P],[q*k for _,q in P],24);obj('jar',V,F,pot)
    camera(-.05,1.93,4.25)
if which=='table':
    lin=mat('linen',(.86,.80,.70),.95,(.74,.67,.55),.3,60);wd=mat('wd',(.17,.09,.045),.7,(.09,.045,.02),.5,16);pot=mat('pot',(.46,.21,.10),.75,(.33,.14,.07),.3,18);br=mat('bread',(.52,.27,.10),.8,(.33,.14,.045),.6,14);gd=mat('gold',(.80,.52,.16),.28);next(x for x in gd.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Metallic'].default_value=.85;wine=mat('wine',(.09,.006,.012),.08);gr=mat('grape',(.07,.02,.09),.3)
    t=box((0,0,.70),(1.62,.72,.06),wd)
    for x in(-.7,.7):
        for y in(-.27,.27):V,F=tube([Vector((x,y,0)),Vector((x,y,.7))],[.045,.055],12);obj('leg',V,F,wd)
    apply(t);collide(t,.006);c=sheet(1.98,1.12,.021,(0,0,.745),lin);cloth(c,50,mass=.25,bend=.12,stiff=10);finish(c,1,.006);top=.752
    def lathe(x,y,P,m,seg=36):V,F=tube([Vector((x,y,top+z)) for z,_ in P],[q for _,q in P],seg);o=obj('l',V,F,m);k=o.modifiers.new('s','SUBSURF');k.levels=k.render_levels=1;return o
    lathe(-.50,.05,[(0,.06),(.02,.075),(.10,.115),(.20,.12),(.29,.08),(.35,.045),(.40,.045),(.44,.065),(.445,.05)],pot);V,F=tube([Vector((-.44+.0,.05,top+.37)),Vector((-.33,.05,top+.36)),Vector((-.32,.05,top+.26)),Vector((-.39,.05,top+.18))],[.014]*4,10);obj('h',V,F,pot)
    lathe(.40,-.02,[(0,.075),(.012,.07),(.03,.022),(.10,.018),(.13,.05),(.17,.085),(.24,.10),(.27,.102)],gd);lathe(.40,-.02,[(.262,.001),(.274,.098),(.276,.097),(.277,.001)],wine)
    for a in(-2.3,-1.2,-.5):
        P=[Vector((.40+math.cos(a)*q,-.02+math.sin(a)*q,top+z)) for q,z in((.098,.278),(.108,.255),(.098,.19),(.072,.13),(.05,.09))];V,F=tube(P,[.008,.010,.008,.007,.010],8);obj('run',V,F,wine)
    for x,y,z,q in((-.16,.08,.045,.11),(.06,.10,.045,.115),(-.05,-.08,.045,.12),(-.05,.03,.125,.11)):o=ell('br',(x,y,top+z),(q*1.15,q,.055),br,Matrix.Rotation(q*20,4,'Z'),4);rock(o,.018,.07,int(q*1000),'CLOUDS')
    for i in range(34):ell('g',(.64+R.gauss(0,.045),-.05+R.gauss(0,.045),top+.025+abs(R.gauss(0,.028))),(.021,)*3,gr,None,2)
    lathe(.22,-.18,[(0,.04),(.012,.055),(.035,.05),(.045,.03)],pot);ell('fl',(.22,-.21,top+.10),(.014,.014,.045),glow((1,.62,.2),9),None,3)
    camera(0,.66,1.95)
if which=='fish':
    # a great deep-sea fish: long body, dark back fading to a pale belly, gill slits, rayed fins
    sk=mat('sk',(.05,.105,.135),.38);N=sk.node_tree;n_=N.nodes;b=next(x for x in n_ if x.type=='BSDF_PRINCIPLED');g=n_.new('ShaderNodeNewGeometry');sx=n_.new('ShaderNodeSeparateXYZ');N.links.new(g.outputs['Normal'],sx.inputs[0]);tc=n_.new('ShaderNodeTexCoord');nz=n_.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=5;nz.inputs['Detail'].default_value=7;N.links.new(tc.outputs['Object'],nz.inputs['Vector']);ad=n_.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.55;N.links.new(nz.outputs[0],ad.inputs[0]);N.links.new(sx.outputs[2],ad.inputs[2]);rp=n_.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=0;e[0].color=(.60,.62,.56,1);e[1].position=1;e[1].color=(.028,.065,.09,1)
    for p,c in((.12,(.52,.56,.52,1)),(.30,(.17,.27,.30,1)),(.62,(.06,.13,.165,1))):q=e.new(p);q.color=c
    N.links.new(ad.outputs[0],rp.inputs[0]);N.links.new(rp.outputs[0],b.inputs['Base Color']);bp=n_.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.02;n2=n_.new('ShaderNodeTexVoronoi');n2.inputs['Scale'].default_value=26;N.links.new(tc.outputs['Object'],n2.inputs['Vector']);N.links.new(n2.outputs[0],bp.inputs['Height']);N.links.new(bp.outputs[0],b.inputs['Normal'])
    fn=mat('fn',(.045,.095,.12),.5,(.02,.045,.06),.3,14);n=60;S=48;V=[];F=[]
    def prof(t):
        r=.43*(math.sin(math.pi*min(1,(t*.93+.035))**.60))**.80 if t<.999 else .05
        return max(.045,r*(1-.55*max(0,(t-.45)/.55)**1.5))
    for i in range(n):
        t=i/(n-1);x=-1.55+2.75*t;q=prof(t)*(min(1,t/.03)**.5*.6+.4 if t<.03 else 1);cz=.05*math.sin(t*3.3)
        for k in range(S):
            a=k/S*2*math.pi;ca,sa=math.cos(a),math.sin(a);yy=q*.74*ca;zz=q*sa*(1.0 if sa>0 else .96);V.append(Vector((x+(.10*sa if t<.08 else 0)*(1-t/.08 if t<.08 else 0),yy,cz+zz)))
    for i in range(n-1):
        for k in range(S):F.append((i*S+k,(i+1)*S+k,(i+1)*S+(k+1)%S,i*S+(k+1)%S))
    F+=[tuple(range(S)),tuple((n-1)*S+k for k in range(S))[::-1]];o=obj('fish',V,F,sk);x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=1;apply(o);T=BVHTree.FromPolygons([v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
    def hit(x,z):
        q=T.ray_cast(Vector((x,-3,z)),Vector((0,1,0)));return q[0]
    def fin(root,tip,y0,y1,m,curl=.0):
        """a fan of rays between a root edge and a tip edge"""
        A=[Vector(p) for p in root];B=[Vector(p) for p in tip];nu,nv=40,16;V=[];F=[]
        def ed(P,u):
            f=u*(len(P)-1);i=min(int(f),len(P)-2);w=f-i;p0=P[max(0,i-1)];p1=P[i];p2=P[i+1];p3=P[min(len(P)-1,i+2)];return .5*((2*p1)+(p2-p0)*w+(2*p0-5*p1+4*p2-p3)*w*w+(3*p1-p0-3*p2+p3)*w**3)
        for i in range(nu+1):
            for j in range(nv+1):
                u,v=i/nu,j/nv;p=ed(A,u).lerp(ed(B,u),v);V.append(Vector((p.x,y0+(y1-y0)*v+.012*math.sin(u*nu*math.pi/2)*min(1,v*3)+curl*v*v,p.y)))
        for i in range(nu):
            for j in range(nv):F.append((i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1))
        o=obj('fin',V,F,m);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.016;x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=1
    fin([(1.05,.12),(1.12,.04),(1.05,-.06)],[(1.78,.66),(1.62,.30),(1.50,.02),(1.60,-.26),(1.72,-.56)],0,0,fn)
    fin([(-.45,.34),(.0,.36),(.45,.22)],[(-.16,.66),(.22,.74),(.40,.60),(.68,.42)],0,0,fn);fin([(.52,-.14),(.84,-.06)],[(.74,-.42),(.98,-.28)],0,0,fn);fin([(.60,.17),(.86,.09)],[(.82,.36),(1.02,.25)],0,0,fn)
    fin([(-.66,-.10),(-.56,-.20),(-.50,-.28)],[(-.02,-.24),(-.06,-.46),(-.20,-.66),(-.40,-.72)],-.33,-.60,fn,-.05)
    dk=mat('mo',(.012,.02,.028),.7);P=[p for p in(hit(-1.50+.50*i/17,-.085+.035*math.sin(i/17*3)-.05*i/17) for i in range(18)) if p];V,F=tube([p+Vector((0,-.001,0)) for p in P],[.010]*len(P),8);obj('mouth',V,F,dk)
    for k in range(4):
        P=[p for p in(hit(-.80+k*.075+.05*math.cos(i/11*3-1.5),-.20+.34*i/11) for i in range(12)) if p];V,F=tube([p+Vector((0,-.001,0)) for p in P],[.004+.006*math.sin(math.pi*i/(len(P)-1)) for i in range(len(P))],7);obj('gill',V,F,dk)
    q=hit(-1.17,.07);ir=mat('ir',(.42,.27,.06),.15);pu=mat('pu',(.001,.001,.001),.03);ell('e0',q+Vector((0,.022,0)),(.066,.034,.060),dk,None,4);ell('e1',q+Vector((0,.006,0)),(.050,.030,.048),ir,None,4);ell('e2',q+Vector((0,-.012,0)),(.027,.016,.028),pu,None,4);ell('e3',q+Vector((-.012,-.026,.014)),(.007,.005,.007),glow((1,1,1),2),None,3)
    camera(.10,.0,3.5)
if which=='boat':
    wd=mat('wd',(.27,.155,.08),.85,(.13,.07,.035),.8,10);wd2=mat('wd2',(.36,.22,.12),.85,(.20,.11,.055),.6,12);sail=mat('sail',(.80,.70,.52),.95,(.66,.55,.38),.4,18);rope=mat('rope',(.18,.12,.07),.9)
    n=36;m=9;V=[];F=[];rails=[[],[]]
    for i in range(n):
        t=i/(n-1)*2-1;x=t*1.75;w=.56*(1-abs(t)**2.6)+.015;top=.52+.34*abs(t)**2.4;kl=.02+.42*abs(t)**3.2
        for k in range(2*m+1):
            a=(k/m-1);zz=kl+(top-kl)*abs(a)**1.6;V.append(Vector((x,w*math.copysign(abs(a)**.62,a),zz)))
        rails[0].append(Vector((x,-w,top)));rails[1].append(Vector((x,w,top)))
    q=2*m+1
    for i in range(n-1):
        for k in range(q-1):F.append((i*q+k,i*q+k+1,(i+1)*q+k+1,(i+1)*q+k))
    o=obj('hull',V,F,wd);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.035;x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=1
    for r_ in rails:V,F=tube(r_,[.034]*n,10);obj('rail',V,F,wd2)
    for j in range(1,4):
        P=[]
        for i in range(n):
            t=i/(n-1)*2-1;w=.56*(1-abs(t)**2.6)+.015;top=.52+.34*abs(t)**2.4;kl=.02+.42*abs(t)**3.2;a=1-j*.2;P.append(Vector((t*1.75,-w*a**.62-.02,kl+(top-kl)*a**1.6)))
        V,F=tube(P,[.010]*n,6);obj('plank',V,F,wd2)
    V,F=tube([Vector((.05,0,.1)),Vector((.05,0,2.55))],[.045,.032],12);obj('mast',V,F,wd2);V,F=tube([Vector((-.95,-.05,2.33)),Vector((1.02,-.05,2.40))],[.032,.028],10);obj('yard',V,F,wd2)
    V=[];F=[];nx,nz=46,40
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx;v=j/nz;b=math.sin(math.pi*u)*math.sin(math.pi*min(1,v*.9+.06));x=-.90+1.86*u;V.append(Vector((x*(1-.06*math.sin(math.pi*v)),-.08-.42*b-.02*math.sin(u*40)*(1-v)**.5,2.32+.07*u-.98*v+.05*math.sin(math.pi*u)*v)))
    for j in range(nz):
        for i in range(nx):F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
    sl=obj('sail',V,F,sail);x=sl.modifiers.new('s','SOLIDIFY');x.thickness=.01
    for i in range(1,6):P=[V_+Vector((0,-.008,0)) for V_ in(V[j*(nx+1)+round(i*nx/6)] for j in range(nz+1))];v2,f2=tube(P,[.0045]*len(P),5);obj('seam',v2,f2,rope)
    for a,b in(((.05,0,2.5),(-1.62,0,.8)),((.05,0,2.5),(1.62,0,.8)),((-.88,-.1,1.34),(-1.2,-.3,.66)),((.94,-.1,1.41),(1.25,-.3,.66))):V,F=tube([Vector(a),Vector(b)],[.008,.008],6);obj('rope',V,F,rope)
    for x in(-.75,.62):V,F=tube([Vector((x+.18,-.1,.95)),Vector((x,-.55,.60)),Vector((x-.30,-1.15,.06))],[.02,.02,.022],8);obj('oar',V,F,wd2);o=ell('bl',(x-.36,-1.26,-.02),(.10,.03,.17),wd2,Matrix.Rotation(-.4,4,'Y'));
    with bpy.data.libraries.load('/home/claude/b3d/crew.blend') as (a,b):b.objects=[k for k in a.objects if k.split('.')[0] in('body','robe','belt','sheet','band')]
    src=[k for k in b.objects if k];cols=[(.24,.13,.07),(.16,.20,.22),(.34,.26,.16),(.20,.10,.08)]
    for i,(x,y,yaw,k) in enumerate(((-1.02,.05,75,.66),(-.52,.10,40,.70),(.52,.12,-35,.70),(1.04,.02,-80,.66))):
        rm=mat('r%d'%i,cols[i],.95,tuple(c*.6 for c in cols[i]),.5,40)
        for q in src:
            o=q.copy();o.data=q.data.copy();bpy.context.collection.objects.link(o)
            if q.name.startswith('robe'):o.data.materials.clear();o.data.materials.append(rm)
            o.matrix_world=Matrix.Translation(Vector((x,y,.22)))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(k,4)@q.matrix_world
            # keep only what shows above the seats
            bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.42],context='VERTS');bm.to_mesh(o.data);bm.free()
    camera(0,1.22,3.65)
render(which+'.png',int(sys.argv[2]) if len(sys.argv)>2 else 40)
