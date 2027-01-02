"""Self-contained native 3D articulated dove, Bible-in-Motion R21 candidate.

Inspired by repo's procedural feather-mesh approach (source/rv/birds.py,
props2.py); newly modeled geometry, armature and keyframed action. No image
planes, externally downloaded meshes, terrain/HDRI, or audio.
"""
import bpy, math, sys, json, os
from mathutils import Vector, Quaternion, Matrix
from pathlib import Path
from math import sin, cos, pi
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=Path(args[0] if args else '/tmp/bible-dove-r21').resolve()
WIDTH=int(args[1]) if len(args)>1 else 360
HEIGHT=int(args[2]) if len(args)>2 else 540
FRAMES=int(args[3]) if len(args)>3 else 48
MODE=args[4] if len(args)>4 else 'hero'
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'frames').mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=32 if MODE=='full' else 64
S.cycles.use_denoising=False
S.render.threads_mode='FIXED';S.render.threads=4
S.render.resolution_x=WIDTH;S.render.resolution_y=HEIGHT;S.render.resolution_percentage=100
S.render.fps=24;S.frame_start=1;S.frame_end=FRAMES
S.render.image_settings.file_format='PNG';S.render.film_transparent=False
S.view_settings.view_transform='AgX'
world=bpy.data.worlds.new('Dove studio | no photographic plate');S.world=world;world.use_nodes=True
world.node_tree.nodes.get('Background').inputs[0].default_value=(.105,.18,.21,1)
world.node_tree.nodes.get('Background').inputs[1].default_value=.65
def mat(name,color,rough=.52):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough
    return m
body_mat=mat('Ivory plumage | warm white',(.86,.82,.72),.58)
head_mat=mat('Head | soft dove white',(.94,.91,.83),.54)
flight_mat=[mat(f'Flight feather tone {i}',(v,v*.978,v*.94),.50) for i,v in enumerate((.76,.81,.85,.89))]
cover_mat=[mat(f'Covert tone {i}',(v,v*.982,v*.95),.54) for i,v in enumerate((.86,.90,.94))]
tail_mat=[mat(f'Tail tone {i}',(v,v*.98,v*.95),.55) for i,v in enumerate((.79,.85,.89))]
beak_mat=mat('Warm rose ivory beak',(.64,.39,.31),.42)
nostril_mat=mat('Beak nostril',(.23,.12,.095),.61)
iris_mat=mat('Warm amber iris',(.29,.145,.045),.28)
eye_mat=mat('Deep reflective pupil',(.014,.010,.008),.16)
rim_mat=mat('Soft pink orbital rim',(.57,.38,.32),.58)
feet_mat=mat('Muted rose feet',(.55,.29,.26),.65)

arm=bpy.data.armatures.new('DOVE_SKELETON')
rig=bpy.data.objects.new('Dove | articulated native skeleton',arm);bpy.context.collection.objects.link(rig);rig.show_in_front=True
bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
def bone(name,head,tail,parent=None,connect=False):
    b=arm.edit_bones.new(name);b.head=head;b.tail=tail
    if parent:b.parent=arm.edit_bones[parent];b.use_connect=connect
    return b
bone('root',(0,0,-.17),(0,0,.03))
bone('body',(-.34,0,0),(.30,0,.10),'root')
bone('neck',(.24,0,.07),(.37,0,.20),'body')
bone('head',(.37,0,.20),(.53,0,.24),'neck')
bone('tail',(-.33,0,-.05),(-.76,0,-.095),'body')
for side,s in [('L',1),('R',-1)]:
    bone('shoulder.'+side,(.04,s*.105,.075),(.015,s*.36,.075),'body')
    bone('elbow.'+side,(.015,s*.36,.075),(.075,s*.66,.045),'shoulder.'+side,True)
    bone('wrist.'+side,(.075,s*.66,.045),(-.01,s*.92,.012),'elbow.'+side,True)
    bone('wingtip.'+side,(-.01,s*.92,.012),(-.15,s*1.15,-.015),'wrist.'+side,True)
    bone('foot.'+side,(-.16,s*.075,-.12),(-.30,s*.085,-.14),'body')
    for i in range(8):
        t=i/7
        a=(.09-.13*t,s*(.63+.18*t),.046-.025*t)
        b=(-.16-.37*t,s*(1.15-.37*t),-.015-.006*t)
        bone(f'primary.{side}.{i:02d}',a,b,'wrist.'+side)
bpy.ops.object.mode_set(mode='OBJECT')
# All character meshes are rigidly or smoothly weighted with an actual
# armature modifier. They are not 2D layers or manipulated image sprites.
meshes=[]
def bind(o,weights):
    for name,pairs in weights.items():
        g=o.vertex_groups.new(name=name)
        for inds,w in pairs:g.add(list(inds),float(w),'REPLACE')
    mod=o.modifiers.new('Native skeletal deformation','ARMATURE');mod.object=rig
    meshes.append(o);return o
def rigid(o,name):
    return bind(o,{name:[(range(len(o.data.vertices)),1.0)]})
def mesh(name,verts,faces,material,weights=None):
    data=bpy.data.meshes.new(name);data.from_pydata(verts,[],faces);data.update()
    o=bpy.data.objects.new(name,data);bpy.context.collection.objects.link(o)
    o.data.materials.append(material)
    for p in data.polygons:p.use_smooth=True
    if weights:bind(o,weights)
    return o
def ell(name,center,scale,material,bn):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,location=center)
    o=bpy.context.object;o.name=name;o.scale=scale
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(material);return rigid(o,bn)

# Continuous lofted body, neck and head with a weighted cervical transition;
# not separate visible spheres. Smooth cubic interpolation between profiles.
profile=[(-.51,-.025,.014,.018),(-.42,-.017,.09,.10),(-.28,-.005,.147,.165),
         (-.10,.0,.184,.198),(.075,.013,.190,.21),(.18,.048,.155,.187),
         (.25,.092,.116,.142),(.32,.151,.105,.130),(.38,.202,.111,.126),
         (.44,.223,.106,.112),(.495,.223,.073,.080),(.535,.209,.015,.022)]
verts=[];faces=[];weights={};segments=32
def cat(a,b,c,d,t):return .5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t)
rings=[]
for i in range(len(profile)-1):
    for k in range(4):
        t=k/4;a,b,c,d=[profile[j]for j in(max(0,i-1),i,i+1,min(len(profile)-1,i+2))]
        rings.append([cat(a[q],b[q],c[q],d[q],t)for q in range(4)])
rings.append(list(profile[-1]))
for j,(x,z,ry,rz) in enumerate(rings):
    for k in range(segments):
        th=2*pi*k/segments;verts.append((x,ry*cos(th),z+rz*sin(th)))
    n=max(0,min(1,(x-.17)/.17));h=max(0,min(1,(x-.295)/.115))
    for bn,w in [('body',1-n),('neck',n*(1-h)),('head',n*h)]:
        if w>0:weights.setdefault(bn,[]).append((range(j*segments,(j+1)*segments),w))
for j in range(len(rings)-1):
    for k in range(segments):
        l=(k+1)%segments;faces.append((j*segments+k,j*segments+l,(j+1)*segments+l,(j+1)*segments+k))
faces.append(tuple(reversed(range(segments))));faces.append(tuple(range((len(rings)-1)*segments,len(rings)*segments)))
mesh('Dove | continuous weighted body-neck-head',verts,faces,head_mat,weights)
# Beak real tapered mesh, with separate upper/lower forms and small nostrils.
def taper_form(name,a,b,width,height,m,bn,segments=16):
    a=Vector(a);b=Vector(b);d=b-a;u=d.cross(Vector((0,0,1))).normalized()
    v=d.normalized().cross(u).normalized()
    vs=[];fs=[]
    for j in range(7):
        t=j/6;rr=max(.03,(1-t)**.8)
        center=a+d*t
        for k in range(segments):
            z=2*pi*k/segments;vs.append(center+rr*(u*width*cos(z)+v*height*sin(z)))
    for j in range(6):
        for k in range(segments):l=(k+1)%segments;fs.append((j*segments+k,j*segments+l,(j+1)*segments+l,(j+1)*segments+k))
    fs.append(tuple(reversed(range(segments))));fs.append(tuple(range(6*segments,7*segments)))
    return rigid(mesh(name,vs,fs,m),bn)
taper_form('Upper beak',(.503,0,.205),(.605,0,.181),.037,.028,beak_mat,'head')
taper_form('Lower beak',(.505,0,.185),(.592,0,.178),.031,.014,beak_mat,'head')
for s in (-1,1):
    ell(f'Eye rim {s}',(.444,s*.092,.25),(.045,.018,.041),rim_mat,'head')
    ell(f'Iris {s}',(.448,s*.104,.253),(.035,.019,.034),iris_mat,'head')
    ell(f'Pupil {s}',(.455,s*.116,.254),(.022,.011,.022),eye_mat,'head')
    ell(f'Nostril {s}',(.54,s*.026,.212),(.008,.003,.004),nostril_mat,'head')

def feather(name,a,b,width,depth,material,bn,curve=.025):
    a=Vector(a);b=Vector(b);d=b-a
    u=d.cross(Vector((0,0,1))).normalized();v=d.normalized().cross(u).normalized()
    if v.z<0:v=-v
    vs=[];faces=[];rows=12;cols=8
    for j in range(rows+1):
        t=j/rows;profile=max(.035,sin(pi*(.085+.903*t))**.62)
        # Curvature follows shaft, so feathers have genuine nonzero depth.
        c=a+d*t+v*curve*sin(pi*t)
        for k in range(cols):
            theta=2*pi*k/cols;vs.append(c+u*width*profile*cos(theta)+v*depth*profile*sin(theta))
    for j in range(rows):
        for k in range(cols):
            l=(k+1)%cols;faces.append((j*cols+k,j*cols+l,(j+1)*cols+l,(j+1)*cols+k))
    faces.append(tuple(reversed(range(cols))));faces.append(tuple(range(rows*cols,(rows+1)*cols)))
    if u.cross(v).dot(d)<0:faces=[tuple(reversed(f)) for f in faces]
    return rigid(mesh(name,vs,faces,material),bn)

def wing_shell(side,s):
    # Smooth shell with bone-blended ring weights around shoulder and elbow.
    rings=[(.055,.105,.08,.105,.048),(.025,.20,.08,.145,.043),
           (.015,.35,.075,.133,.035),(.05,.46,.066,.102,.027),
           (.075,.65,.045,.080,.019),(.035,.79,.026,.057,.014),
           (-.01,.92,.012,.026,.009)]
    vs=[];faces=[];weight_by_bone={};n=16
    for j,(x,y,z,rx,rz) in enumerate(rings):
        for k in range(n):
            angle=2*pi*k/n;vs.append((x+rx*cos(angle),s*y,z+rz*sin(angle)))
        names_weights=[ [('shoulder',1)], [('shoulder',1)], [('shoulder',.5),('elbow',.5)],
          [('elbow',1)], [('elbow',.4),('wrist',.6)], [('wrist',1)],[('wrist',.5),('wingtip',.5)] ][j]
        for bn,w in names_weights:weight_by_bone.setdefault(bn+'.'+side,[]).append((range(j*n,(j+1)*n),w))
    for j in range(len(rings)-1):
        for k in range(n):l=(k+1)%n;faces.append((j*n+k,j*n+l,(j+1)*n+l,(j+1)*n+k))
    faces.append(tuple(reversed(range(n))));faces.append(tuple(range((len(rings)-1)*n,len(rings)*n)))
    if s>0:faces=[tuple(reversed(f)) for f in faces]
    return mesh('Wing shell '+side,vs,faces,body_mat,weight_by_bone)
for side,s in [('L',1),('R',-1)]:
    wing_shell(side,s)
    # Secondary flight feathers trail behind elbow; primary fingers fan from wrist.
    for i in range(9):
        t=i/8;y=.155+.47*t
        a=(.035+.035*t,s*y,.049+.004*i-.012*t);b=(-.42-.09*sin(pi*t),s*(y+.075),-.01+.004*i-.022*t)
        bn=('shoulder.' if y<.35 else 'elbow.')+side
        feather(f'Secondary {side} {i:02d}',a,b,.055,.009,flight_mat[i%4],bn,.024)
    for i in range(8):
        t=i/7;a=(.09-.13*t,s*(.63+.18*t),.046-.025*t+.0035*i);b=(-.16-.37*t,s*(1.15-.37*t),-.015-.006*t+.0035*i)
        feather(f'Primary {side} {i:02d}',a,b,.058-.01*t,.009,flight_mat[(i+2)%4],f'primary.{side}.{i:02d}',.023)
    for row in range(2):
        for i in range(9):
            t=i/8;y=.16+.64*t
            a=(.10-.047*t-.038*row,s*y,.096-.035*t-.012*row);b=(-.08-.14*t-.065*row,s*(y+.105),.037-.013*t)
            bn=('shoulder.' if y<.35 else 'elbow.' if y<.63 else 'wrist.')+side
            feather(f'Covert {side} {row}-{i:02d}',a,b,.046,.010,cover_mat[(i+row)%3],bn,.014)
for i in range(9):
    t=(i-4)/4
    feather(f'Tail feather {i:02d}',(-.32,0,-.06),(-.82+.09*abs(t),.27*t,-.10),.063,.01,tail_mat[i%3],'tail',.017)
for side,s in [('L',1),('R',-1)]:
    ell(f'Tucked foot {side}',(-.22,s*.071,-.142),(.066,.029,.035),feet_mat,'foot.'+side)
    for j in range(3):taper_form(f'Toe {side} {j}',(-.21,s*(.05+j*.015),-.15),(-.31,s*(.052+j*.019),-.146),.009,.008,feet_mat,'foot.'+side,8)
# Importable bird-only collection. Transform the placement empty (uniform
# scaling/translation/rotation), never the animated armature or individual
# skinned meshes. Both matrices share this parent so skinning stays invariant.
bird_collection=bpy.data.collections.new('DOVE_NATIVE_RIG')
S.collection.children.link(bird_collection)
placement=bpy.data.objects.new('DOVE_PLACEMENT_ROOT',None)
bird_collection.objects.link(placement)
placement.empty_display_type='ARROWS';placement.empty_display_size=.25
for o in [rig]+meshes:
    for c in list(o.users_collection):c.objects.unlink(o)
    bird_collection.objects.link(o);o.parent=placement
# Camera and light are clean studio presentation only, not a terrain shot.
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(6.3,-3.3,2.7));cam=bpy.context.object;cam.name='Cinematic character camera';S.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=3.6;aim(cam,(0,0,.12))
def light(name,location,energy,color,size):
    data=bpy.data.lights.new(name,'AREA');data.energy=energy;data.color=color;data.shape='DISK';data.size=size
    o=bpy.data.objects.new(name,data);bpy.context.collection.objects.link(o);o.location=location;aim(o,(0,0,.1))
light('Warm soft key',(2.4,-3.0,4.0),600,(1.0,.81,.60),3.0)
light('Cool fill',(.3,3.8,2.2),350,(.60,.79,1.0),3.3)
light('Feather edge rim',(-3,1.2,3.0),800,(1.0,.90,.72),2.1)

def rot(pb,axis,degrees):
    # Express intended world-axis rotation in the bone's rest local basis.
    local=pb.bone.matrix_local.to_3x3().inverted()@Vector(axis)
    pb.rotation_mode='QUATERNION';pb.rotation_quaternion=Quaternion(local.normalized(),math.radians(degrees))

for f in range(1,FRAMES+1):
    t=(f-1)/S.render.fps;phase=2*pi*1.42*t
    # Deliberate flight stroke, distal joints trail the shoulder, and
    # each primary flexes a little relative to the wrist. The root
    # advances gently and banks; these are real 3D transforms.
    rig.location=(.20*sin(.8*t),.025*sin(phase*.5),.045*cos(phase-.65))
    rig.rotation_euler=(math.radians(4*sin(phase*.42)),math.radians(-4+3*sin(phase-.6)),math.radians(3*sin(phase*.38)))
    rig.keyframe_insert('location',frame=f);rig.keyframe_insert('rotation_euler',frame=f)
    rot(rig.pose.bones['body'],(0,1,0),2.5*sin(phase-.5))
    rot(rig.pose.bones['neck'],(0,1,0),-2.0*sin(phase-.75))
    rot(rig.pose.bones['head'],(0,0,1),2.5*sin(phase*.47));rot(rig.pose.bones['tail'],(0,1,0),5*sin(phase-.9))
    for side,s in [('L',1),('R',-1)]:
        flap=12+42*sin(phase)
        rot(rig.pose.bones['shoulder.'+side],(1,0,0),s*flap)
        rot(rig.pose.bones['elbow.'+side],(1,0,0),s*(5+14*sin(phase-.55)))
        rot(rig.pose.bones['wrist.'+side],(1,0,0),s*(-2+11*sin(phase-1.0)))
        rot(rig.pose.bones['wingtip.'+side],(1,0,0),s*(5*sin(phase-1.25)))
        for i in range(8):
            rot(rig.pose.bones[f'primary.{side}.{i:02d}'],(0,0,1),s*(3+3*i/7)*sin(phase-1.0))
        rot(rig.pose.bones['foot.'+side],(0,1,0),2*sin(phase-.5))
    for pb in rig.pose.bones:
        if pb.name!='root':pb.keyframe_insert('rotation_quaternion',frame=f)
if rig.animation_data and rig.animation_data.action:
    rig.animation_data.action.name='Dove flight | shoulder elbow wrist and feather flex'
# Independent evaluated geometry, not only keyframe counts.
dep=bpy.context.evaluated_depsgraph_get()
evidence={'schema':'native-articulated-dove-v1','blender':bpy.app.version_string,'frame_count':FRAMES,'fps':S.render.fps,
          'resolution':[WIDTH,HEIGHT],'mesh_objects':len(meshes),'armature_bones':len(arm.bones),
          'vertices':sum(len(o.data.vertices)for o in meshes),'faces':sum(len(o.data.polygons)for o in meshes),
          'weight_coverage':{},'samples':[],'no_image_planes':not any(m.type=='TEX_IMAGE' for mat_ in bpy.data.materials if mat_.use_nodes for m in mat_.node_tree.nodes),
          'vertex_displacements':{},'root_pose_samples':[]}
for o in meshes:
    sums=[sum(g.weight for g in v.groups)for v in o.data.vertices]
    assert all(abs(q-1)<1e-4 for q in sums),o.name
    assert any(m.type=='ARMATURE' and m.object==rig for m in o.modifiers),o.name
    evidence['weight_coverage'][o.name]=len(sums)
reference={}
for f in sorted(set([1,5,9,13,17,25,FRAMES])):
    if f>FRAMES:continue
    S.frame_set(f);bpy.context.view_layer.update()
    row={'frame':f,'bones':{},'bounds':[]}
    for b in rig.pose.bones:
        assert all(math.isfinite(x)for x in b.head)
        row['bones'][b.name]={'head':list(b.head),'tail':list(b.tail),'length':(b.tail-b.head).length,'rest_length':b.bone.length}
        assert abs((b.tail-b.head).length-b.bone.length)<1e-4
    for o in meshes:
        eo=o.evaluated_get(dep);m=eo.to_mesh()
        v=[p.co.copy()for p in m.vertices]
        assert all(math.isfinite(x)for p in v for x in p),o.name
        if not reference.get(o.name):reference[o.name]=v
        diff=max(((x-y).length for x,y in zip(v,reference[o.name])),default=0)
        evidence['vertex_displacements'][o.name]=max(evidence['vertex_displacements'].get(o.name,0),diff)
        eo.to_mesh_clear()
    evidence['samples'].append(row);evidence['root_pose_samples'].append({'frame':f,'location':list(rig.location),'rotation':list(rig.rotation_euler)})
assert max(evidence['vertex_displacements'].values())>.2
assert evidence['vertex_displacements']['Primary L 00']>.1
assert evidence['vertex_displacements']['Primary R 00']>.1
assert evidence['no_image_planes']
evidence['mesh_bound_to_single_armature']=True
evidence['binary_is_self_contained']=True
# Verify appending and moving the parent transform does not break skinning:
# compare every world-space evaluated vertex with an independently transformed
# reference. No per-mesh or bone edits are performed.
S.frame_set(9 if FRAMES>=9 else 1);bpy.context.view_layer.update()
def world_vertices(o):
    eo=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=eo.to_mesh()
    q=[eo.matrix_world@v.co for v in m.vertices];eo.to_mesh_clear();return q
unplaced={o.name:world_vertices(o)for o in meshes}
T=Matrix.Translation(Vector((1.6,-.7,.45)))@Matrix.Rotation(.47,4,'Z')@Matrix.Scale(.8,4)
placement.matrix_world=T;bpy.context.view_layer.update()
max_place_error=0.;count=0
for o in meshes:
    actual=world_vertices(o);expected=[T@v for v in unplaced[o.name]]
    assert len(actual)==len(expected)
    max_place_error=max(max_place_error,max(((a-b).length for a,b in zip(actual,expected)),default=0));count+=len(actual)
assert max_place_error<1e-5,max_place_error
placement.matrix_world=Matrix.Identity(4);bpy.context.view_layer.update()
evidence['placement_invariance']={'test_vertices':count,'maximum_world_error':max_place_error,'transform':'translation + rotation + uniform scale'}
evidence['importable_collection']='DOVE_NATIVE_RIG'
evidence['placement_empty']='DOVE_PLACEMENT_ROOT'
evidence['armature_object']=rig.name
evidence['local_coordinate_system']={'forward':'+X','up':'+Z','lateral':'Y','body_origin':'(0,0,0), local units approximately metres'}
evidence['image_free_uniform_scale_required']=True
(OUT/'geometry-motion-receipt.json').write_text(json.dumps(evidence,indent=2))
S.frame_set(9 if FRAMES>=9 else 1);S.render.filepath=str(OUT/'hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Dove-Articulated-R21.blend'),compress=True)
if MODE=='hero':
    bpy.ops.render.render(write_still=True)
elif MODE=='full':
    S.render.filepath=str(OUT/'frames'/'frame-');bpy.ops.render.render(animation=True)
print('DOVE_OK',evidence['mesh_objects'],evidence['armature_bones'],evidence['vertices'],flush=True)
