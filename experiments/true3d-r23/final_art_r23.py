import bpy,math,random,bmesh
from mathutils import Vector
from math import sin,cos,pi
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
R=random.Random(65200)
def mesh(name,vs,fs,mats,ids=None,smooth=True):
 d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();o=bpy.data.objects.new(name,d);s.collection.objects.link(o)
 for m in mats:d.materials.append(m)
 for i,p in enumerate(d.polygons):p.use_smooth=smooth;p.material_index=ids[i] if ids else 0
 return o
def mat(name,c,rough=.6):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*c,1);b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;return m
# Remove the implausibly uniform horizon ridge and cliff blocks.
for o in list(s.objects):
 if o.name.startswith(('Ridgeline ','Waterfall cliff strata')):bpy.data.objects.remove(o,do_unlink=True);continue
 if o.name.startswith('Modeled distant island'):
  o.scale.z=.66;o.location.y+=12 # wrap around lower distant horizon
# Carved layered bluff, each layer is one continuous irregular 3D shore volume.
stone=bpy.data.materials['Basalt sandstone - ochre seams and blue slate'];moss=bpy.data.materials['Moss velvet - jade to golden fern']
def bluff(name,center,scale,seed,m):
 rr=random.Random(seed);N=43;M=12;vs=[];fs=[]
 for j in range(M+1):
  u=j/M;rad=(1-.12*u)*(sin(pi*(.12+.76*u))**.45)
  for k in range(N):
   a=2*pi*k/N;factor=rad*(1+.07*sin(3*a+seed)+.08*cos(6*a+u*5)+.03*sin(14*a))
   vs.append((center[0]+scale[0]*factor*cos(a)+.21*scale[0]*u,center[1]+scale[1]*factor*sin(a),center[2]+scale[2]*(2*u-1)+.14*sin(a*4+seed)*scale[2]))
 for j in range(M):
  for k in range(N):
   a=j*N+k;fs.append((a,j*N+(k+1)%N,(j+1)*N+(k+1)%N,a+N))
 fs.extend([tuple(range(N-1,-1,-1)),tuple(range(M*N,(M+1)*N))])
 return mesh(name,vs,fs,[m])
for i,(cx,cy,cz,sx,sy,sz) in enumerate([(-9.8,14,1.05,5.6,4.0,1.5),(-10.2,15,2.4,5.1,3.8,1.0),(-11.0,15.7,3.45,4.65,3.7,1.1),(-11.7,16.3,4.5,4.3,3.6,.68),(-12.2,16.6,5.08,4.0,3.2,.35)]):
 bluff('Carved layered coastal bluff '+str(i),(cx,cy,cz),(sx,sy,sz),20+i,stone)
 if i in (0,2,4):bluff('Continuous moss shelf '+str(i),(cx,cy,cz+sz*.93),(sx*.90,sy*.85,.16),34+i,moss)
# Waterfall ribbons are remapped to two visible narrow irregular channels against
# the concave coast, with exact animation keys still intact.
for o in s.objects:
 if o.name.startswith('Animated waterfall ribbon'):
  i=int(o.name.split()[-1]);group=i//8;d=(-7.4,-5.7)[group] + ((i%8)-3.5)*.10
  o.location.x=0;o.location.y=0;o.scale.z=1
  for key in o.data.shape_keys.key_blocks:
   for v in key.data:
    x,y,z=v.co;u=1-z/5.75
    v.co.x=d+(x-(i-7)*.215-.2)*.74+.08*sin(u*7+i)
    v.co.y=13.0-.45*u-1.6*u*u
    v.co.z=z*(.82 if group==0 else .60)+.02
# Restrained distant haze expressed in materials instead of noisy volume.
for m in bpy.data.materials:
 if m.name.startswith('Atmospheric island'):
  b=m.node_tree.nodes.get('Principled BSDF');i=int(m.name.split()[-1]);b.inputs['Base Color'].default_value=(.018+.009*i,.075+.015*i,.085+.020*i,1)
  b.inputs['Emission Color'].default_value=(.10,.23,.30,1);b.inputs['Emission Strength'].default_value=.06
# Shore environment no longer overexposed.
for o in s.objects:
 if o.type=='LIGHT':
  if o.name=='Golden dawn sun':o.data.energy=2.15;o.data.color=(1,.72,.44)
  if o.name=='Soft cyan sky bounce':o.data.energy=280
  if o.name=='Warm feather key':o.data.energy=230
  if o.name=='Water surface highlight':o.data.energy=310
m=bpy.data.materials['River - flowing emerald teal'];b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Roughness'].default_value=.24;b.inputs['Coat Weight'].default_value=.14;b.inputs['Transmission Weight'].default_value=.03
for n in m.node_tree.nodes:
 if n.type=='VALTORGB':n.color_ramp.elements[0].color=(.003,.055,.082,1);n.color_ramp.elements[1].color=(.008,.26,.235,1)
# Use procedural wave-caustic-like coloration on physical surface, not a texture plate.
N=m.node_tree.nodes;L=m.node_tree.links;tex=N.new('ShaderNodeTexCoord');wave=N.new('ShaderNodeTexVoronoi');wave.feature='DISTANCE_TO_EDGE';wave.inputs['Scale'].default_value=3.0;L.new(tex.outputs['Object'],wave.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.0;r.color_ramp.elements[0].color=(.017,.24,.20,1);r.color_ramp.elements[1].position=.09;r.color_ramp.elements[1].color=(.0,.0,.0,1);L.new(wave.outputs['Distance'],r.inputs[0]);L.new(r.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.13
# Rich sapphire sky and curved, sunlit clouds in geometric depth.
for n in s.world.node_tree.nodes:
 if n.type=='VALTORGB':
  n.color_ramp.elements[0].color=(.40,.56,.67,1);n.color_ramp.elements[1].color=(.032,.22,.65,1);n.color_ramp.elements[2].color=(.005,.07,.29,1)
  n.color_ramp.elements[1].position=.13
 if n.type=='BACKGROUND' and n.name=='Background':n.inputs['Strength'].default_value=.12
# Cloud groups preserve volumetric 3D silhouettes; shift to a lower framing band.
for o in s.objects:
 if o.name.startswith('Animated sculpted cumulus'):
  i=int(o.name.split()[-1]);o.location.z-=4.2
  if i==4:o.scale=(1.6,1.1,1.15)
  if i==2:o.scale=(1.05,1,1.1)
# Broad tropical leaf foreground. Real curved leaflet mesh: shades, flexes at root.
leafm=[bpy.data.materials['Leaf jewel palette '+str(i)] for i in range(5)]
def leaf(vs,fs,ids,root,direction,length,width,index):
 root=Vector(root);d=Vector(direction).normalized();side=d.cross(Vector((0,0,1)))
 if side.length<.05:side=d.cross(Vector((0,1,0)))
 side.normalize();normal=side.cross(d);a=len(vs);S=10
 for i in range(S+1):
  t=i/S;center=root+d*length*t+Vector((0,0,.24*length*sin(pi*t)-.19*length*t*t))
  w=width*(sin(pi*t)**.7 if 0<t<1 else .018)
  for k in (-1,-.5,0,.5,1):vs.append(tuple(center+side*w*k+normal*(-.20*abs(k)*w+.024*sin(t*12*pi)*abs(k))))
 for i in range(S):
  for k in range(4):
   z=a+i*5+k;fs.append((z,z+1,z+6,z+5));ids.append(index)
for i,(x,y,z,sz) in enumerate([(-4.75,-5.8,1.2,1.5),(-3.9,-4.5,.75,1.1),(-4.2,-2.8,.7,1.3),(4.5,-5.6,.8,1.3),(4.8,-3.6,.8,1.5),(-5.3,-1.7,.8,1.2)]):
 vs=[];fs=[];ids=[];root=Vector((x,y,z))
 for k in range(11):
  a=k*2*pi/11+R.uniform(-.25,.25);d=(cos(a),sin(a),R.uniform(.45,1.5));l=sz*R.uniform(.8,1.4);leaf(vs,fs,ids,root,d,l,l*.235,R.randrange(1,5))
 o=mesh('Foreground rooted broadleaf cluster',vs,fs,leafm,ids);o.location=root
 for v in o.data.vertices:v.co-=root
 for f,ang in [(1,-.02),(17,.02),(33,-.01),(48,.018)]:o.rotation_euler[1]=ang*cos(i);o.keyframe_insert('rotation_euler',frame=f)
# Stylized tropical coral flowers, visible close foliage.
petal=mat('Cinematic coral hibiscus',(.67,.065,.028),.45);amber=mat('Flower pollen',(.92,.44,.03),.45)
for i,(x,y,z) in enumerate([(-3.65,-4.25,1.12),(-3.95,-4.2,1.35),(-4.05,-4.02,1.1),(4.25,-4.65,1.27),(4.45,-4.8,1.30)]):
 vs=[];fs=[];ids=[];root=(x,y,z)
 for k in range(5):
  ang=k*2*pi/5;leaf(vs,fs,ids,root,(cos(ang),sin(ang),.7),.26,.105,0)
 o=mesh('Foreground hibiscus bloom',vs,fs,[petal],ids)
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.045,location=(x,y,z+.055));bpy.context.object.data.materials.append(amber)
# Feather sheen: actual subtle microstructure on surface materials.
for m in bpy.data.materials:
 if any(q in m.name for q in ['Ivory plumage','Flight feather','Covert tone','Tail tone']):
  if not m.use_nodes:continue
  b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Roughness'].default_value=.46;b.inputs['Coat Weight'].default_value=.10
  N=m.node_tree.nodes;L=m.node_tree.links;tex=N.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=145;tex.inputs['Detail'].default_value=2;bum=N.new('ShaderNodeBump');bum.inputs['Strength'].default_value=.13;bum.inputs['Distance'].default_value=.005;L.new(tex.outputs['Fac'],bum.inputs['Height']);L.new(bum.outputs[0],b.inputs['Normal'])
# Frame the shoreline, large expanse of luminous sky, deep blue ocean, and bird.
cam=s.camera;cam.animation_data_clear();cam.data.lens=37;cam.data.dof.aperture_fstop=8
for f,c,t in [(1,(.2,-8.25,3.2),(-.28,7,3.60)),(24,(.75,-8.0,3.25),(.35,7,3.65)),(48,(1.48,-7.7,3.32),(1.05,7,3.76))]:
 cam.location=c;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.cycles.samples=64;s.cycles.use_denoising=False;s.view_settings.exposure=-.08;s.frame_set(24)
s.render.resolution_x=960;s.render.resolution_y=540;s.render.filepath=str(P/'r23-final-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Final-3D.blend'),compress=True);bpy.ops.render.render(write_still=True)
