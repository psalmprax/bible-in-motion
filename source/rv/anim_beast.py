import sys
N=sys.argv[1];SA=9;_n=8
sys.argv=['x',N]
if N in('oxen','deer','wolf','pigs'):
    s=open('props3.py').read();s=s[:s.index("which=w\nif cam:camera(*cam)")]
    if N=='pigs':s=s.replace("(.55,-.1,1.05,c,3.3),(-.05,.95,1,d,.15)","(.50,-.1,1.05,c,-.05),(-.02,.95,1,d,.05)")
    exec(s)
else:s=open('props2.py').read();s=s[:s.index("if cam:camera(*cam)")];exec(s)
L={'donkey':((.30,-.11),(.22,.11),(-.36,-.12),(-.44,.12),.82),'camel':((.42,-.14),(.32,.14),(-.44,-.15),(-.56,.15),1.24),'horse':((.40,-.13),(.30,.13),(-.44,-.14),(-.56,.14),1.12),'lion':((.34,-.12),(.24,.12),(-.38,-.13),(-.50,.13),.70)};L.update({'oxen':((.46,-.15),(.34,.15),(-.48,-.16),(-.60,.16),.94),'deer':((.30,-.09),(.22,.09),(-.36,-.10),(-.44,.10),.94),'wolf':((.28,-.09),(.20,.09),(-.34,-.10),(-.42,.10),.60),'pigs':((.30,-.12),(.22,.12),(-.32,-.13),(-.40,.13),.42)});L['chariot']=L['horse'];P=L[N];H=P[4]
G=1 if N in('chariot','horse','deer','wolf') else 0
bpy.context.view_layer.update();B=[];W=[];T=[]
for o in list(bpy.data.objects):
    if o.type!='MESH' or not o.users_collection:continue
    n=o.name.split('.')[0].lower()
    if N=='chariot' and (n.startswith('torus') or n=='path') and (o.matrix_world@o.data.vertices[0].co).x<-1.1 and all(((o.matrix_world@v.co)-Vector((-1.62,(o.matrix_world@v.co).y,.47))).length<.50 for v in o.data.vertices):W.append(o);continue
    if any(m.type=='REMESH' for m in o.modifiers) or len(o.data.vertices)>3000:
        if o.modifiers:
            keep=[m.name for m in o.modifiers if m.type!='PARTICLE_SYSTEM']
            sel(o)
            for m in keep:bpy.ops.object.modifier_apply(modifier=m)
        zz=[v.co.z for v in o.data.vertices]
        if min(zz)<.12 and max(zz)>H*.7 and (max(v.co.x for v in o.data.vertices)-min(v.co.x for v in o.data.vertices))>(.55 if N in('wolf','pigs','deer') else .8):B.append((o,[v.co.copy() for v in o.data.vertices]));continue
print('bodies',[b[0].name for b in B],'wheels',len(W))
E=bpy.data.objects.new('bob',None);bpy.context.collection.objects.link(E)
for o in list(bpy.data.objects):
    if o.type=='MESH' and o not in W and o.parent is None:
        if N=='chariot' and (o.matrix_world@o.data.vertices[0].co).x<-1.0:continue
        M=o.matrix_world.copy();o.parent=E;o.matrix_world=M
sm=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
HR=[(o,o.data.materials[0],o.particle_systems[0].settings.count,o.particle_systems[0].settings.hair_length) for o in bpy.data.objects if o.type=='MESH' and len(o.particle_systems)]
camera(*cam);light();W0=[o.matrix_world.copy() for o in W]
for i in range(_n):
    ph=i/_n*2*math.pi
    for bi,(o,C0) in enumerate(B):
        A=[]
        for k in range(4):
            q=ph+(0 if k in(0,3) else math.pi)+bi*.9 if G else ph+(0,math.pi,math.pi*1.5,math.pi*.5)[k]
            a=(26 if G else 19)*math.sin(q);sw=max(0,math.cos(q));A.append((math.radians(a),math.radians((46 if k<2 else -34)*sw*(1 if G else .8))))
        for v,c in zip(o.data.vertices,C0):
            w=sm((H*.98-c.z)/(H*.30))
            if w<=0:v.co=c;continue
            k=min(range(4),key=lambda k:(c.x-P[k][0])**2+(3*(c.y-P[k][1]))**2);a,b=A[k];hx,hz=P[k][0],H*.92;kz=H*.46;x,z=c.x,c.z;wk=sm((kz+.04*H-z)/(.10*H))
            if wk>0:kx=P[k][0]-(.03 if k>1 else -.01);bb=b*wk;dx,dz=x-kx,z-kz;x=kx+dx*math.cos(bb)+dz*math.sin(bb);z=kz-dx*math.sin(bb)+dz*math.cos(bb)
            aa=-a*w;dx,dz=x-hx,z-hz;x=hx+dx*math.cos(aa)+dz*math.sin(aa);z=hz-dx*math.sin(aa)+dz*math.cos(aa);v.co=Vector((x,c.y,z))
        o.data.update()
    E.location.z=(.035 if G else .012)*abs(math.sin(ph))*H-.012
    for o,m in zip(W,W0):c=Vector((-1.62,0,.47));o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(i/_n*2*math.pi/8*2,4,'Y')@Matrix.Translation(-c)@m
    for o,m,c_,l_ in HR:
        if not len(o.particle_systems):fuzz(o,m,c_,l_*(.42 if o is HR[0][0] else .75))
    render('/home/claude/b3d/frames/%s_walk_%02d.png'%(N,i),SA)
print('frames',_n)
