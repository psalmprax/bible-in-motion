"""Recompose actual modeled set into Genesis Day Five's open turquoise lagoon."""
import bpy,math,random,bmesh
from mathutils import Vector
from math import sin,cos,pi
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
R=random.Random(9044)
# Keep real bird rig, move cliff/trees to the left shore, open right ocean.
for o in list(s.objects):
 name=o.name
 if name=='Sculpted riparian terrain' or name=='Running river surface':bpy.data.objects.remove(o,do_unlink=True);continue
 if name.startswith('Stratified escarpment') or name.startswith('Moss on escarpment'):
  if o.location.x>0:bpy.data.objects.remove(o,do_unlink=True);continue
  o.location.x-=3.5;o.location.y+=4;o.scale.z*=.65;o.location.z-=.8
 elif name.startswith('Waterfall cliff strata'):
  o.location.x-=8.3;o.location.y+=.8;o.scale.z*=.85;o.location.z-=.45
 elif name.startswith('Animated waterfall ribbon'):
  o.location.x-=8.3;o.location.y+=.8;o.scale.z=.85
 elif name.startswith('Animated foam fleck'):
  o.location.x-=8.3;o.location.y+=.8
 elif name.startswith(('Bank stone','Mossy shoulder','Rooted bank plant','Rooted living canopy')):
  # Keep clusters on left and near-right corners, not during bird flight.
  if o.location.x>0 and o.location.y>0:bpy.data.objects.remove(o,do_unlink=True);continue
  if o.location.x<0:o.location.x-=3.5
  else:o.location.x+=3.0
 elif name.startswith(('Rooted sculptural tree','Tapered branching bough','Terminal twig','Wildflower stem','Wildflower bloom')):
  # These meshes baked world coordinates; inspect center, preserve rooted groups
  # as a single translation side-aware in the real 3D set.
  if o.type=='MESH' and len(o.data.vertices):
   x=sum(v.co.x for v in o.data.vertices)/len(o.data.vertices)
   y=sum(v.co.y for v in o.data.vertices)/len(o.data.vertices)
   if x>0 and y>0:bpy.data.objects.remove(o,do_unlink=True);continue
   o.location.x+=(-3.5 if x<0 else 3.0)
 elif name.startswith('Ridgeline '):
  o.location.y+=18
# Coast terrain: sinuous headland left, rounded mossy foreground nearer viewer.
soil=bpy.data.materials['Forest soil - leaf litter and moss'];water=bpy.data.materials['River - flowing emerald teal']
def mesh(name,vs,fs,m):
 d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();o=bpy.data.objects.new(name,d);s.collection.objects.link(o);d.materials.append(m)
 for p in d.polygons:p.use_smooth=True
 return o
def ground(x,y):
 shore=-4.5-1.6*sin(.15*y)-.6*cos(.65*y);delta=shore-x
 if x>4.5 and y<-2:delta=max(delta,(x-4.5)*.8+(-y-2)*.3)
 return -.4+.47*max(0,delta)+.25*sin(y*.55+x*.47)*min(1,max(0,delta))+.12*cos(y*.36-x*.8)*min(1,max(0,delta))
vs=[];fs=[];N=130;M=150
for j in range(M+1):
 y=-14+54*j/M
 for i in range(N+1):
  x=-33+66*i/N;vs.append((x,y,ground(x,y)))
for j in range(M):
 for i in range(N):
  a=j*(N+1)+i;fs.append((a,a+1,a+N+2,a+N+1))
mesh('Lagoon shoreline continuous geometry',vs,fs,soil)
# Turquoise water: gentle rolling waves, actual mesh and moving micro-ripple.
b=water.node_tree.nodes.get('Principled BSDF');b.inputs['Transmission Weight'].default_value=.06;b.inputs['Roughness'].default_value=.17;b.inputs['Coat Weight'].default_value=.6
for n in water.node_tree.nodes:
 if n.type=='VALTORGB':n.color_ramp.elements[0].color=(.006,.17,.19,1);n.color_ramp.elements[1].color=(.018,.43,.38,1)
 if n.type=='BUMP':n.inputs['Strength'].default_value=.19;n.inputs['Distance'].default_value=.045
vs=[];fs=[];N=120;M=130
for j in range(M+1):
 y=-18+106*j/M
 for i in range(N+1):
  x=-66+132*i/N;vs.append((x,y,.06))
for j in range(M):
 for i in range(N):
  a=j*(N+1)+i;fs.append((a,a+1,a+N+2,a+N+1))
o=mesh('Lagoon actual moving wave mesh',vs,fs,water);o.shape_key_add(name='Basis')
for name,phase in [('Swell A',0),('Swell B',pi/2)]:
 k=o.shape_key_add(name=name);k.slider_min=-1;k.slider_max=1
 for i,(x,y,z) in enumerate(vs):k.data[i].co.z=z+.038*sin(.85*x+1.4*y+phase)+.014*cos(2.4*y-.5*x+phase)
 for f in range(1,61,3):k.value=cos(f*.30+phase);k.keyframe_insert('value',frame=f)
# Rebuild shore and islands with textured organic contours, irregular profiles.
def island(name,loc,scale,seed,m):
 rr=random.Random(seed);N=34;M=16;vs=[];fs=[]
 for j in range(M+1):
  u=j/M
  for i in range(N):
   a=2*pi*i/N;rad=(1-u)**.75*(1+.13*sin(3*a+seed)+.08*cos(7*a+4*u));z=scale[2]*(u**.77)*(1+.15*sin(3*a+seed)*(1-u))
   vs.append((loc[0]+scale[0]*rad*cos(a),loc[1]+scale[1]*rad*sin(a),loc[2]+z))
 for j in range(M):
  for i in range(N):
   a=j*N+i;fs.append((a,j*N+(i+1)%N,(j+1)*N+(i+1)%N,a+N))
 return mesh(name,vs,fs,m)
for i,(x,y,scal) in enumerate([(-17,31,(10,6,6)),(8,36,(6,3,3.8)),(24,52,(9,5,5.1)),(-2,56,(10,5,4.0)),(39,70,(13,5,7.2))]):
 m=bpy.data.materials.new('Atmospheric island '+str(i));m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.025+.015*i,.12+.03*i,.11+.045*i,1)
 island('Modeled distant island '+str(i),(x,y,.01),scal,20+i,m)
# Hero sky: volumetric-looking cloud sculpture built in world coordinates.
cloud=bpy.data.materials.new('Cloud softly lit white');cloud.use_nodes=True;b=cloud.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(.85,.88,.92,1);b.inputs['Roughness'].default_value=.9;b.inputs['Subsurface Weight'].default_value=.10;b.inputs['Emission Color'].default_value=(.82,.86,.92,1);b.inputs['Emission Strength'].default_value=.18
for i,(x,y,z,sz) in enumerate([(-19,45,19,4.8),(-9,55,26,4.7),(19,53,21,5.5),(35,65,24,7.2),(3,70,19,2.7),(-32,62,20,6.7)]):
 d=bpy.data.metaballs.new('Cloud bank '+str(i));d.resolution=.55;d.render_resolution=.32;o=bpy.data.objects.new('Animated sculpted cumulus '+str(i),d);s.collection.objects.link(o);o.location=(x,y,z);d.materials.append(cloud)
 for k in range(24):
  e=d.elements.new();e.co=(R.uniform(-1.1,1.1)*sz,R.uniform(-.45,.45)*sz,R.uniform(-.4,.42)*sz);e.radius=R.uniform(.27,.53)*sz;e.stiffness=1.6
 for f,dx in [(1,0),(60,.36)]:o.location.x=x+dx;o.keyframe_insert('location',frame=f,index=0)
# Strong golden directional highlights but retain a bright sapphire visible sky.
for o in s.objects:
 if o.type=='LIGHT':
  if o.name=='Golden dawn sun':o.data.energy=3.0;o.data.color=(1,.76,.49);o.location=(-12,-4,16);o.rotation_euler=(Vector((0,8,1))-o.location).to_track_quat('-Z','Y').to_euler();o.data.angle=math.radians(8)
  elif o.name=='Warm feather key':o.data.energy=460
  elif o.name=='Soft cyan sky bounce':o.data.energy=600
for n in s.world.node_tree.nodes:
 if n.type=='VALTORGB':
  n.color_ramp.elements[0].color=(.58,.65,.59,1);n.color_ramp.elements[1].color=(.065,.36,.78,1);n.color_ramp.elements[2].color=(.012,.12,.43,1)
  n.color_ramp.elements[1].position=.16
 if n.type=='TEX_SKY':n.sun_elevation=math.radians(28)
# Richer warm/cool contrast on mossy rocks.
for n in bpy.data.materials['Basalt sandstone - ochre seams and blue slate'].node_tree.nodes:
 if n.type=='VALTORGB':n.color_ramp.elements[0].color=(.040,.038,.023,1);n.color_ramp.elements[1].color=(.19,.12,.06,1);n.color_ramp.elements[2].color=(.49,.31,.12,1)
 if n.type=='BUMP':n.inputs['Strength'].default_value=.20;n.inputs['Distance'].default_value=.08
# Continuous tracking flight in a wide establishing composition.
cam=s.camera;cam.animation_data_clear();cam.data.lens=40;cam.data.dof.aperture_fstop=6.3
for f,c,t in [(1,(.0,-8.2,3.4),(-.28,7,3.75)),(30,(.72,-7.95,3.45),(.45,7,3.8)),(48,(1.48,-7.7,3.50),(1.1,7,3.85))]:
 cam.location=c;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.cycles.samples=48;s.cycles.use_denoising=False;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.20
s.frame_end=48;s.frame_set(24);s.render.resolution_x=720;s.render.resolution_y=405;s.render.filepath=str(P/'r23-lagoon-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Lagoon.blend'),compress=True);bpy.ops.render.render(write_still=True)
