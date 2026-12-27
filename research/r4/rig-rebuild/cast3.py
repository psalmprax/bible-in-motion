"""cast3.py class : a dressed, rigged body with open face, real eyes and a skeleton, kept for acting"""
import sys;sys.path.insert(0,'.');from hum import *
import numpy as np,rigkit
C=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'man';random.seed(3);s=reset();s.render.threads_mode='FIXED';s.render.threads=6
FEM={'caucasian-female-young':.45,'african-female-young':.30,'asian-female-young':.25,'universal-female-young-averagemuscle-averageweight':1}
def human3(targets):
    V=[];B=[];E={'L':[],'R':[]};g=''
    for l in open(D+'3dobjs/base.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ':
            f=[int(x.split('/')[0])-1 for x in l.split()[1:]]
            if g=='body':B.append(f)
            elif g=='helper-l-eye':E['L'].append(f)
            elif g=='helper-r-eye':E['R'].append(f)
    for t,w in targets.items():
        for l in open(D+'targets/macrodetails/'+t+'.target'):
            if l[0]=='#' or not l.strip():continue
            i,x,y,z=l.split();i=int(i);V[i][0]+=w*float(x);V[i][1]+=w*float(y);V[i][2]+=w*float(z)
    V=[Vector((x*.1,-z*.1,y*.1)) for x,y,z in V];sk=json.load(open(D+'rigs/default.mhskel'));J={k:sum((V[i] for i in ids),Vector())/len(ids) for k,ids in sk['joints'].items()}
    used=sorted({i for f in B for i in f});mp={i:k for k,i in enumerate(used)};off=Vector((0,0,-min(V[i].z for i in used)))
    def part(n,F):
        u=sorted({i for f in F for i in f});m={i:k for k,i in enumerate(u)};q=obj(n,[V[i]+off for i in u],[[m[i] for i in f] for f in F]);a=q.data.attributes.new('bi','INT','POINT');a.data.foreach_set('value',u);return q
    o=part('body',B);ey=[part('eye'+k,E[k]) for k in 'LR']
    arm=bpy.data.armatures.new('rig');r=bpy.data.objects.new('rig',arm);bpy.context.collection.objects.link(r);sel(r);bpy.ops.object.mode_set(mode='EDIT')
    for n,b in sk['bones'].items():e=arm.edit_bones.new(n);e.head=J[b['head']]+off;e.tail=J[b['tail']]+off
    for n,b in sk['bones'].items():
        if b['parent']:arm.edit_bones[n].parent=arm.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT');W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
    for n,p in W.items():
        vg=o.vertex_groups.new(name=n)
        for i,w in p:
            if i in mp:vg.add([mp[i]],w,'REPLACE')
    for q,k in zip(ey,'LR'):q.vertex_groups.new(name='eye.'+k).add(range(len(q.data.vertices)),1,'REPLACE')
    for q in[o]+ey:m=q.modifiers.new('a','ARMATURE');m.object=r
    return o,r,ey
import inspect,hum
rs=inspect.getsource(hum.robe).replace('k=[.105,.10,.085,.09,.10,.115]','k=[.090,.088,.080,.086,.100,.116]');rs=rs.replace('(c-e).length<.16','(c-e).length<%s'%('.105' if C=='lad' else '.135'));ns_=dict(hum.__dict__);exec(rs,ns_);robe=ns_['robe']
F=C in('lady',);o,r,ey=human3(FEM if F else MALE);o.data.materials.append(mat('skin',(.30,.155,.085),.55,sss=.1))
for q in ey:q.data.materials.append(mat('eyeball',(.8,.78,.74),.1))
K=lambda n,c:mat(n,c,.95,tuple(x*.62 for x in c),.45,45);lea=mat('lea',(.10,.045,.022),.7)
for q,z in(('L',1),('R',-1)):
    rot(r,'upperarm01.'+q,'Y',17*z);rot(r,'lowerarm01.'+q,'X',-3)
    for n in list(r.pose.bones.keys()):
        if n.startswith('finger') and n.endswith('.'+q) and not n.startswith('finger1'):rot(r,n,'Z' if 0 else 'X',-9)
bpy.context.view_layer.update();apply(o);[apply(q) for q in ey];collide(o)
kw={'man':dict(length=.07,flare=.13,sleeve=.86),'head':dict(length=.06,flare=.15,sleeve=.86),'cloak':dict(length=.06,flare=.14,sleeve=.90),'lad':dict(length=.50,flare=.13,sleeve=.52),'lady':dict(length=.05,flare=.17,sleeve=.88)}[C]
g,bz=robe(o,r,K('robe',(.5,.42,.32)),frames=55,pad=.026,**kw);b=beltring(g,bz,lea,ctr=bone(r,'spine05'));collide(g,.008);X=[o,g,b]+ey
def band3(sc):
    z=top.z-.072;c,R=ring(sc,z,.0,48,lambda p:(p.xy-top.xy).length<.17,.02);c2,H=ring(o,z,.010,48,lambda p:(p.xy-top.xy).length<.15,.012);V=[];F=[];R=[max((R[k-1]+R[k]+R[(k+1)%48])/3 if math.sin(k/48*6.2832)>-.35 else 0,H[k]) for k in range(48)];R=[(R[k-1]+2*R[k]+R[(k+1)%48])/4 for k in range(48)]
    for k in range(48):
        a=k/48*2*math.pi;d=Vector((math.cos(a),math.sin(a),0))
        for q in range(8):t=q/8*2*math.pi;V.append(Vector((c2.x,c2.y,z))+d*(R[k]+.004+.009*math.cos(t))+Vector((0,0,.011*math.sin(t)-.012*math.sin(a))))
    for k in range(48):
        for q in range(8):F.append((k*8+q,((k+1)%48)*8+q,((k+1)%48)*8+(q+1)%8,k*8+(q+1)%8))
    return obj('band',V,F,mat('band',(.10,.045,.022),.7))
top=max((v.co for v in o.data.vertices),key=lambda q:q.z).copy()
if C in('head','lady'):
    w,h=(.90,1.34) if F else (.88,1.02);ed=.085 if F else .088     # the front edge lies on the hairline, so the face stays open
    sc,_=scarf(o,r,K('veil' if F else 'sc',(.6,.5,.4)),w,h,h/2-ed,62,.0145,crown=.085);X.append(sc)
    if not F:X.append(band3(sc))
    finish(sc,1,.005)
if C=='cloak':
    n1=bone(r,'neck01');cl=sheet(1.10,1.34,.021,(0,0,0),K('cloak',(.36,.03,.035)));vg=cl.vertex_groups.new(name='pin')
    for v in cl.data.vertices:
        t=v.co.x/.55;d=.67-v.co.y;w=min(1,d/.55);v.co=Vector((n1.x+t*(.225+.20*w),n1.y+.095-.075*t*t+.10*w,n1.z+.050-.075*t*t-d))
        if d<.03:vg.add([v.index],1,'REPLACE')
    cloth(cl,65,mass=.35,bend=.4,stiff=12,pin='pin');finish(cl,1,.007);X.append(cl)
rc=rigkit.cls
def cls(n,m):
    b=n.split('.')[0]
    if b in('eyeL','eyeR'):return 'eye.'+b[-1]
    return rc(n,m)
rigkit.cls=cls
s_=open('rigkit.py').read()
ns=dict(rigkit.__dict__);src=s_[s_.index('def rig('):].replace("'/home/claude/b3d/rigs/%s.blend'%name",repr(str(__import__("pathlib").Path(__file__).resolve().parent/"rigs3/%s.blend"))+"%name").replace("one=cls(","one=cls_(")
ns['cls_']=cls;exec(src,ns);print('dressed',C,flush=True);ns['rig'](X,o,r,C,0)
