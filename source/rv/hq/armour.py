"""armour.py: bronze for a warrior. Every piece is built around the body at rest and moves with its bones"""
import bpy,numpy as np,math
from mathutils import Vector
def bronze(n='brz',c=(.50,.25,.085),scale=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;m['rv']=1;t=m.node_tree;L=t.links.new;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.34
    N=lambda ty,**k:(lambda q:([setattr(q,a,v) for a,v in k.items()],q)[1])(t.nodes.new(ty));tc=N('ShaderNodeTexCoord');ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=22;ns.inputs['Detail'].default_value=8;L(tc.outputs['Object'],ns.inputs[0]);r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[0].color=(c[0]*.22,c[1]*.22,c[2]*.24,1);e[1].position=.60;e[1].color=(*c,1);L(ns.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.004;L(ns.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def piece(a,name,V,F,mat,w,thick=.006,sub=1):
    """w: bone name, or list of (group index, weight) per vertex copied from the body"""
    B=a.O['body'];me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in V],[],F);me.materials.append(mat);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);o.parent=B.parent;o.matrix_parent_inverse=B.matrix_parent_inverse.copy();o.matrix_basis=B.matrix_basis.copy()
    if isinstance(w,str):g=o.vertex_groups.new(name=w);g.add(list(range(len(V))),1.,'REPLACE')
    else:
        gs={}
        for i,q in enumerate(w):
            for gn,x in q:gs.setdefault(gn,o.vertex_groups.new(name=gn) if gn not in gs else gs[gn]).add([i],x,'REPLACE')
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if thick:m=o.modifiers.new('t','SOLIDIFY');m.thickness=thick;m.offset=1
    if sub:o.modifiers.new('s','SUBSURF').render_levels=sub
    m=o.modifiers.new('a','ARMATURE');m.object=a.r;return o
def warrior(a):
    B=a.O['body'];P=a.V.reshape(-1,3);Nn=a.NN;bo=a.r.data.bones;br=bronze();lt=bronze('brl',(.62,.36,.14));red=bpy.data.materials.new('plume');red.use_nodes=True;red['rv']=1;next(x for x in red.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(.30,.015,.012,1)
    # body and rig share their space
    E=(bo['eye.L'].head_local+bo['eye.R'].head_local)/2;sh=bo['upperarm01.L'].head_local;names=[g.name for g in B.vertex_groups]
    # breastplate of overlapping scales
    z0=bo['spine05'].head_local.z+.055;z1=sh.z+.012;V0=B.data.vertices;ok=(P[:,2]>z0-.03)&(P[:,2]<z1+.02)&(np.abs(P[:,0])<sh.x*1.02);S=P+Nn*np.array([.040,.046,.030]);tri=a.T;keep=tri[ok[tri].all(1)];used=np.unique(keep);mp={int(v):i for i,v in enumerate(used)}
    piece(a,'plate',S[used],[tuple(mp[int(v)] for v in q) for q in keep],bronze('brd',(.20,.10,.04)),[[(names[g.group],g.weight) for g in V0[int(v)].groups] for v in used],.004,0)
    from mathutils.bvhtree import BVHTree;bv=BVHTree.FromPolygons([Vector(v) for v in S],keep.tolist());Q=[];F=[];W=[];row=0;z=z0
    kd=P[used];rg=np.random.default_rng(2)
    while z<z1-.01:
        for k in range(46):
            an=(k+.5*(row%2))/46*6.2832;d=Vector((math.cos(an),math.sin(an)*.8,0)).normalized();c=Vector((0,float(P[ok][:,1].mean()),z));hit=bv.ray_cast(c+d*.9,-d)
            if hit[0] is None:continue
            p,n=hit[0],hit[1].normalized();up=(Vector((0,0,1))-n*n.z).normalized();sd=up.cross(n);b=len(Q);w_,h_=.0225,.044;tl=rg.uniform(-.002,.002)
            for u,v,o in((-1,.35,.002),(1,.35,.002),(1,-.45,.006),(.55,-.92,.009),(0,-1.08,.0105),(-.55,-.92,.009),(-1,-.45,.006)):Q.append(p+sd*w_*u*.52*1.9+up*h_*v*.62+n*(o+tl+(1-abs(u))*.004))
            Q.append(p+n*.011-up*.008)
            for j in range(7):F.append((b+j,b+(j+1)%7,b+7))
            i=int(np.argmin(((kd-np.array(p))**2).sum(1)));g=[(names[x.group],x.weight) for x in V0[int(used[i])].groups];W+=[g]*8
        z+=.033;row+=1
    piece(a,'scales',Q,F,lt,W,.0018,0)
    # helmet
    C=E+Vector((0,.088,.020));R=Vector((.102,.132,.136));V=[];ix={};F=[];nu,nv=56,30
    def on(u,v):
        x,y,z=math.cos(u)*math.sin(v)*R.x,math.sin(u)*math.sin(v)*R.y,math.cos(v)*R.z;q=C+Vector((x,y,z))
        if z>.018:return q
        if y>-.020 or abs(x)>.072:
            if z>-.105-(.03 if y>.05 else 0) and (y>-.055 or z>-.09):return q+Vector((x*.10*min(1,-z*12),max(0,y)*.18*min(1,max(0,-z*10)),0))
        return None
    for i in range(nv):
        for j in range(nu):
            q=on(j/nu*6.2832,.02+i/(nv-1)*2.45)
            if q is not None:ix[i,j]=len(V);V.append(q)
    for i in range(nv-1):
        for j in range(nu):
            k=[(i,j),(i+1,j),(i+1,(j+1)%nu),(i,(j+1)%nu)]
            if all(x in ix for x in k):F.append(tuple(ix[x] for x in k))
    piece(a,'helm',V,F,br,'head',.005,1)
    f=C.y-R.y;piece(a,'nasal',[(-.0075,f-.004,E.z+.055),(.0075,f-.004,E.z+.055),(.0065,f-.016,E.z-.012),(-.0065,f-.016,E.z-.012),(.010,f-.020,E.z-.034),(-.010,f-.020,E.z-.034)],[(0,1,2,3),(3,2,4,5)],lt,'head',.005,2)
    V=[];F=[]
    for j in range(65):
        u=j/64*3.1416;x,y=math.cos(u*2)*R.x*1.03,math.sin(u*2)*R.y*1.03
        for z in(.012,.030):V.append(C+Vector((x,y,z+.004)))
    F=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(64)];piece(a,'band',V,F,lt,'head',.004,0)
    # crest of dyed horsehair
    V=[];F=[];rg=np.random.default_rng(5)
    for j in range(2600):
        s=rg.random();an=math.radians(62+s*150);d=Vector((0,-math.cos(an),math.sin(an)));p=C+Vector((rg.normal(0,.006),d.y*R.y*1.02,d.z*R.z*1.02));l=.085*rg.uniform(.75,1.05);q=p+d*l+Vector((rg.normal(0,.008),.02*rg.random()+.012,0));k=len(V);w=Vector((.0011,.0006,0));V+=[p-w,p+w,q+w*.5,q-w*.5];F.append((k,k+1,k+2,k+3))
    piece(a,'crest',V,F,red,'head',0,0)
    # round shield on the left forearm
    lo=bo['lowerarm01.L'];c=(lo.head_local*.35+bo['wrist.L'].head_local*.65)+Vector((0,-float(__import__('os').environ.get('SHY','.125')),0));V=[c+Vector((0,-.075,0))];F=[];rr=[.05,.10,.17,.25,.33,.37,.375];dd=[-.072,-.050,-.047,-.038,-.018,.0,.012]
    for r,d in zip(rr,dd):V+=[c+Vector((r*math.cos(k/72*6.2832),d,r*math.sin(k/72*6.2832))) for k in range(72)]
    F=[(0,1+k,1+(k+1)%72) for k in range(72)]
    for q in range(len(rr)-1):F+=[(1+q*72+k,1+(q+1)*72+k,1+(q+1)*72+(k+1)%72,1+q*72+(k+1)%72) for k in range(72)]
    piece(a,'shield',V,F,br,'lowerarm01.L',.006,1)
    V=[];F=[]
    for q in range(28):
        an=q/28*6.2832;p=c+Vector((.348*math.cos(an),-.022,.348*math.sin(an)));k=len(V);V+=[p+Vector((.011*math.cos(x),0,.011*math.sin(x))) for x in np.arange(8)*.785]+[p+Vector((0,-.009,0))];F+=[(k+x,k+(x+1)%8,k+8) for x in range(8)]
    piece(a,'studs',V,F,lt,'lowerarm01.L',0,1)
