import bpy,math,os,sys,time
from mathutils import Matrix,Vector
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('human.blend'))
S=bpy.context.scene;body=[o for o in S.objects if o.type=='MESH'][0];rig=[o for o in S.objects if o.type=='ARMATURE'][0]
END=int(sys.argv[1]) if len(sys.argv)>1 else 110
# a clean body for the cloth to touch: no helper shapes
col=body.copy();col.data=body.data.copy();S.collection.objects.link(col);col.name='collider'
hg=col.vertex_groups['HelperGeometry'].index;jc=col.vertex_groups['JointCubes'].index
bad=[v.index for v in col.data.vertices if any(g.group in(hg,jc) and g.weight>.5 for g in v.groups)]
import bmesh
bm=bmesh.new();bm.from_mesh(col.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.verts[i] for i in bad],context='VERTS');bm.to_mesh(col.data);bm.free();print('collider',len(col.data.vertices))
col.modifiers.new('c','COLLISION');col.collision.thickness_outer=.008;col.collision.cloth_friction=8;col.collision.damping=.6
bpy.context.view_layer.objects.active=rig
PB=rig.pose.bones
def rot(b,ax,deg):
    p=PB[b];bpy.context.view_layer.update();h=p.head.copy();p.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,Vector(ax))@Matrix.Translation(-h)@p.matrix;bpy.context.view_layer.update()
def key(f):
    for p in PB:p.rotation_mode='QUATERNION';p.keyframe_insert('rotation_quaternion',frame=f)
def ang(s):
    a=PB['upperarm01.'+s].head;w=PB['wrist.'+s].head;return math.degrees(math.atan2(w.z-a.z,abs(w.x-a.x)))
aL,aR=ang('L'),ang('R');print('arm angles',aL,aR,'shoulder z',PB['upperarm01.L'].head,'wrist',PB['wrist.L'].head,'neck',PB['neck01'].head)
rot('upperarm01.L',(0,1,0),aL);rot('upperarm01.R',(0,1,0),-aR);print('T pose',ang('L'),ang('R'));key(1);key(14)
sh=PB['upperarm01.L'].head.copy();wr=PB['wrist.L'].head.copy();nk=PB['neck01'].head.copy();hipz=PB['upperleg01.L'].head.z
# the acting pose: right hand reaching out, left arm at rest, a slow step
rot('upperarm01.L',(0,1,0),66);rot('lowerarm01.L',(1,0,0),-22)
rot('upperarm01.R',(0,1,0),-14);rot('upperarm01.R',(0,0,1),30);rot('lowerarm01.R',(0,0,1),14)
rot('upperleg01.R',(1,0,0),-11);rot('foot.R',(1,0,0),11);rot('upperleg01.L',(1,0,0),8);rot('lowerleg01.L',(1,0,0),4);rot('foot.L',(1,0,0),-10);rot('neck01',(0,0,1),14);rot('head',(0,0,1),14);rot('head',(1,0,0),6)
key(42)
# ---- robe pattern: two T shapes, sewn along the edges ----
c=.017;top=sh.z+.115;hem=.10;W=.36;sl=wr.x-.02;sh_=.235;neck=.10
def inside(x,z):
    ax=abs(x)
    if ax<neck and z>top-.05*(1-(ax/neck)**2)-.004:return False
    if ax<=W+.13*(top-z)/top and hem<=z<=top:return True
    return ax<=sl and top-sh_-.10*max(0,(ax-W)/(sl-W))<=z<=top-.02*max(0,(ax-.15))
nx=int(sl/c)+2;nz0,nz1=int(hem/c),int(top/c)+1
V=[];F=[];Ed=[];ids=[{},{}]
for s,y in((0,-.21),(1,.19)):
    for i in range(-nx,nx+1):
        for k in range(nz0,nz1+1):
            if inside(i*c,k*c):ids[s][(i,k)]=len(V);V.append((i*c,y,k*c))
    I=ids[s]
    for(i,k),a in I.items():
        q=[(i+1,k),(i+1,k+1),(i,k+1)]
        if all(t in I for t in q):
            f=[a]+[I[t] for t in q];F.append(f if s==0 else f[::-1])
used=set(v for f in F for v in f);I=ids[0]
def edge(i,k):return sum((i+d,k+e) in I for d in(-1,0,1) for e in(-1,0,1))<9
for(i,k),a in I.items():
    if a not in used or not edge(i,k):continue
    x,z=i*c,k*c;cuff=abs(x)>sl-1.6*c;he=z<hem+1.6*c;ne=abs(x)<neck+.4*c and z>top-.075
    if cuff or he or ne:continue
    if ids[1].get((i,k)) in used:Ed.append((a,ids[1][(i,k)]))
m=bpy.data.meshes.new('robe');m.from_pydata(V,Ed,F);m.validate();robe=bpy.data.objects.new('robe',m);S.collection.objects.link(robe)
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(m);bm.free();print('robe verts',len(m.vertices),'sewn',len(Ed))
cl=robe.modifiers.new('cloth','CLOTH');s=cl.settings;s.quality=7;s.mass=.32;s.tension_stiffness=s.compression_stiffness=22;s.shear_stiffness=8;s.bending_stiffness=.35;s.use_sewing_springs=True;s.sewing_force_max=30;s.air_damping=1.2
q=cl.collision_settings;q.collision_quality=3;q.distance_min=.007;q.use_self_collision=True;q.self_distance_min=.004;q.self_friction=6;cl.point_cache.frame_end=END
# ---- mantle: a heavy wool sheet pinned over the shoulders ----
c2=.021;mw,mh=1.16,1.42;V=[];F=[];nx=int(mw/c2);nz=int(mh/c2);pin=[]
for k in range(nz+1):
    for i in range(nx+1):
        u=i/nx*2-1;v=k/nz;r=.225+.02*abs(u);a=u*1.75;dr=.0
        # wraps from the front of one shoulder, round the back, to the front of the other
        x=r*math.sin(a)*1.02;y=r*.62*math.cos(a)*.95+.01;z=sh.z+.135-.055*abs(math.sin(a))**2-v*mh
        g=1+.30*v;V.append((x*g,(y*g if y>0 else y*(1+.25*v))+.015,z))
        if k<=1:pin.append((len(V)-1,1.))
        elif k==2:pin.append((len(V)-1,.5))
        if k<nz and i<nx:a0=k*(nx+1)+i;F.append((a0,a0+nx+1,a0+nx+2,a0+1))
m=bpy.data.meshes.new('mantle');m.from_pydata(V,[],F);man=bpy.data.objects.new('mantle',m);S.collection.objects.link(man);g=man.vertex_groups.new(name='pin')
for i,w in pin:g.add([i],w,'REPLACE')
# the pinned edge rides on the upper back
am=man.modifiers.new('a','ARMATURE');am.object=rig;sg=man.vertex_groups.new(name='spine01');sg.add(range(len(V)),1,'REPLACE')
cm=man.modifiers.new('cloth','CLOTH');s=cm.settings;s.quality=7;s.mass=.3;s.tension_stiffness=s.compression_stiffness=25;s.shear_stiffness=10;s.bending_stiffness=.9;s.vertex_group_mass='pin';s.pin_stiffness=1;s.air_damping=1.1
q=cm.collision_settings;q.collision_quality=3;q.distance_min=.009;q.use_self_collision=True;q.self_distance_min=.005;cm.point_cache.frame_end=END
robe.modifiers.new('c','COLLISION');robe.collision.thickness_outer=.008;robe.collision.cloth_friction=10
W_=cl.settings.effector_weights;W_.gravity=0;W_.keyframe_insert('gravity',frame=1);W_.keyframe_insert('gravity',frame=13);W_.gravity=1;W_.keyframe_insert('gravity',frame=18)
# steady sea wind with gusts: a sideways pull that rises and falls
S.gravity=(0,0,-9.81);S.keyframe_insert('gravity',frame=30)
for f in range(46,END+30,5):
    a=f*.21;S.gravity=(6.5+3.2*math.sin(a)+1.5*math.sin(a*2.3),4.6+2.4*math.sin(a*1.4+1),-8.2+1.2*math.sin(a*1.9));S.keyframe_insert('gravity',frame=f)
S.frame_end=END;t=time.time()
for f in range(1,END+1):
    S.frame_set(f)
    if f in(8,14,20,30) or f%20==0:
        e=robe.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;e2=man.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        b=lambda e:[round(x,2) for x in(min(v.co.x for v in e.vertices),max(v.co.x for v in e.vertices),min(v.co.y for v in e.vertices),max(v.co.y for v in e.vertices),min(v.co.z for v in e.vertices),max(v.co.z for v in e.vertices))];print(f,round(time.time()-t),b(e),b(e2),flush=True)
# a loop of meshes: the end is blended into what came before the start, so it repeats without a jump
import numpy as np
A0,LN,BL=68,48,16;P={}
def grab(f):
    S.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
    for x in(robe,man):
        e=x.evaluated_get(dg).data;a=np.empty(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',a);P[(x.name,f)]=a
for f in range(A0-BL,A0+LN):grab(f)
S.frame_set(A0);dg=bpy.context.evaluated_depsgraph_get();new=[]
for x in(robe,man,col):
    me=bpy.data.meshes.new_from_object(x.evaluated_get(dg));ob=bpy.data.objects.new('F_'+x.name,me);S.collection.objects.link(ob);new.append(ob)
L={}
for n in('robe','mantle'):
    out=[]
    for i in range(LN):
        a=P[(n,A0+i)]
        if i>=LN-BL:w=(i-(LN-BL)+1)/(BL+1);w=w*w*(3-2*w);a=a*(1-w)+P[(n,A0+i-LN)]*w
        out.append(a)
    L[n]=np.stack(out)
np.savez('loop.npz',**L);bpy.data.libraries.write(os.path.abspath('frozen.blend'),set(new));print('saved')
