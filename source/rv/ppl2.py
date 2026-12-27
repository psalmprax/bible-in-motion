import sys;sys.path.insert(0,'.');from hum import *
which=sys.argv[1];random.seed(5);s=reset();s.render.threads_mode='FIXED';s.render.threads=1 if len(sys.argv)<3 else int(sys.argv[2])
FEM={'caucasian-female-young':.45,'african-female-young':.35,'asian-female-young':.2,'universal-female-young-averagemuscle-averageweight':1}
o,r=human(FEM if which=='woman' else MALE);o.data.materials.append(mat('skin',(.30,.155,.085),.55,sss=.1))
C=lambda n,c,b=.45,sc=45:mat(n,c,.95,tuple(x*.62 for x in c),b,sc)
def metal(n,c,rough=.3):
    m=mat(n,c,rough);b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Metallic'].default_value=.85;return m
lea=mat('lea',(.10,.045,.022),.7);wood=mat('wood',(.22,.115,.05),.8,(.11,.05,.02),.4,30);dark=mat('hair',(.022,.012,.007),.7);gold=metal('gold',(.85,.56,.17))
X=[];yaw=158
def down(q,y,x):rot(r,'upperarm01.'+q,'Y',y if q=='L' else -y);rot(r,'upperarm01.'+q,'X',x)
def bend(q,x,z=0):rot(r,'lowerarm01.'+q,'X',x);rot(r,'lowerarm01.'+q,'Z',z if q=='R' else -z)
if which=='woman':down('L',38,-8);bend('L',-55,25);down('R',38,2);bend('R',-14);rot(r,'upperleg01.L','X',7);yaw=148
if which=='king':down('R',28,-34);bend('R',-50);grip(r,'R',1);down('L',36,-6);bend('L',-60,30);yaw=152
if which=='soldier':down('R',22,-30);bend('R',-58);grip(r,'R',1);down('L',30,-16);bend('L',-70,20);rot(r,'upperleg01.L','Y',5);rot(r,'upperleg01.R','Y',-5);yaw=150
if which=='angel':
    for q in 'LR':down(q,10,-22);bend(q,-28)
    yaw=170
if which=='teacher':rot(r,'upperarm01.R','Y',62);rot(r,'upperarm01.R','X',-20);bend('R',-22);down('L',37,-8);bend('L',-34,10);rot(r,'upperleg01.L','X',9);rot(r,'upperleg01.R','X',-8);yaw=150
if which=='kneel':
    for q in 'LR':rot(r,'upperleg01.'+q,'X',-14);rot(r,'lowerleg01.'+q,'X',104);rot(r,'foot.'+q,'X',50);down(q,34,-42);bend(q,-72,28)
    rot(r,'spine03','X',-14);rot(r,'neck01','X',-14);rot(r,'head','X',-16);yaw=128
bpy.context.view_layer.update();apply(o)
if which=='kneel':
    low=min(v.co.z for v in o.data.vertices);o.data.transform(Matrix.Translation((0,0,-low+.004)));r.location.z-=low-.004;bpy.context.view_layer.update()
    bpy.ops.mesh.primitive_plane_add(size=6);pl=bpy.context.object;collide(pl,.004);pl.hide_render=True
collide(o)
rc={'woman':(.10,.17,.25),'king':(.17,.035,.12),'soldier':(.30,.035,.022),'angel':(.93,.91,.86),'teacher':(.70,.61,.46),'kneel':(.36,.25,.15)}[which]
kw={'woman':dict(length=.07,flare=.15,sleeve=.86),'king':dict(length=.10,flare=.16,sleeve=.88),'soldier':dict(length=.52,flare=.10,sleeve=.5),'angel':dict(length=.06,flare=.17,sleeve=.95),'teacher':dict(length=.14,flare=.13,sleeve=.84),'kneel':dict(length=.03,flare=.05,sleeve=.84)}[which]
g,bz=robe(o,r,C('robe',rc),frames=45,**kw);b=beltring(g,bz,gold if which=='king' else lea,ctr=bone(r,'spine05'));collide(g,.008);X=[o,g,b]
if which=='woman':sc,top=scarf(o,r,C('veil',(.62,.40,.36)),.92,1.42,.36,60,.015);X+=[sc];finish(sc,1,.005)
if which in('teacher','kneel'):sc,top=scarf(o,r,C('sc',(.52,.20,.12) if which=='teacher' else (.70,.60,.44)),.86,.92);bd=band(sc,top,.085,lea);X+=[sc,bd];finish(sc,1,.005)
if which=='angel':X+=[hair(o,r,mat('fair',(.30,.17,.07),.7),.026,.02,-.07)]
if which=='king':
    X+=[hair(o,r,dark,.026,.02,-.07)];top=max((v.co for v in o.data.vertices),key=lambda c:c.z).copy();hd=bone(r,'head',.55);c,R=ring(o,top.z-.055,.034,48,lambda p:(p.xy-hd.xy).length<.15,.02);V=[];F=[]
    for k in range(48):
        a=k/48*2*math.pi;d=Vector((math.cos(a),math.sin(a),0));h=.05+.055*abs(math.cos(a*4))**3
        V+=[c+d*R[k]+Vector((0,0,-.012)),c+d*(R[k]+.012)+Vector((0,0,h))]
    for k in range(48):F.append((2*k,2*((k+1)%48),2*((k+1)%48)+1,2*k+1))
    w=obj('crown',V,F,gold);x=w.modifiers.new('s','SOLIDIFY');x.thickness=.008;X+=[w]
    # cloak: a wide cloth pinned along the shoulders
    n1=bone(r,'neck01');cl=sheet(1.15,1.36,.021,(0,0,0),C('cloak',(.36,.03,.035)));vg=cl.vertex_groups.new(name='pin')
    for v in cl.data.vertices:
        t=v.co.x/.575;d=.68-v.co.y;w=min(1,d/.55);v.co=Vector((n1.x+t*(.235+.20*w),n1.y+.10-.055*t*t+.10*w,n1.z+.065-.07*t*t-d))
        if d<.03:vg.add([v.index],1,'REPLACE')
    cloth(cl,65,mass=.35,bend=.4,stiff=12,pin='pin');finish(cl,1,.007);X+=[cl]
h=bone(r,'finger3-1.R',.4)
def rod(z0,z1,q,m,seg=12):V,F=tube([Vector((h.x+.012,h.y-.02,z0+(z1-z0)*i/10)) for i in range(11)],[q]*11,seg);return obj('rod',V,F,m)
if which=='king':X+=[rod(.0,1.55,.013,gold),ell('orb',(h.x+.012,h.y-.02,1.60),(.045,)*3,gold)]
if which=='soldier':
    br=metal('bronze',(.50,.30,.13),.38);st=metal('iron',(.42,.43,.45),.35);X+=[rod(0,2.18,.013,wood)];V,F=tube([Vector((h.x+.012,h.y-.02,z)) for z in(2.16,2.20,2.27,2.40)],[.012,.030,.024,.002],8);X+=[obj('tip',V,F,st)]
    hd=bone(r,'head',.55);bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update();bmesh.ops.delete(bm,geom=[v for v in bm.verts if not(v.co.z>hd.z-.02-(.10 if v.co.y>hd.y else 0) and (v.co-hd).length<.2 and not(v.co.y<hd.y-.075 and v.co.z<hd.z+.03))],context='VERTS')
    for v in bm.verts:v.co+=v.normal*.024
    me=bpy.data.meshes.new('helm');bm.to_mesh(me);bm.free();hm=bpy.data.objects.new('helm',me);bpy.context.collection.objects.link(hm);me.materials.clear();me.materials.append(br);finish(hm,1,.006);X+=[hm]
    top=max(v.co.z for v in o.data.vertices);V=[];F=[]
    for i in range(15):
        a=math.pi*(-.05+i/14*.95);d=Vector((0,-math.cos(a),math.sin(a)));c=Vector((hd.x,hd.y,top-.125))
        for q in(.142,.215):
            for e in(-.014,.014):V.append(c+d*q+Vector((e,0,0)))
    for i in range(14):
        a=i*4;F+=[(a,a+4,a+5,a+1),(a+2,a+3,a+7,a+6),(a,a+2,a+6,a+4),(a+1,a+5,a+7,a+3)]
    X+=[obj('crest',V,F,C('cr',(.42,.03,.02)))]
    # breastplate over the tunic
    bm=bmesh.new();bm.from_mesh(g.data);bm.normal_update();n1=bone(r,'neck01');bmesh.ops.delete(bm,geom=[v for v in bm.verts if not(bz+.01<v.co.z<n1.z-.03 and abs(v.co.x-n1.x)<.19)],context='VERTS')
    for _ in range(12):bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update()
    for v in bm.verts:v.co+=v.normal*.022
    me=bpy.data.meshes.new('pl');bm.to_mesh(me);bm.free();p=bpy.data.objects.new('plate',me);bpy.context.collection.objects.link(p);me.materials.clear();me.materials.append(br);finish(p,1,.01);X+=[p]
    w=bone(r,'wrist.L',.3);sh=ell('shield',(0,0,0),(.33,.33,.05),C('shd',(.30,.04,.03)),None,4);bo=ell('boss',(0,0,.045),(.08,.08,.05),br);rm=[];V,F=[],[]
    for k in range(48):
        a=k/48*2*math.pi
        for q in range(8):t=q/8*2*math.pi;V.append(Vector((math.cos(a)*(.33+.02*math.cos(t)),math.sin(a)*(.33+.02*math.cos(t)),.02*math.sin(t))))
    for k in range(48):
        for q in range(8):F.append((k*8+q,((k+1)%48)*8+q,((k+1)%48)*8+(q+1)%8,k*8+(q+1)%8))
    ri=obj('rim',V,F,br);M=Matrix.Translation(w+Vector((.10,-.02,0)))@Matrix.Rotation(math.radians(72),4,'Y')@Matrix.Rotation(math.radians(12),4,'X')
    for q in(sh,bo,ri):q.data.transform(M);X+=[q]
finish(g,1,.006)
turn(X,yaw)
for q in bpy.data.objects:
    if q in X:apply(q)
for q in list(bpy.data.objects):
    if q not in X:bpy.data.objects.remove(q)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b3d/%s.blend'%which)
H={'soldier':2.45,'kneel':1.4}.get(which,2.0);camera(0,{'soldier':1.18,'kneel':.62,'teacher':1.0}.get(which,.94),{'teacher':2.3}.get(which,H));light();render(which+'.png',40)
