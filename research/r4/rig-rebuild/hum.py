import bpy,json,math,bmesh,random
from mathutils import Vector,Matrix,Euler
from mathutils.bvhtree import BVHTree
from pathlib import Path
D=str(Path(__file__).resolve().parent.parent/'deps/makehuman/makehuman/data')+'/'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';return s
def obj(name,v,f,mat=None,smooth=True):
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.update();o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    if smooth:m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if mat:m.materials.append(mat)
    return o
def sel(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def human(targets):
    V=[];F=[];g=None
    for l in open(D+'3dobjs/base.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[0]=='g':g=l.split()[1]
        elif l[:2]=='f ' and g=='body':F.append([int(x.split('/')[0])-1 for x in l.split()[1:]])
    for t,w in targets.items():
        for l in open(D+'targets/macrodetails/'+t+'.target'):
            if l[0]=='#' or not l.strip():continue
            i,x,y,z=l.split();i=int(i);V[i][0]+=w*float(x);V[i][1]+=w*float(y);V[i][2]+=w*float(z)
    V=[Vector((x*.1,-z*.1,y*.1)) for x,y,z in V]
    sk=json.load(open(D+'rigs/default.mhskel'));J={k:sum((V[i] for i in ids),Vector())/len(ids) for k,ids in sk['joints'].items()}
    used=sorted({i for f in F for i in f});mp={i:k for k,i in enumerate(used)}
    low=min(V[i].z for i in used);off=Vector((0,0,-low))
    o=obj('body',[V[i]+off for i in used],[[mp[i] for i in f] for f in F])
    arm=bpy.data.armatures.new('rig');r=bpy.data.objects.new('rig',arm);bpy.context.collection.objects.link(r);sel(r);bpy.ops.object.mode_set(mode='EDIT')
    todo=dict(sk['bones'])
    for n,b in todo.items():
        e=arm.edit_bones.new(n);e.head=J[b['head']]+off;e.tail=J[b['tail']]+off
    for n,b in todo.items():
        if b['parent']:arm.edit_bones[n].parent=arm.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT')
    W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
    for n,p in W.items():
        vg=o.vertex_groups.new(name=n)
        for i,w in p:
            if i in mp:vg.add([mp[i]],w,'REPLACE')
    m=o.modifiers.new('a','ARMATURE');m.object=r;return o,r
def rot(r,bone,axis,deg):
    """turn a bone about a world axis through its own head"""
    pb=r.pose.bones[bone];bpy.context.view_layer.update();h=pb.head.copy();R=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-h);pb.matrix=R@pb.matrix;bpy.context.view_layer.update()
def apply(o):
    sel(o)
    for m in list(o.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
def mat(name,col,rough=.9,noise=None,bump=0,scale=60,sss=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=next(x for x in n if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.2
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.02,.008,.004)
    if noise:
        t=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=6;c=n.new('ShaderNodeMix');c.data_type='RGBA';l.new(t.outputs['Object'],x.inputs['Vector']);l.new(x.outputs[0],c.inputs[0]);c.inputs[6].default_value=(*col,1);c.inputs[7].default_value=(*noise,1);l.new(c.outputs[2],b.inputs['Base Color'])
        if bump:
            p=n.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.004;l.new(x.outputs[0],p.inputs['Height']);l.new(p.outputs[0],b.inputs['Normal'])
    return m
def tube(path,rad,seg=28,squash=1.0):
    """closed tube along points"""
    V=[];F=[];n=len(path)
    for i,p in enumerate(path):
        d=(path[min(i+1,n-1)]-path[max(i-1,0)]).normalized();a=d.cross(Vector((0,1,0)));a=a.normalized() if a.length>.05 else Vector((1,0,0));b=d.cross(a).normalized()
        for k in range(seg):
            t=k/seg*2*math.pi;V.append(p+a*math.cos(t)*rad[i]+b*math.sin(t)*rad[i]*squash)
    for i in range(n-1):
        for k in range(seg):F.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    F.append(tuple(range(seg))[::-1]);F.append(tuple((n-1)*seg+k for k in range(seg)));return V,F
def ring(o,z,pad,seg=48,inc=lambda p:True,h=.03):
    """radius of a mesh around its centre at one height"""
    P=[o.matrix_world@v.co for v in o.data.vertices];P=[p for p in P if abs(p.z-z)<h and inc(p)];c=Vector((sum(p.x for p in P)/len(P),sum(p.y for p in P)/len(P),z));R=[]
    for k in range(seg):
        a=k/seg*2*math.pi;d=Vector((math.cos(a),math.sin(a),0));R.append(max((p-c).dot(d) for p in P)+pad)
    return c,R
def cloth(o,frames,mass=.3,stiff=12,bend=.4,pin=None,shrink=None,air=1.0,quality=7,wind=None,selfc=False):
    sel(o);m=o.modifiers.new('c','CLOTH');s=m.settings;s.quality=quality;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.5;s.bending_stiffness=bend;s.air_damping=air
    if pin:s.vertex_group_mass=pin
    if shrink:s.vertex_group_shrink=shrink[0];s.shrink_max=shrink[1];s.shrink_min=0
    m.collision_settings.distance_min=.008;m.collision_settings.use_self_collision=selfc;m.collision_settings.self_distance_min=.006
    m.point_cache.frame_start=1;m.point_cache.frame_end=frames;sc=bpy.context.scene
    for f in range(1,frames+1):sc.frame_set(f)
    bpy.ops.object.modifier_apply(modifier=m.name)
def collide(o,t=.012):
    sel(o);o.modifiers.new('k','COLLISION');o.collision.thickness_outer=t;o.collision.cloth_friction=12
def finish(o,sub=1,thick=.006):
    if thick:x=o.modifiers.new('s','SOLIDIFY');x.thickness=thick;x.offset=1
    if sub:x=o.modifiers.new('b','SUBSURF');x.levels=x.render_levels=sub
def camera(cx,cz,size,res=512,dist=8):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=size;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=(cx,-dist,cz+dist*.07);o.rotation_euler=(math.radians(90)-math.atan(.07),0,0);s.camera=o;s.render.resolution_x=s.render.resolution_y=res;s.render.film_transparent=True;return o
def light(up=.9,flat=.55):
    """soft sky light: brighter from above, so folds and undersides shade themselves"""
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=next(x for x in n if x.type=='BACKGROUND');g=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=-1;r.inputs[2].default_value=1;r.inputs[3].default_value=flat*.5;r.inputs[4].default_value=flat+up;l.new(g.outputs['Generated'],x.inputs[0]);l.new(x.outputs[2],r.inputs[0]);l.new(r.outputs[0],bg.inputs[1]);bg.inputs[0].default_value=(1,1,1,1)
def render(path,samples=64,normal=True):
    s=bpy.context.scene;s.view_settings.view_transform='Standard';s.cycles.samples=samples;s.cycles.use_denoising=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    s.render.filepath=path;bpy.ops.render.render(write_still=True)
    if normal:
        for o in bpy.data.objects:
            for x in [x for x in o.modifiers if x.type=='PARTICLE_SYSTEM']:o.modifiers.remove(x)
        m=bpy.data.materials.new('N');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();g=n.new('ShaderNodeNewGeometry');v=n.new('ShaderNodeVectorTransform');v.vector_type='NORMAL';v.convert_from='WORLD';v.convert_to='CAMERA';a=n.new('ShaderNodeVectorMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=(.5,.5,-.5);a.inputs[2].default_value=(.5,.5,.5);e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs['Normal'],v.inputs[0]);l.new(v.outputs[0],a.inputs[0]);l.new(a.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0])
        vl=bpy.context.view_layer;vl.material_override=m;s.view_settings.view_transform='Raw';s.cycles.samples=min(16,max(4,samples//2));s.cycles.use_denoising=False;s.render.filepath=path.replace('.png','_n.png');bpy.ops.render.render(write_still=True);vl.material_override=None
MALE={'caucasian-male-young':.45,'african-male-young':.35,'asian-male-young':.2,'universal-male-young-averagemuscle-averageweight':1}
def bone(r,b,t=0):
    p=r.pose.bones[b];return (r.matrix_world@(p.head.lerp(p.tail,t))).copy()
def robe(o,r,m,length=.12,flare=.17,sleeve=1.0,frames=45,belt=True,beltmat=None,vox=.012,wind=None,pad=.03,wide=1.0):
    """a tunic built round the posed body, then left to fall as real cloth"""
    bod=o.data.vertices;arms={g.index for g in o.vertex_groups if any(k in g.name for k in('arm','wrist','finger','metacarpal','head','neck','jaw'))}
    dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);me=ev.to_mesh();torso=[]
    for v in bod:
        w=sum(g.weight for g in v.groups if g.group in arms);t=sum(g.weight for g in v.groups) or 1
        if w/t<.5:torso.append(me.vertices[v.index].co.copy())
    ev.to_mesh_clear();S=40;V=[];F=[];hip=bone(r,'upperleg01.L').z;sh=bone(r,'neck01').z
    zs=[length+(sh+.0-length)*i/30 for i in range(31)]
    keep=None
    for i,z in enumerate(zs):
        P=[p for p in torso if abs(p.z-z)<.035] or keep[0];c=Vector((sum(p.x for p in P)/len(P),sum(p.y for p in P)/len(P),z));keep=(P,)
        f=max(0,(hip+.05-z)/hip);base=Vector((0,.0,0))
        for k in range(S):
            a=k/S*2*math.pi;d=Vector((math.cos(a),math.sin(a),0));q=max((p-c).dot(d) for p in P)+pad
            if z<hip:q=max(q,.155)+flare*f*wide+.018*math.sin(a*7+1)*f*2
            V.append(c+d*q)
    n=len(zs)
    for i in range(n-1):
        for k in range(S):F.append((i*S+k,i*S+(k+1)%S,(i+1)*S+(k+1)%S,(i+1)*S+k))
    F.append(tuple(range(S))[::-1]);F.append(tuple((n-1)*S+k for k in range(S)));g=obj('robe',V,F,m)
    parts=[g];ends=[]
    for s in 'LR':
        a=[bone(r,'shoulder01.'+s,.6),bone(r,'upperarm01.'+s,.3),bone(r,'upperarm02.'+s,.6),bone(r,'lowerarm01.'+s,.1),bone(r,'lowerarm01.'+s,.8),bone(r,'lowerarm02.'+s,.75)]
        k=[.105,.10,.085,.09,.10,.115];nk=max(2,round(len(a)*sleeve));a=a[:nk];V,F=tube(a,[x*(1 if i<3 else sleeve) for i,x in enumerate(k[:nk])],24);parts.append(obj('sl',V,F,m));ends.append((a[-1],(a[-1]-a[-2]).normalized()))
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:p.select_set(True)
    bpy.context.view_layer.objects.active=g;bpy.ops.object.join();x=g.modifiers.new('r','REMESH');x.mode='VOXEL';x.voxel_size=vox;x.use_smooth_shade=True;bpy.ops.object.modifier_apply(modifier='r')
    bm=bmesh.new();bm.from_mesh(g.data);kill=[]
    for f in bm.faces:
        c=f.calc_center_median()
        if c.z<length+vox*1.2 and f.normal.z<-.5:kill.append(f)
        elif c.z>sh-.012 and f.normal.z>.5 and (c.xy-bone(r,'neck01').xy).length<.11:kill.append(f)
        else:
            for e,d in ends:
                if (c-e).length<.16 and (c-e).dot(d)>-vox*.8 and f.normal.dot(d)>.4:kill.append(f);break
    bmesh.ops.delete(bm,geom=kill,context='FACES')
    for v in bm.verts:
        if v.co.z<hip:
            k=(hip-v.co.z)/hip;a=math.atan2(v.co.y,v.co.x);v.co.xy*=1+.02*math.sin(a*11+2)*k
    bm.to_mesh(g.data);bm.free();g.data.polygons.foreach_set('use_smooth',[True]*len(g.data.polygons))
    vg=g.vertex_groups.new(name='pin');sg=g.vertex_groups.new(name='waist');bz=hip+.10
    for v in g.data.vertices:
        d=min((v.co-bone(r,'shoulder01.'+s,.9)).length for s in 'LR');w=max(0,1-d/.13)
        if v.co.z>sh-.05:w=max(w,.6)
        if w>0:vg.add([v.index],min(1,w),'REPLACE')
        if belt:
            w=max(0,1-abs(v.co.z-bz)/.05)
            if w>0 and abs(v.co.x-bone(r,'spine05').x)<.24:sg.add([v.index],w,'REPLACE')
    if wind:
        bpy.ops.object.effector_add(type='WIND',location=(0,0,1));e=bpy.context.object;e.rotation_euler=wind[1];e.field.strength=wind[0];e.field.noise=1.5
    cloth(g,frames,pin='pin',shrink=('waist',.42) if belt else None,bend=.25);return g,bz
def beltring(g,z,m,thick=.02,h=.026,ctr=None):
    c,R=ring(g,z,.003,64,(lambda p:(p.xy-ctr.xy).length<.205) if ctr else (lambda p:True),.02);V=[];F=[];S=64;prof=[(0,-h),(thick*.6,-h*.8),(thick*.75,0),(thick*.6,h*.8),(0,h),(-.03,0)]
    R=[sum(R[(k+j)%S] for j in(-1,0,1))/3 for k in range(S)]
    for k in range(S):
        a=k/S*2*math.pi;d=Vector((math.cos(a),math.sin(a),0))
        for x,y in prof:V.append(c+d*(R[k]+x)+Vector((0,0,y+.008*math.sin(a*2))))
    n=len(prof)
    for k in range(S):
        for j in range(n):F.append((k*n+j,((k+1)%S)*n+j,((k+1)%S)*n+(j+1)%n,k*n+(j+1)%n))
    return obj('belt',V,F,m)
def sheet(w,h,res,loc,m,shift=(0,0)):
    nx=round(w/res);ny=round(h/res);V=[Vector(((i/nx-.5)*w+shift[0],(j/ny-.5)*h+shift[1],0))+Vector(loc) for j in range(ny+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];return obj('sheet',V,F,m)
def turn(objs,deg):
    M=Matrix.Rotation(math.radians(deg),4,'Z')
    for o in objs:o.matrix_world=M@o.matrix_world
def bake(o,r):
    apply(o);bpy.data.objects.remove(r) if False else None
def crook(top,m,bottom=0.0,lean=Vector((0,0,0))):
    """shaft through the hand, ending in a hook"""
    P=[Vector((top.x,top.y,bottom))+lean*0,];z=1.78
    P=[Vector((top.x,top.y,bottom+ (z-bottom)*i/12)) for i in range(13)];R=[.014]*13
    for i in range(1,17):
        a=math.pi*(1-i/12);P.append(Vector((top.x,top.y,z))+Vector((.075+.075*math.cos(a),0,.085*math.sin(a) if i<=12 else .085*math.sin(a)*.6)));R.append(.014-.0003*i)
    V,F=tube(P,R,12);return obj('crook',V,F,m)

def scarf(o,r,m,w=.86,h=.98,back=.12,frames=55,res=.014,colliders=(),bend=.15,crown=.05):
    """a cloth laid on the crown of the head and left to fall"""
    top=max((v.co for v in o.data.vertices),key=lambda c:c.z).copy();sc=sheet(w,h,res,(top.x,top.y+back,top.z+.016),m);vg=sc.vertex_groups.new(name='pin')
    for v in sc.data.vertices:
        d=(v.co.xy-top.xy).length
        if d<crown:vg.add([v.index],1-d/crown*.6,'REPLACE')
    cloth(sc,frames,mass=.2,bend=bend,stiff=10,pin='pin');z=[v.co.z for v in sc.data.vertices];print('scarf z',min(z),max(z));return sc,top
def band(sc,top,drop,m,rad=.012,tilt=.02):
    z=top.z-drop;c,R=ring(sc,z,.0,48,lambda p:(p.xy-top.xy).length<.17,.02);V=[];F=[];R=[(R[k-1]+R[k]+R[(k+1)%48])/3 for k in range(48)]
    for k in range(48):
        a=k/48*2*math.pi;d=Vector((math.cos(a),math.sin(a),0))
        for q in range(8):t=q/8*2*math.pi;V.append(c+d*(R[k]+.003+rad*math.cos(t))+Vector((0,0,rad*1.2*math.sin(t)-tilt*math.sin(a))))
    for k in range(48):
        for q in range(8):F.append((k*8+q,((k+1)%48)*8+q,((k+1)%48)*8+(q+1)%8,k*8+(q+1)%8))
    return obj('band',V,F,m)

def wool(centers,m,n=700,size=(.028,.05),vox=.011,seed=1):
    """fleece: many small lumps over a body made of soft balls, fused into one surface"""
    rn=random.Random(seed);bm=bmesh.new()
    def ball(c,r,sub=2):
        bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1,matrix=Matrix.Translation(c)@Matrix.Diagonal((*r,1)))
    for c,q in centers:ball(Vector(c),(q,q,q) if isinstance(q,(int,float)) else q,3)
    for i in range(n):
        c,q=rn.choice(centers);q=(q,q,q) if isinstance(q,(int,float)) else q;d=Vector((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized();p=Vector(c)+Vector((d.x*q[0],d.y*q[1],d.z*q[2]))
        if all(sum(((p[k]-Vector(c2)[k])/((q2,q2,q2) if isinstance(q2,(int,float)) else q2)[k])**2 for k in range(3))>.86 for c2,q2 in centers):t=rn.uniform(*size);ball(p,(t,t,t*.85),1)
    me=bpy.data.meshes.new('wool');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('wool',me);bpy.context.collection.objects.link(o);sel(o);x=o.modifiers.new('r','REMESH');x.mode='VOXEL';x.voxel_size=vox;x.use_smooth_shade=True;bpy.ops.object.modifier_apply(modifier='r')
    t=bpy.data.textures.new('n','CLOUDS');t.noise_scale=.035;t.noise_depth=3;x=o.modifiers.new('d','DISPLACE');x.texture=t;x.strength=.02;x=o.modifiers.new('sm','SMOOTH');x.iterations=2;o.data.materials.append(m);return o
def ell(name,c,r,m,rotm=None,sub=3):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1,matrix=Matrix.Translation(Vector(c))@(rotm or Matrix.Identity(4))@Matrix.Diagonal((*r,1)));me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def fuse(objs,vox,m,smooth=4):
    bpy.ops.object.select_all(action='DESELECT')
    for p in objs:p.select_set(True)
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.join();g=objs[0];x=g.modifiers.new('r','REMESH');x.mode='VOXEL';x.voxel_size=vox;x.use_smooth_shade=True;x=g.modifiers.new('s','SMOOTH');x.iterations=smooth;g.data.materials.clear();g.data.materials.append(m);return g
def sheep(fl,dk,k=1.0,graze=0,seed=1,legs=True,lie=None):
    """side view, head toward +x, feet at z=0, about 1 m long"""
    C=[((0,0,.47),(.29,.215,.215)),((.20,0,.50),(.19,.19,.20)),((-.22,0,.49),(.20,.205,.205)),((.34,0,.62 if not graze else .47),(.125,.12,.16)),((.41,0,.72) if not graze else (.43,0,.38),(.085,.08,.10))];out=[wool(C,fl,1500,(.016,.030),.0095,seed)]
    h=Vector((.52,-.02,.80)) if not graze else Vector((.56,-.02,.22));a=math.radians(28 if not graze else 72);R=Matrix.Rotation(a,4,'Y');hd=[ell('h',h,(.115,.062,.072),dk,R),ell('m',h+R.to_3x3()@Vector((.085,0,-.012)),(.055,.044,.046),dk,R),ell('n',(h+Vector((.38,0,.64 if not graze else .45)))/2,(.07,.055,.08),dk)]
    head=fuse(hd,.008,dk);out.append(head);top=h+R.to_3x3()@Vector((-.055,0,.05))
    for s in(-1,1):out.append(ell('ear',top+Vector((-.01,s*.085,-.01)),(.026,.062,.014),dk,Matrix.Rotation(s*.45,4,'X')))
    out.append(wool([(top+Vector((-.035,0,.012)),(.062,.055,.045))],fl,60,(.016,.028),.008,seed+5));ey=h+R.to_3x3()@Vector((.02,-.058,.016));out.append(ell('eye',ey,(.011,.008,.011),mat('eye',(.004,.003,.003),.15)))
    if legs:
        for i,(x,y) in enumerate(((.24,-.09),(.17,.09),(-.25,-.09),(-.33,.09))):
            V,F=tube([Vector((x,y,.36)),Vector((x+(-.012 if i>1 else .004),y,.24)),Vector((x+(-.03 if i>1 else .008),y,.17)),Vector((x-(.01 if i>1 else 0),y,.06)),Vector((x,y,.035)),Vector((x+.012,y,.0))],[.052,.034,.025,.0175,.022,.027],14);out.append(obj('leg',V,F,dk))
    for o in out:apply(o);o.data.transform(Matrix.Scale(k,4))
    return out
def place(objs,loc,rz=0,flip=False):
    M=Matrix.Translation(Vector(loc))@Matrix.Rotation(math.radians(rz),4,'Z')
    for o in objs:o.data.transform(M);o.data.update()
def hair(o,r,m,puff=.022,back=.02,low=-.03):
    hd=bone(r,'head',.55);bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update();kill=[v for v in bm.verts if not(v.co.z>hd.z+low+max(0,(hd.y-.02-v.co.y))*1.2 and (v.co-hd).length<.2)];bmesh.ops.delete(bm,geom=kill,context='VERTS')
    for v in bm.verts:v.co+=v.normal*puff
    me=bpy.data.meshes.new('hair');bm.to_mesh(me);bm.free();h=bpy.data.objects.new('hair',me);bpy.context.collection.objects.link(h);me.materials.clear();me.materials.append(m);x=h.modifiers.new('s','SUBSURF');x.levels=x.render_levels=2;t=bpy.data.textures.new('hn','CLOUDS');t.noise_scale=.018;x=h.modifiers.new('d','DISPLACE');x.texture=t;x.strength=.03;return h
def grip(r,s,sign):
    for n in list(r.pose.bones.keys()):
        if n.startswith('finger') and n.endswith('.'+s):rot(r,n,'Z',sign*(38 if not n.startswith('finger1') else -14))

def fuzz(o,m,n=9000,length=.03):
    """short curled strands over a fleece, for the colour picture only"""
    sel(o);o.modifiers.new('p','PARTICLE_SYSTEM');p=o.particle_systems[-1].settings;p.type='HAIR';p.count=n;p.hair_length=length;p.hair_step=4;p.root_radius=.7;p.tip_radius=.25;p.radius_scale=.004;p.child_type='INTERPOLATED';p.rendered_child_count=8;p.child_length=.9;p.roughness_2=.02;p.roughness_endpoint=.02;p.kink='CURL';p.kink_amplitude=.006;p.kink_frequency=3;p.material_slot=o.data.materials[0].name if o.data.materials else '';p.use_advanced_hair=True;p.brownian_factor=.01

# ---------------- Real View: the same figures, with real materials, hair and a light stage ----------------
import re,os,time,zlib
CLOTH=re.compile(r'^(n_)?(robe|sc|veil|cloak|cr|wool|cream|shd|t\d|b\d|j1|lin|linen|sail|st|cu|rug|rg|cl|mantle|gt2?|ephod|to_|cd|pp|sr|red|rd|girdle|wrap|white|mt)$');SKIN=re.compile(r'^(skin|sk)$');STONE=re.compile(r'^(pale|stone|marb|floor|plas|sand|mud|pa|pi|pl\d+|sto|gr|gry|hill|rock|r1|gv|under|roof|tk\d*|q|wh|pm|yl)$')
WOOD=re.compile(r'^(wood|wd2?|w2|pl|gate|cr_|lt|br_|dkw)$');FUR=re.compile(r'^(coat|cb|wo|de|gir|fleece|mane|hide)$')
def _pr(m):
    if not m or not m.node_tree:return None
    return next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
def _cols(m,b):
    c=tuple(b.inputs['Base Color'].default_value)[:3];k=b.inputs['Base Color'].links
    if k and k[0].from_node.type=='MIX':q=k[0].from_node;return tuple(q.inputs[6].default_value)[:3],tuple(q.inputs[7].default_value)[:3]
    return (c,tuple(x*.62 for x in c)) if not k else (None,None)
NOBR=False
def real(m,size,person):
    if m.get('rv'):return
    m['rv']=1;b=_pr(m)
    if not b:return
    n=m.name.split('.')[0];t=m.node_tree;L=t.links.new
    def N(ty,i=None,**k):
        x=t.nodes.new(ty)
        for a,v in k.items():setattr(x,a,v)
        for a,v in (i or {}).items():x.inputs[a].default_value=v
        return x
    if b.inputs['Metallic'].default_value>.3:
        g=N('ShaderNodeNewGeometry');z=N('ShaderNodeTexNoise',{'Scale':9/size*2,'Detail':10,'Roughness':.7});L(g.outputs['Position'],z.inputs[0]);r=N('ShaderNodeMapRange',{1:.3,2:.7,3:.22,4:.55});L(z.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
        c=tuple(b.inputs['Base Color'].default_value)[:3];b.inputs['Base Color'].default_value=(c[0]*.86,c[1]*.80,c[2]*.72,1);b.inputs['Metallic'].default_value=1.;b.inputs['Specular IOR Level'].default_value=.5;return
    if b.inputs['Emission Strength'].default_value>.01:return
    c1,c2=_cols(m,b)
    if c1 is None:return
    m['c1']=c1;m['c2']=c2
    if STONE.match(n) and c1[2]<.75:c1=(min(1,c1[0]*1.05),c1[1]*.98,c1[2]*.84);c2=(c2[0]*1.03,c2[1]*.97,c2[2]*.84)
    kind='cloth' if CLOTH.match(n) else 'skin' if SKIN.match(n) else 'stone' if STONE.match(n) else 'wood' if WOOD.match(n) and c1[0]>c1[2]*1.5 else 'fur' if FUR.match(n) else 'plain'
    if n in('stone','sand','pl','wool','cream','st','rd','sc','pp','cl','cr') and False:pass
    if not person and n in('cream','wool'):kind='stone' if n=='cream' else 'fur'
    if n=='pl' and c1[0]<.4:kind='wood'
    g=N('ShaderNodeNewGeometry');tc=N('ShaderNodeTexCoord');P=tc.outputs['Object'];sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0])
    def noise(sc,det=8,ro=.62,v=None,dist=0.):x=N('ShaderNodeTexNoise',{'Scale':sc,'Detail':det,'Roughness':ro,'Distortion':dist});L(v or P,x.inputs[0]);return x.outputs[0]
    def rng(x,a,b_,c=0.,d=1.):r=N('ShaderNodeMapRange',{1:a,2:b_,3:c,4:d});L(x,r.inputs[0]);return r.outputs[0]
    def mix(f,a,b_,bl='MIX'):
        q=N('ShaderNodeMix',data_type='RGBA',blend_type=bl)
        if hasattr(f,'node'):L(f,q.inputs[0])
        else:q.inputs[0].default_value=f
        for k_,v in((6,a),(7,b_)):
            if hasattr(v,'node'):L(v,q.inputs[k_])
            else:q.inputs[k_].default_value=(*v,1)
        return q.outputs[2]
    def math_(op,a,b_,c=None):
        q=N('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b_,c)):
            if v is None:continue
            if hasattr(v,'node'):L(v,q.inputs[i])
            else:q.inputs[i].default_value=v
        return q.outputs[0]
    def bump(h,s,d,nn=None):
        q=N('ShaderNodeBump',{'Strength':s,'Distance':d});L(h,q.inputs['Height'])
        if nn:L(nn,q.inputs['Normal'])
        return q.outputs[0]
    for lk in list(b.inputs['Normal'].links):t.links.remove(lk)
    lum=lambda c:c[0]*.3+c[1]*.6+c[2]*.1
    ds=lambda c,s,v=1.:tuple(max(0,(lum(c)+(x-lum(c))*s)*v) for x in c)
    u=size
    if kind=='cloth':
        a,d=ds(c1,.80,1.02),ds(c1,.72,.60);f=rng(noise(5,6,.7),.32,.68);col=mix(f,d,a);col=mix(rng(noise(60,4,.7),.3,.7,0,.35),col,ds(c1,.6,1.25))
        if person:col=mix(rng(math_('ADD',sp.outputs[2],math_('MULTIPLY',noise(7,6),-.35)),.30,-.18,0,.72),col,(.21,.145,.088))
        L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.94;b.inputs['Sheen Weight'].default_value=.22;b.inputs['Sheen Roughness'].default_value=.6;b.inputs['Specular IOR Level'].default_value=.12
        mp=N('ShaderNodeMapping',{'Scale':(1,1,.38)});L(P,mp.inputs[0]);k=1 if person else 2/u;n1=bump(noise(9*k,7,.55,mp.outputs[0],.8),.55,.030/k);L(bump(noise(130*k,3,.6),.35,.004/k,n1),b.inputs['Normal'])
    elif kind=='skin':
        col=mix(rng(noise(14,8,.6),.35,.7),ds(c1,1.05,.62),ds(c1,1.05,.95));L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;b.inputs['Specular IOR Level'].default_value=.4;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.012,.004,.002);b.inputs['Subsurface Scale'].default_value=1;L(bump(noise(180,3),.25,.002),b.inputs['Normal'])
    elif kind=='stone':
        big=noise(5/u,6,.65);x_=math_('ADD',sp.outputs[0],math_('MULTIPLY',sp.outputs[1],.77));cb=N('ShaderNodeCombineXYZ');L(x_,cb.inputs[0]);L(sp.outputs[2],cb.inputs[1]);wv=N('ShaderNodeVectorMath',operation='ADD');sw=N('ShaderNodeVectorMath',operation='SCALE',i=None);nz=N('ShaderNodeTexNoise',{'Scale':18/u,'Detail':4});L(P,nz.inputs[0]);L(nz.outputs[1],sw.inputs[0]);sw.inputs['Scale'].default_value=.010*u;L(cb.outputs[0],wv.inputs[0]);L(sw.outputs[0],wv.inputs[1])
        flat=NOBR or n in('plas','pa','rock','hill','r1','sand','mud','gv','under','floor','roof','mt','gr','gry')
        br=N('ShaderNodeTexBrick',{'Scale':1.,'Mortar Size':.0011*u,'Mortar Smooth':.6,'Bias':0.,'Brick Width':.060*u,'Row Height':.026*u,'Color1':(.72,.72,.72,1),'Color2':(1.12,1.12,1.12,1),'Mortar':(.42,.42,.42,1)});L(wv.outputs[0],br.inputs[0])
        a,d=ds(c1,.92,.80),ds(c2,.95,.52);col=mix(rng(big,.34,.68),d,a);col=mix(rng(noise(40/u,5,.72),.35,.75,0,.5),col,ds(c1,.7,.42))
        if not flat:col=mix(.75,col,br.outputs[0],'MULTIPLY')
        ms=N('ShaderNodeMapping',{'Scale':(26/u,26/u,2.2/u)});L(P,ms.inputs[0]);col=mix(rng(noise(1.,6,.6,ms.outputs[0]),.52,.78,0,.55),col,ds(c2,.6,.34));col=mix(rng(math_('ADD',sp.outputs[2],math_('MULTIPLY',big,-.10*u)),.045*u,-.04*u,0,.6),col,(.16,.105,.062))
        ao=N('ShaderNodeAmbientOcclusion',{'Distance':.045*u});ao.samples=4;col=mix(rng(ao.outputs['AO'],.30,.95,.80,0),col,(.045,.030,.018));L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95 if n not in('marb','floor') else .55;b.inputs['Specular IOR Level'].default_value=.2
        h=noise(30/u,8,.68)
        if not flat:h=math_('MULTIPLY_ADD',br.outputs[1],-.55,h)
        L(bump(h,.75,.012*u),b.inputs['Normal'])
    elif kind=='wood':
        mp=N('ShaderNodeMapping',{'Scale':(3/u,28/u,28/u)});L(P,mp.inputs[0]);gn=noise(1.6,7,.65,mp.outputs[0],1.2);col=mix(rng(gn,.36,.66),ds(c1,.85,.30),ds(c1,.8,1.0));col=mix(rng(noise(6/u,8,.65),.5,.8,0,.5),col,(.13,.11,.09));L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.78;L(bump(gn,.6,.008*u),b.inputs['Normal'])
    elif kind=='fur':
        col=mix(rng(noise(3,8,.7),.35,.65),ds(c1,.9,.55),ds(c1,.95,.95));col=mix(rng(sp.outputs[2],.55*u*.4,0,0,.45),col,ds(c2,.8,.40));L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8;b.inputs['Specular IOR Level'].default_value=.15
    else:
        col=mix(rng(noise(12/u*2,10,.68),.32,.70),ds(c1,.92,.60),ds(c1,.95,1.0));L(col,b.inputs['Base Color']);L(bump(noise(44/u*2,8,.66),.4,.004*u),b.inputs['Normal'])
def locks(hm,L=.12,n=9000,curl=.35,rad=.0011,seed=1,col=(.022,.012,.007),out=.35):
    """real strands in place of a hair shape: rooted all over it, falling, clumped and curling"""
    import numpy as np
    from mathutils import noise as ns
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(hm.evaluated_get(dg));me.transform(hm.matrix_world);me.calc_loop_triangles();V=np.array([v.co[:] for v in me.vertices]);T=np.array([t.vertices[:] for t in me.loop_triangles]);rg=np.random.default_rng(seed)
    A,B,C=V[T[:,0]],V[T[:,1]],V[T[:,2]];nn=np.cross(B-A,C-A);ar=np.linalg.norm(nn,axis=1)/2;nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);cc=V.mean(0);nn*=np.sign(((A-cc)*nn).sum(1))[:,None]+1e-9;i=rg.choice(len(T),n,p=ar/ar.sum());r=rg.random((n,3));r/=r.sum(1,keepdims=True);p=A[i]*r[:,:1]+B[i]*r[:,1:2]+C[i]*r[:,2:];q=nn[i]
    keep=(p[:,1]>cc[1]-.045)|(p[:,2]>V[:,2].max()-.05);p,q,=p[keep],q[keep];n=len(p);p=p-q*.026;K=12;W=[p.copy()];ll=L*rg.uniform(.70,1.12,n);top=V[V[:,2]>V[:,2].max()-.02].mean(0);rd=p-top;rd[:,2]=-.35*np.linalg.norm(rd[:,:2],axis=1)-.02;rd[:,1]+=.10*(p[:,1]<cc[1]+.02);rd-=q*(rd*q).sum(1)[:,None];rd/=np.maximum(np.linalg.norm(rd,axis=1,keepdims=True),1e-6);rd=rd*(1 if L<.4 else .28);rd[:,2]-=0 if L<.4 else .8;cl=np.array([ns.noise_vector(Vector(x)*26)[:] for x in p]);ph=np.arctan2(cl[:,1],cl[:,0])*2;d=rd+q*.04+cl*.10*curl
    d/=np.linalg.norm(d,axis=1,keepdims=True)
    for k in range(1,K+1):
        t=k/K;d=d*.72+np.array([0,.05,-1.])*.28+cl*.05*curl;d/=np.linalg.norm(d,axis=1,keepdims=True);w=curl*.32*np.stack([np.sin(ph+t*10),np.cos(ph+t*10),0*ph],1)*t**.6;x=W[-1]+(d+w)*(ll/K)[:,None]
        # never into the skull or the shoulders behind it
        h=x-cc;r_=np.linalg.norm(h/np.array([.088,.106,.125]),axis=1);x=np.where((r_<1)[:,None],cc+h/np.maximum(r_,1e-3)[:,None],x);W.append(x)
    S=np.stack(W,1);h=bpy.data.hair_curves.new('strands');h.add_curves([K+1]*n);h.position_data.foreach_set('vector',S.astype(np.float32).ravel());a=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.tile(np.linspace(rad,rad*.35,K+1),n).astype(np.float32))
    m=bpy.data.materials.new('strand');m.use_nodes=True;m['rv']=1;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeBsdfHairPrincipled');e.parametrization='COLOR';e.inputs['Color'].default_value=(*col,1);e.inputs['Roughness'].default_value=.5;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);h.materials.append(m);ob=bpy.data.objects.new('strands',h);bpy.context.collection.objects.link(ob);return ob
_FM={}
FL={'lion':.020,'camel':.030,'donkey':.018,'horse':.008,'chariot':.008,'oxen':.016,'deer':.014,'wolf':.045,'pigs':.012,'animals':.0,'pair':.0,'calf':0}
def furmat(m,c1,c2):
    k=m.name
    if k in _FM and _FM[k].name in bpy.data.materials:return _FM[k]
    h=bpy.data.materials.new('furm');h.use_nodes=True;h['rv']=1;t=h.node_tree;t.nodes.clear();L=t.links.new;e=t.nodes.new('ShaderNodeBsdfHairPrincipled');e.parametrization='COLOR';e.inputs['Roughness'].default_value=.55;e.inputs['Radial Roughness'].default_value=.6;g=t.nodes.new('ShaderNodeNewGeometry');z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=7;z.inputs['Detail'].default_value=6;L(g.outputs['Position'],z.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.65;L(z.outputs[0],r.inputs[0]);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*[v*.55 for v in c2],1);x.inputs[7].default_value=(*[v*.95 for v in c1],1);L(r.outputs[0],x.inputs[0]);L(x.outputs[2],e.inputs['Color']);o=t.nodes.new('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);_FM[k]=h;return h
def furcoat(o,L,m,dens=21000,rad=.0013,seed=3):
    import numpy as np
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();nv=len(me.vertices);V=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',V);V=V.reshape(-1,3)@np.array(o.matrix_world.to_3x3()).T+np.array(o.matrix_world.translation);T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3);NN=np.empty(nv*3,np.float32);me.vertices.foreach_get('normal',NN);NN=NN.reshape(-1,3);e.to_mesh_clear()
    key=(o.name,len(T));A,B,C=V[T[:,0]],V[T[:,1]],V[T[:,2]]
    if key not in _FM:rg=np.random.default_rng(seed);ar=np.linalg.norm(np.cross(B-A,C-A),axis=1)/2;n=int(min(90000,ar.sum()*dens));i=rg.choice(len(T),n,p=ar/ar.sum());r=rg.random((n,3));r/=r.sum(1,keepdims=True);_FM[key]=(i,r,rg.uniform(.6,1.2,n),rg.normal(0,.16,(n,3)))
    i,r,lk,jt=_FM[key];p=A[i]*r[:,:1]+B[i]*r[:,1:2]+C[i]*r[:,2:];q=NN[T[i,0]];d=np.array([-1.,0,-.55])+jt;d-=q*(d*q).sum(1)[:,None];d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),.2);W=[p-q*.002]
    for k in range(1,5):W.append(W[-1]+(d*.95+q*(.42-.10*k)+np.array([0,0,-.10])*k/4)*(L*lk/4)[:,None])
    n=len(p);S=np.stack(W,1);h=bpy.data.hair_curves.new('coat');h.add_curves([5]*n);h.position_data.foreach_set('vector',S.astype(np.float32).ravel());a=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.tile(np.linspace(rad,rad*.3,5),n).astype(np.float32));h.materials.append(m);ob=bpy.data.objects.new('coat_',h);bpy.context.scene.collection.objects.link(ob);return ob
_ST={}
def stage(size,cx,cz):
    s=bpy.context.scene
    if _ST.get('w')==s.name and _ST.get('l') and _ST['l'][0].name in bpy.data.objects:return
    L=[]
    for n,d,c,e in(('kL',(-.85,-.62,.72),(1,0,0),1.),('kR',(.85,-.62,.72),(0,1,0),1.),('kB',(.10,1.,.50),(0,0,1),1.25)):
        l=bpy.data.lights.new(n,'SUN');l.energy=e*math.pi;l.color=c;l.angle=.09;o=bpy.data.objects.new(n,l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler();o.hide_render=True;L.append(o)
    m=bpy.data.materials.new('LM');m.use_nodes=True;t=m.node_tree;t.nodes.clear();a=t.nodes.new('ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(.8,.8,.8,1);b=t.nodes.new('ShaderNodeBsdfTranslucent');b.inputs[0].default_value=(.8,.8,.8,1);x=t.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.16;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(a.outputs[0],x.inputs[1]);t.links.new(b.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0]);_ST.update(w=s.name,l=L,m=m)
PPL=False
def light(up=1.05,flat=.34):
    """a sky dome: bright above, dim below, so folds and undersides shade themselves"""
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=next(x for x in n if x.type=='BACKGROUND');g=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=-1;r.inputs[2].default_value=1;r.inputs[3].default_value=flat*.4;r.inputs[4].default_value=flat+up;l.new(g.outputs['Generated'],x.inputs[0]);l.new(x.outputs[2],r.inputs[0]);l.new(r.outputs[0],bg.inputs[1]);bg.inputs[0].default_value=(1,1,1,1)
NOBR=False
def render(path,samples=64,normal=True):
    global NOBR
    s=bpy.context.scene;path=path.replace('/home/claude/b3d/','/home/claude/rv/')
    if not path.startswith('/'):path='/home/claude/rv/'+path
    if os.environ.get('SKIP') and os.path.exists(path):return
    t0=time.time();cam=s.camera;size=cam.data.ortho_scale*(s.render.resolution_y/max(s.render.resolution_x,s.render.resolution_y));fr='/frames/' in path;nm0=os.path.basename(path).split('.')[0].split('_')[0];person=any(o.type=='ARMATURE' for o in bpy.data.objects) or nm0 in('crowd','family','heal','lying','soldiers','israel','carry','pair') or any(o.name.split('.')[0]=='body' for o in bpy.data.objects)
    if not s.get('rvres'):
        s['rvres']=1;k=1.0 if fr else 1.55;s.render.resolution_x=int(s.render.resolution_x*k);s.render.resolution_y=int(s.render.resolution_y*k)
    NOBR=nm0 in('rollstone','altar','stones','tomb','tombdoor','tablets','sword','calf','cave','crosses')
    for m in bpy.data.materials:
        if m.users and m.name!='LM':real(m,2. if person and size<6 else size,person)
    stage(size,0,0);C=s.cycles;C.use_adaptive_sampling=True;C.adaptive_threshold=.05;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=3 if fr else 4;C.diffuse_bounces=1 if fr else 2;C.denoising_quality='BALANCED';C.denoising_prefilter='FAST';C.glossy_bounces=2;C.transmission_bounces=2;C.transparent_max_bounces=6;s.render.use_persistent_data=True;s.render.hair_type='STRIP' if hasattr(s.render,'hair_type') else 0
    I=s.render.image_settings;I.file_format='PNG';I.color_mode='RGBA';I.color_depth='8';I.compression=10;s.view_settings.view_transform='Standard';s.view_settings.look='None';vl=bpy.context.view_layer;bg=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND')
    nm=os.path.basename(path).split('.')[0].split('_')[0];coats=[];FS=[]
    if FL.get(nm):
        for o in list(bpy.data.objects):
            if o.type=='MESH' and o.users_scene and not o.hide_render and o.data.materials and o.data.materials[0] and FUR.match(o.data.materials[0].name.split('.')[0]) and not len(o.particle_systems) and (len(o.data.vertices)>800 or any(x.type=='REMESH' for x in o.modifiers)):
                m=o.data.materials[0];c1,c2=m.get('c1'),m.get('c2')
                if c1:coats.append(furcoat(o,FL[nm],furmat(m,c1[:],c2[:])))
    RX,RY=s.render.resolution_x,s.render.resolution_y;R_=s.render
    for o in _ST['l']:o.hide_render=True
    def go(p_,n_):
        t9=time.time();s.cycles.samples=n_;R_.filepath=p_;bpy.ops.render.render(write_still=True)
        if os.environ.get("PROF"):print("P",n_,round(time.time()-t9,1),flush=True)
    import numpy as np
    from PIL import Image
    R_.use_border=False;R_.resolution_percentage=100;R_.resolution_x,R_.resolution_y=RX//8,RY//8;s.cycles.use_denoising=False;go(path+'.b.png',1);a_=np.array(Image.open(path+'.b.png'))[...,3]>0;os.remove(path+'.b.png');ys,xs=np.where(a_);h_,w_=a_.shape;bb=[max(0,(xs.min()-1.6)/w_),min(1,(xs.max()+2.6)/w_),max(0,1-(ys.max()+2.6)/h_),min(1,1-(ys.min()-1.6)/h_)]
    R_.resolution_x,R_.resolution_y=RX,RY;s.cycles.use_denoising=True;R_.use_border=True;R_.use_crop_to_border=False;R_.border_min_x,R_.border_max_x,R_.border_min_y,R_.border_max_y=bb;R_.use_crop_to_border=True
    def full(p_):
        i=np.array(Image.open(p_).convert('RGBA'));F=np.zeros((RY,RX,4),np.uint8);x0=int(round(bb[0]*RX));y1=RY-int(round(bb[2]*RY));y0=max(0,y1-i.shape[0]);w=min(i.shape[1],RX-x0);F[y0:y0+i.shape[0],x0:x0+w]=i[:RY-y0,:w];Image.fromarray(F).save(p_,compress_level=1)
    go(path+'.t.png',9 if fr else 22)
    lk=bg.inputs[1].links;src=lk[0].from_socket if lk else None
    if src:s.world.node_tree.links.remove(lk[0])
    bg.inputs[1].default_value=0
    for o in _ST['l']:o.hide_render=False
    vl.material_override=_ST['m'];np_=path.replace('.png','_n.png');go(np_,7 if fr else 16);vl.material_override=None
    if src:s.world.node_tree.links.new(src,bg.inputs[1])
    for o in _ST['l']:o.hide_render=True
    for o in coats:d_=o.data;bpy.data.objects.remove(o);bpy.data.hair_curves.remove(d_)
    R_.use_border=False;full(np_);full(path+'.t.png');os.replace(path+'.t.png',path);print('RV',os.path.basename(path),round(time.time()-t0,1),flush=True)
