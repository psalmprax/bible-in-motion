# cast.py name : pose a body, sew and drape its clothes, keep a 48-frame loop -> cast/<name>.blend + .npz
import bpy,math,os,sys,time,bmesh
import numpy as np
from mathutils import Matrix,Vector
import hum
R=math.radians
CAST=dict(
 stand=dict(w=0,cape='cape',hem=.10,pose=[('upperarm01.L','y',68),('upperarm01.R','y',-66),('lowerarm01.L','x',-18),('lowerarm01.R','x',-40),('head','x',4)],wind=(2.2,1.6)),
 raise_=dict(w=0,cape='cape',hem=.10,pose=[('upperarm01.L','y',-48),('upperarm01.R','y',46),('lowerarm01.L','x',-12),('lowerarm01.R','x',-12),('head','x',-12),('neck01','x',-6),('upperleg01.L','x',6),('upperleg01.R','x',-7),('foot.L','x',-6),('foot.R','x',7)],wind=(5.5,4.2)),
 sling=dict(w=0,cape='none',hem=.60,sleeve=.42,belt=1,pose=[('upperarm01.R','y',46),('lowerarm01.R','y',30),('upperarm01.L','y',22),('upperarm01.L','z',-52),('upperleg01.L','x',-24),('lowerleg01.L','x',10),('foot.L','x',10),('upperleg01.R','x',20),('lowerleg01.R','x',10),('foot.R','x',-20),('spine03','z',-14),('head','z',6)],wind=(3.,2.2)),
 kneel=dict(w=1,cape='veil',hem=.06,floor='knee',pose=[('lowerleg01.L','x',96),('lowerleg01.R','x',96),('upperleg01.L','x',-6),('upperleg01.R','x',-6),('upperarm01.L','y',64),('upperarm01.R','y',-64),('lowerarm01.L','x',-72),('lowerarm01.R','x',-72),('lowerarm01.L','z',-26),('lowerarm01.R','z',26),('spine03','x',9),('neck01','x',14),('head','x',12)],wind=(0,0)),
 woman=dict(w=1,cape='veil',hem=.08,pose=[('upperarm01.L','y',62),('upperarm01.R','y',-60),('lowerarm01.L','x',-85),('lowerarm01.R','x',-60),('lowerarm01.L','z',-20),('head','x',2)],wind=(2.4,1.6)))
# how each body moves: bone, axis, degrees, times per loop, phase
MOVE=dict(
 stand=[('spine03','x',2.4,1,0),('spine03','z',4,1,1.2),('neck01','z',8,1,.4),('head','z',13,1,.4),('head','x',5,2,0),('upperarm01.R','x',-13,1,-.6),('lowerarm01.R','x',-24,1,-.6),('upperarm01.L','x',7,1,.8),('lowerarm01.L','x',-10,1,.8)],
 raise_=[('spine03','x',4,1,0),('upperarm01.L','y',-15,1,0),('upperarm01.R','y',15,1,.25),('lowerarm01.L','x',-13,2,0),('lowerarm01.R','x',-13,2,.6),('head','x',-7,1,0),('head','z',7,1,1.)],
 sling=[('upperarm01.R','y',11,4,0),('upperarm01.R','x',15,4,1.57),('spine03','z',6,1,0),('spine03','x',4,2,0),('upperarm01.L','y',7,1,0),('head','x',3,2,0)],
 kneel=[('spine03','x',5,1,0),('neck01','x',4,1,.3),('head','x',6,1,.3),('head','z',7,1,1.4),('upperarm01.L','x',-6,1,0),('upperarm01.R','x',-6,1,.5),('lowerarm01.L','x',-12,1,.2),('lowerarm01.R','x',-12,1,.7)],
 woman=[('spine03','x',3,1,0),('neck01','z',6,1,.5),('head','z',9,1,.5),('head','x',6,1,1.2),('upperarm01.R','x',-14,1,0),('lowerarm01.R','x',-27,1,0),('lowerarm01.L','x',-13,1,.9)],
 walk=[('upperleg01.L','x',23,3,0),('upperleg01.R','x',-23,3,0),('lowerleg01.L','x',17,3,-1.45),('lowerleg01.R','x',-17,3,-1.45),('foot.L','x',9,3,.9),('foot.R','x',-9,3,.9),('upperarm01.L','x',-17,3,0),('upperarm01.R','x',17,3,0),('lowerarm01.L','x',-8,3,0),('lowerarm01.R','x',8,3,0),('spine03','z',5,3,0),('spine03','x',1.6,6,0),('head','x',2,6,.4)])
CAST['walk']=dict(w=0,cape='cape',hem=.17,pose=[('upperarm01.L','y',72),('upperarm01.R','y',-72),('lowerarm01.L','x',-24),('lowerarm01.R','x',-24),('lowerleg01.L','x',19),('lowerleg01.R','x',19),('spine03','x',2)],wind=(2.4,2.6))
def main(name):
    C=CAST[name];bpy.ops.wm.read_factory_settings(use_empty=True);H,T,P=hum.boot();b=H.create_human(mask_helpers=False)
    for k,v in dict(gender=0. if C['w'] else 1.,age=.45 if C['w'] else .55,muscle=.5 if C['w'] else .62,weight=.45,height=.5 if C['w'] else .6,proportions=.75,african=.3,asian=.15,caucasian=.55).items():P.set_value(k,v,entity_reference=b)
    T.reapply_macro_details(b);rig=H.add_builtin_rig(b,'default');S=bpy.context.scene;END=198
    col=b.copy();col.data=b.data.copy()
    # bake the shape before cutting the helpers away
    if b.data.shape_keys:
        dg=bpy.context.evaluated_depsgraph_get();sk=b.shape_key_add(name='mix',from_mix=True);co=np.empty(len(b.data.vertices)*3,np.float32);sk.data.foreach_get('co',co);col.shape_key_clear();col.data.vertices.foreach_set('co',co)
    S.collection.objects.link(col);col.name='collider';hg=col.vertex_groups['HelperGeometry'].index;jc=col.vertex_groups['JointCubes'].index
    bad=[v.index for v in col.data.vertices if any(g.group in(hg,jc) and g.weight>.5 for g in v.groups)];bm=bmesh.new();bm.from_mesh(col.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.verts[i] for i in bad],context='VERTS');bm.to_mesh(col.data);bm.free()
    b.hide_viewport=True;col.modifiers.new('c','COLLISION');col.collision.thickness_outer=.008;col.collision.cloth_friction=8;col.collision.damping=.6
    PB=rig.pose.bones;A0,LN,BL=100,96,14;TR={}
    def rot(bn,ax,deg):
        p=PB[bn];bpy.context.view_layer.update();h=p.head.copy();A={'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[ax];p.matrix=Matrix.Translation(h)@Matrix.Rotation(R(deg),4,Vector(A))@Matrix.Translation(-h)@p.matrix;bpy.context.view_layer.update()
    def key(f):
        for p in PB:p.rotation_mode='QUATERNION';p.keyframe_insert('rotation_quaternion',frame=f)
    def ang(s):a=PB['upperarm01.'+s].head;w=PB['wrist.'+s].head;return math.degrees(math.atan2(w.z-a.z,abs(w.x-a.x)))
    aL,aR=ang('L'),ang('R');rot('upperarm01.L','y',aL);rot('upperarm01.R','y',-aR);key(1);key(14);sh=PB['upperarm01.L'].head.copy();wr=PB['wrist.L'].head.copy();knee=PB['lowerleg01.L'].head.z;hd=PB['head'].head.copy()
    if C.get('floor')=='knee':
        for q in C['pose'][:4]:rot(*q)
        key(2);key(14);C['pose']=C['pose'][4:]
    for q in C['pose']:rot(*q)
    key(42);base={p.name:p.rotation_quaternion.copy() for p in PB}
    for f in range(46,END+6,3):
        for p in PB:p.rotation_quaternion=base[p.name]
        g=min(1,(f-42)/26)
        for bn,ax,am,k_,ph in MOVE[name]:rot(bn,ax,am*g*math.sin(2*math.pi*k_*(f-A0)/LN+ph))
        key(f)
    S.frame_set(1)
    k=sh.x/.216;c=.017;top=sh.z+(.150 if name=='woman' else .115)*k;hem=C['hem'] if C.get('floor')!='knee' else knee-.02;W=.36*k;sl=C.get('sleeve') or wr.x-.02;sh_=.235*k;neck=.10
    def inside(x,z):
        ax=abs(x)
        if ax<neck and z>top-.05*(1-(ax/neck)**2)-.004:return False
        if ax<=W+.13*(top-z)/top+(.10 if C.get('floor')=='knee' else 0)*(top-z)/top and hem<=z<=top:return True
        return ax<=sl and top-sh_-.10*max(0,(ax-W)/max(.05,sl-W))<=z<=top-.02*max(0,(ax-.15))
    nx=int(max(sl,.62)/c)+2;nz0,nz1=int(hem/c),int(top/c)+1;V=[];F=[];Ed=[];ids=[{},{}]
    for s,y in((0,-.21),(1,.19)):
        for i in range(-nx,nx+1):
            for q in range(nz0,nz1+1):
                if inside(i*c,q*c):ids[s][(i,q)]=len(V);V.append((i*c,y,q*c))
        I=ids[s]
        for(i,q),a in I.items():
            t=[(i+1,q),(i+1,q+1),(i,q+1)]
            if all(x in I for x in t):f=[a]+[I[x] for x in t];F.append(f if s==0 else f[::-1])
    used=set(v for f in F for v in f);I=ids[0];edge=lambda i,q:sum((i+d,q+e) in I for d in(-1,0,1) for e in(-1,0,1))<9
    for(i,q),a in I.items():
        if a not in used or not edge(i,q):continue
        x,z=i*c,q*c
        if abs(x)>sl-1.6*c or z<hem+1.6*c or abs(x)<neck+.4*c and z>top-.075:continue
        if ids[1].get((i,q)) in used:Ed.append((a,ids[1][(i,q)]))
    m=bpy.data.meshes.new('robe');m.from_pydata(V,Ed,F);robe=bpy.data.objects.new('robe',m);S.collection.objects.link(robe);bm=bmesh.new();bm.from_mesh(m);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(m);bm.free()
    def cloth(o,mass,bend,dist,q=7):
        cl=o.modifiers.new('cloth','CLOTH');s=cl.settings;s.quality=q;s.mass=mass;s.tension_stiffness=s.compression_stiffness=22;s.shear_stiffness=8;s.bending_stiffness=bend;s.air_damping=1.2;x=cl.collision_settings;x.collision_quality=3;x.distance_min=dist;x.use_self_collision=True;x.self_distance_min=.004;x.self_friction=6;cl.point_cache.frame_end=END;return s
    s=cloth(robe,.32,.35,.007);s.use_sewing_springs=True;s.sewing_force_max=30;w=s.effector_weights;w.gravity=0;w.keyframe_insert('gravity',frame=1);w.keyframe_insert('gravity',frame=13);w.gravity=1;w.keyframe_insert('gravity',frame=18)
    obs=[robe]
    if C['cape']!='none':
        ve=C['cape']=='veil';c2=.021;mw,mh=(1.1,1.0) if ve else (1.16,1.42);V=[];F=[];nx=int(mw/c2);nz=int(mh/c2);pin=[]
        for q in range(nz+1):
            for i in range(nx+1):
                u=i/nx*2-1;v=q/nz
                if ve:
                    # over the crown and down round the shoulders: a sheet laid on the head
                    a=u*1.9;r=.02+min(1,v*4)*.13+max(0,v-.25)*.30;x=r*math.sin(a);y=r*1.05*math.cos(a)+.015;z=hd.z+.235*k-.02-.20*min(1,v*4)**2-max(0,v-.25)*.95
                    V.append((x,y,z))
                    if v<.10 or(v<.24 and abs(u)>.8):pin.append((len(V)-1,1.))
                else:
                    r=.225+.02*abs(u);a=u*1.75;x=r*math.sin(a)*1.02;y=r*.62*math.cos(a)*.95+.01;z=sh.z+.135-.055*abs(math.sin(a))**2-v*mh;g=1+.30*v;V.append((x*g*k,(y*g if y>0 else y*(1+.25*v))+.015,z))
                    if q<=1:pin.append((len(V)-1,1.))
                    elif q==2:pin.append((len(V)-1,.5))
                if q<nz and i<nx:a0=q*(nx+1)+i;F.append((a0,a0+nx+1,a0+nx+2,a0+1))
        m=bpy.data.meshes.new('mantle');m.from_pydata(V,[],F);man=bpy.data.objects.new('mantle',m);S.collection.objects.link(man);g=man.vertex_groups.new(name='pin')
        for i,w in pin:g.add([i],w,'REPLACE')
        am=man.modifiers.new('a','ARMATURE');am.object=rig;man.vertex_groups.new(name='head' if ve else 'spine01').add(range(len(V)),1,'REPLACE');s=cloth(man,.3 if not ve else .2,.9 if not ve else .3,.009);s.vertex_group_mass='pin';s.pin_stiffness=1;obs.append(man);robe.modifiers.new('c','COLLISION');robe.collision.thickness_outer=.008;robe.collision.cloth_friction=10
    fz=knee-.075 if C.get('floor')=='knee' else 0;bpy.ops.mesh.primitive_plane_add(size=8,location=(0,0,fz));fl=bpy.context.object;fl.modifiers.new('c','COLLISION');fl.collision.cloth_friction=20
    wx,wy=C['wind'];S.gravity=(0,0,-9.81);S.keyframe_insert('gravity',frame=30)
    for f in range(46,END+30,5):
        a=f*.21;a=2*math.pi*(f-A0)/LN;S.gravity=(wx*(1+.5*math.sin(2*a)+.25*math.sin(5*a)),wy*(1+.5*math.sin(3*a+1)),-9.4+.18*wx*math.sin(4*a));S.keyframe_insert('gravity',frame=f)
    if C.get('belt'):
        pass
    S.frame_end=END;A0,LN,BL=100,96,14;Q={}
    for f in range(1,A0+LN):
        S.frame_set(f)
        if f>=A0-BL:
            dg=bpy.context.evaluated_depsgraph_get()
            
            for x in obs+([col] if f>=A0 and (f-A0)%4==0 else []):e=x.evaluated_get(dg).data;a=np.empty(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',a);Q[(x.name,f)]=a
            if f>=A0 and (f-A0)%4==0:
                fd=(PB['head'].matrix.to_3x3()@PB['head'].bone.matrix_local.to_3x3().inverted())@Vector((0,-1,0));TR.setdefault('face',[]).append(fd[:]);TR.setdefault('head',[]).append((PB['head'].matrix@Vector((0,.08,0)))[:])
                for h_ in 'LR':TR.setdefault('hand'+h_,[]).append(PB['finger3-1.'+h_].head[:])
    S.frame_set(A0);dg=bpy.context.evaluated_depsgraph_get();new=[]
    for x in obs+[col]:me=bpy.data.meshes.new_from_object(x.evaluated_get(dg));o=bpy.data.objects.new('F_'+x.name,me);S.collection.objects.link(o);new.append(o)
    L={}
    for n in[x.name for x in obs]:
        out=[]
        for i in range(LN):
            a=Q[(n,A0+i)]
            if i>=LN-BL:w=(i-(LN-BL)+1)/(BL+1);w=w*w*(3-2*w);a=a*(1-w)+Q[(n,A0+i-LN)]*w
            out.append(a)
        L[n]=np.stack(out[::4])
    L['collider']=np.stack([Q[('collider',A0+i)] for i in range(0,LN,4)])
    hm=PB['head'].matrix;fd=(PB['head'].matrix.to_3x3()@PB['head'].bone.matrix_local.to_3x3().inverted())@Vector((0,-1,0));os.makedirs('cast2',exist_ok=True)
    np.savez(f'cast2/{name}.npz',**{k:np.array(v) for k,v in TR.items()},floor=fz,**L);bpy.data.libraries.write(os.path.abspath(f'cast2/{name}.blend'),set(new));e=robe.evaluated_get(dg).data
    print('CAST',name,'robe top %.2f'%max(v.co.z for v in e.vertices),'shoulder %.2f'%sh.z,'face',[round(x,2) for x in fd],flush=True)
main(sys.argv[1])
