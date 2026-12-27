import sys
SA=10
KIND=sys.argv[1] if len(sys.argv)>1 else 'crowd';BASES={'crowd':('crew','woman'),'family':('crew','woman'),'soldiers':('soldier',),'israel':('soldier',)}[KIND]
s=open('anim.py').read();a=s.index("feet=lambda");b=s.index("WY=112");c=open('props2.py').read()
from hum import *
D_={}
for base in BASES:
    bpy.ops.wm.open_mainfile(filepath='/home/claude/b3d/rigs/%s.blend'%base);r=bpy.data.objects['rig'];O=[o for o in bpy.data.objects if o.type=='MESH'];N=base;exec(s[a:b])
    for i in range(10):
        zero();walk(i/10*2*math.pi);dz=ground();dg=bpy.context.evaluated_depsgraph_get()
        for o in O:o.modifiers['a'].show_viewport=True
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
        for o in O:m=bpy.data.meshes.new_from_object(o.evaluated_get(dg));m.name='PH_%s_%d_%s'%(base,i,o.name);m.transform(Matrix.Translation((0,0,dz))@o.matrix_world);m.use_fake_user=True
        for o in O:o.modifiers['a'].show_viewport=False
    bpy.data.libraries.write('/home/claude/b3d/rigs/_ph_%s_%s.blend'%(KIND,base),{m for m in bpy.data.meshes if m.name.startswith('PH_')},fake_user=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.render.threads_mode='FIXED';sc.render.threads=1;random.seed(7);Rn=random.Random(3)
PH={}
for base in BASES:
    with bpy.data.libraries.load('/home/claude/b3d/rigs/_ph_%s_%s.blend'%(KIND,base)) as (x,y):y.meshes=list(x.meshes)
    for m in y.meshes:q=m.name.split('_');PH.setdefault((base,int(q[2])),[]).append(m)
TONES=[(.24,.13,.07),(.16,.20,.22),(.34,.26,.16),(.20,.10,.08),(.12,.16,.10),(.40,.32,.22),(.28,.09,.06),(.10,.12,.20),(.45,.38,.27)];TM=[mat('t%d'%i,t,.95,tuple(c*.6 for c in t),.5,40) for i,t in enumerate(TONES)]
Q=[];i=0
for y,n_,x0 in((1.1,6,-2.3),(.45,5,-1.95),(-.25,4,-1.55)):
    for k in range(n_):Q.append((x0+k*.92+Rn.uniform(-.12,.12),y+Rn.uniform(-.1,.1),'woman' if i%3==1 else 'crew',Rn.uniform(-12,12),Rn.uniform(.92,1.04),i%9,Rn.randrange(10)));i+=1
Q.append((1.95,-.35,'crew',0,.64,5,3));
if KIND=='family':Q=[(-.46,.05,'crew',0,1,0,0),(.42,0,'woman',0,.95,4,4),(0,-.35,'crew',0,.58,2,7)]
if KIND in('soldiers','israel'):Q=[(-.95,.1,'soldier',0,1,0,0),(.05,-.25,'soldier',0,1,0,0),(1.0,.15,'soldier',0,1,0,0)]
C2=lambda n,c:mat(n,c,.95,tuple(q*.62 for q in c),.45,45);BL={'robe':C2('b1',(.09,.15,.34)),'shd':C2('b2',(.26,.14,.06)),'cr':C2('b3',(.07,.14,.36))} if KIND=='israel' else {}
camera(*{'crowd':(0,1.12,5.3),'family':(0,.93,2.15),'soldiers':(.05,1.22,3.1),'israel':(.05,1.22,3.1)}[KIND]);light()
for f in range(10):
    L=[]
    for x,y,b_,yaw,k,t,p in Q:
        for m in PH[(b_,(f+p)%10)]:
            o=bpy.data.objects.new('i',m);sc.collection.objects.link(o);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(112+yaw),4,'Z')@Matrix.Scale(k,4);L.append(o)
            for z,sl in enumerate(o.material_slots):
                kk=sl.material.name.split('.')[0] if sl.material else ''
                if kk in BL:sl.link='OBJECT';sl.material=BL[kk]
            if '_robe' in m.name and KIND in('crowd','family') and not(KIND=='family' and b_=='woman'):o.material_slots[0].link='OBJECT';o.material_slots[0].material=TM[t]
    render('/home/claude/b3d/frames/%s_walk_%02d.png'%(KIND,f),SA)
    for o in L:bpy.data.objects.remove(o)
print('frames 10')
