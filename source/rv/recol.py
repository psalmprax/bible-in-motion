import sys;sys.path.insert(0,'.');from hum import *
C=lambda n,c,b=.45,sc=45:mat(n,c,.95,tuple(x*.62 for x in c),b,sc)
V={'kneelm':('kneel',{'robe':(.72,.68,.60),'sc':(.09,.20,.52)}),'kneelr':('kneel',{'robe':(.40,.28,.10),'sc':(.46,.10,.06)}),'david':('king',{'robe':(.62,.54,.40),'cloak':(.06,.13,.40)}),'solomon':('king',{'robe':(.84,.80,.70),'cloak':(.62,.40,.09)}),'babking':('king',{'robe':(.10,.04,.22),'cloak':(.03,.24,.27)}),'persian':('king',{'robe':(.45,.30,.08),'cloak':(.09,.26,.10)}),'herod':('king',{'robe':(.86,.83,.76),'cloak':(.27,.03,.22)}),
'mary':('woman',{'robe':(.72,.68,.60),'veil':(.09,.20,.52)}),'queen':('woman',{'robe':(.34,.05,.26),'veil':(.72,.50,.20)}),'ruth':('woman',{'robe':(.40,.28,.10),'veil':(.46,.10,.06)}),'joshua':('soldier',{'robe':(.09,.15,.34),'shd':(.24,.13,.06),'cr':(.07,.14,.36)}),'prophet':('teacher',{'robe':(.26,.22,.20),'sc':(.62,.58,.50)}),'abraham':('shep',{'wool':(.38,.10,.06),'cream':(.80,.76,.68)}),'joseph':('teacher',{'robe':(.12,.26,.20),'sc':(.72,.52,.20)})}
CAM={'kneel':(0,.62,1.4),'king':(0,.94,2.0),'woman':(0,.94,2.0),'soldier':(0,1.18,2.45),'teacher':(0,1.0,2.3),'shep':(0,.94,2.0)}
V.update(kneel=('kneel',{}),dav2=('dav2',{}),dav3=('dav3',{}),dav4=('dav4',{}),gol2=('gol2',{}))
CAM.update(dav2=(0,1.1,2.45),dav3=(0,.98,2.2),dav4=(0,1.22,2.75),gol2=(0,1.18,2.55))
for n in sys.argv[1:]:
    b,c=V[n];bpy.ops.wm.open_mainfile(filepath='/home/claude/b3d/%s.blend'%b);bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=1
    for o in list(bpy.data.objects):
        if o.type!='MESH':bpy.data.objects.remove(o);continue
        for i,m in enumerate(o.data.materials):
            if m and m.name in c:o.data.materials[i]=C('n_'+m.name,c[m.name])
        if n in('babking','persian') and o.name=='crown':
            z=min(v.co.z for v in o.data.vertices)
            for v in o.data.vertices:v.co.z=z+(v.co.z-z)*(2.1 if n=='babking' else 1.5)
    if n=='queen':
        s=next(o for o in bpy.data.objects if o.name=='sheet');t=max((v.co for v in s.data.vertices),key=lambda q:q.z);g=mat('g',(.85,.56,.17),.3);next(x for x in g.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Metallic'].default_value=.85
        P=[Vector((t.x+.125*math.cos(a),t.y+.145*math.sin(a),t.z-.050)) for a in [i/48*6.2832 for i in range(49)]];v_,f_=tube(P,[.013]*49,8);obj('cr',v_,f_,g)
        for i in range(0,48,6):v_,f_=tube([P[i],P[i]+Vector((0,0,.05)),P[i]+Vector((0,0,.10))],[.020,.014,.002],8);obj('p',v_,f_,g)
    if n=='persian' or n=='joseph':pass
    hm=next((o for o in bpy.data.objects if o.name.split('.')[0]=='hair'),None)
    if hm:bpy.context.view_layer.update();locks(hm,.13 if n[0]=='d' else .18,11000,.6,col=(.05,.02,.008))
    camera(*CAM[b]);light();render(n+'.png',36)
