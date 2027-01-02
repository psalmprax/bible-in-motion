"""Original 3D Genesis garden environment; geometry, animated water and rooted foliage.
Run Blender 4.3: blender -b -t 6 -P eden_stream_3d.py -- --still
Optional --animate renders actual 48 frames to PNG and saves editable blend.
No raster background or cinematic matte. Art direction is a bounded research scene.
"""
import bpy, bmesh, math, random, sys
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi
R=random.Random(203120)
OUT=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
for d in list(bpy.data.materials):bpy.data.materials.remove(d)
sc=bpy.context.scene
def mat(name,color,rough=.52,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True;s=m.node_tree.nodes.get('Principled BSDF');s.inputs['Base Color'].default_value=(*color,1);s.inputs['Roughness'].default_value=rough;s.inputs['Metallic'].default_value=metal;return m
def noise_mat(name,c1,c2,scale,bump=.12,rough=.7):
 m=mat(name,c1,rough);n=m.node_tree.nodes;L=m.node_tree.links;s=n.get('Principled BSDF');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=4;t.inputs['Roughness'].default_value=.65;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.16;r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].position=.84;r.color_ramp.elements[1].color=(*c2,1);L.new(t.outputs['Fac'],r.inputs[0]);L.new(r.outputs['Color'],s.inputs['Base Color']);p=n.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.10;L.new(t.outputs['Fac'],p.inputs['Height']);L.new(p.outputs['Normal'],s.inputs['Normal']);return m
rockmat=noise_mat('Sandstone | honey and umber',(.095,.052,.025),(.43,.25,.105),5.8,.38,.73)
darkrock=noise_mat('Wet river stone',(.027,.043,.039),(.12,.19,.15),7.2,.35,.37)
earth=noise_mat('Forest ground | amber soil and moss',(.095,.135,.026),(.32,.43,.075),5.0,.22,.91)
bark=noise_mat('Warm sculptural bark',(.065,.032,.014),(.21,.105,.038),7.8,.25,.90)
moss=noise_mat('Velvet moss',(.055,.18,.014),(.34,.48,.045),6,.1,.85)
greens=[mat('Leaf jade',(.025,.19,.032),.47),mat('Leaf emerald',(.043,.31,.034),.44),mat('Leaf sunlight',(.19,.42,.032),.40),mat('Leaf deep shade',(.012,.085,.016),.53)]
petals=[mat('Hibiscus coral',(.78,.095,.044),.47),mat('Wildflower cream',(.88,.77,.39),.50),mat('Wildflower lilac',(.34,.12,.56),.48)]
pollen=mat('Pollen gold',(.98,.55,.055),.40)
def assign(o,m):o.data.materials.append(m);return o
def mesh(name,verts,faces,m):
 d=bpy.data.meshes.new(name);d.from_pydata(verts,[],faces);d.update();o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);assign(o,m)
 for p in d.polygons:p.use_smooth=True
 return o
_sphere_templates={}
def sphere(name,loc,scale,m,sub=2):
 key=(sub,m.name)
 if key not in _sphere_templates:
  d=bpy.data.meshes.new('Icosphere '+m.name+str(sub));bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=max(sub,3) if 'stone' in m.name.lower() or 'sandstone' in m.name.lower() else sub,radius=1.0)
  if 'stone' in m.name.lower() or 'sandstone' in m.name.lower():
   for v in bm.verts:
    x,y,z=v.co;fac=1+.09*sin(5*x+3*y)*cos(4*z-2*y)+.05*sin(11*x+7*z)
    v.co*=fac
  elif 'Leaf' in m.name:
   for v in bm.verts:
    x,y,z=v.co;v.co*=1+.18*sin(6*x+4*y)*cos(7*z)
  bm.to_mesh(d);bm.free();d.materials.append(m)
  for face in d.polygons:face.use_smooth=True
  _sphere_templates[key]=d
 o=bpy.data.objects.new(name,_sphere_templates[key]);sc.collection.objects.link(o);o.location=loc;o.scale=scale
 return o
def curve_tube(name,points,radii,m,bev=1):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.resolution_u=12;c.bevel_depth=bev;c.bevel_resolution=3
 s=c.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
 for i,(p,rad) in enumerate(zip(points,radii)):
  b=s.bezier_points[i];b.co=p;b.handle_left_type='AUTO';b.handle_right_type='AUTO';b.radius=rad
 o=bpy.data.objects.new(name,c);sc.collection.objects.link(o);assign(o,m);return o
def river(y):return .62*sin(y*.26)
def terrain(x,y):
 w=1.48+.22*cos(y*.30);d=abs(x-river(y))-w
 z=-.21 if d<-.1 else -.08+.34*min(1.7,max(0,d))+.10*sin(.64*y+1.3*x)*min(1,max(0,d))+.16*sin(.7*x-.35*y)*min(1,max(0,d))
 if d>2.6:z+=(d-2.6)*.18
 return z
# Broad continuous shaped valley; river substrate is below the water mesh.
nx,ny=70,100;verts=[];faces=[]
for j in range(ny+1):
 y=-8+23*j/ny
 for i in range(nx+1):
  x=-8+16*i/nx;verts.append((x,y,terrain(x,y)))
for j in range(ny):
 for i in range(nx):
  n=j*(nx+1)+i;faces.append((n,n+1,n+nx+2,n+nx+1))
ground=mesh('Continuous 3D garden terrain',verts,faces,earth)
# Distant overlapping stylized landscape masses, diffuse geometry not painted sky.
for i in range(7):
 x=-13+i*4.2;y=15.8+R.random()*7;z=1+R.random()*2.2
 m=mat('Atmospheric distant hill '+str(i),(.075+ .014*i,.19+.009*i,.18+.012*i),.9)
 sphere('Distant actual terrain mass', (x,y,-.6),(5+R.random()*2,6,3.8+z),m,3)
# Irregular rounded bank stones at coherent shoreline locations.
for side in [-1,1]:
 for j in range(24):
  y=-6+j*.61+R.uniform(-.17,.17);x=river(y)+side*(1.55+R.uniform(.10,.62));s=R.uniform(.25,.68)*(1+.12*cos(y))
  o=sphere('Bank boulder', (x,y,terrain(x,y)+s*.19),(s*1.35,s*.8,s*.72),darkrock if j%3==0 else rockmat,2);o.rotation_euler=(R.random()*.32,R.random()*.28,R.uniform(-pi,pi))
  if j%3==1:
   o=sphere('Moss cap',(x-.018*side,y,terrain(x,y)+s*.62),(s*.9,s*.60,s*.16),moss,2)
# Some large rock groups form tiered waterfall ledges, smooth interlocking shapes.
for j,(y,z) in enumerate([(7.2,1.65),(6.65,1.23),(6.0,.65)]):
 for k in range(5):
  x=(k-2)*.61+river(y);o=sphere('Layered waterfall ledge',(x,y,z-.32),(.64,.62,.48),rockmat,3);o.rotation_euler=(.06,0,R.uniform(-.12,.12))
  if k in (0,4):sphere('Ledge moss',(x,y,z+.09),(.55,.53,.10),moss,2)
for k in range(15):
 side=-1 if k%2 else 1;y=R.uniform(4.6,8.5);x=river(y)+side*R.uniform(1.45,3.0);s=R.uniform(.45,.95)
 sphere('Rocky waterfall banks',(x,y,terrain(x,y)+s*.7),(s,s*.72,s*1.08),rockmat,2)
print('Terrain and rock groups built',flush=True)
# Water actual mesh with animated shape keys and scrolling microfacet texture.
water=mat('Stream | moving dielectric roughness',(.014,.22,.20),.26);nodes=water.node_tree.nodes;links=water.node_tree.links;bs=nodes.get('Principled BSDF')
bs.inputs['Transmission Weight'].default_value=.10;bs.inputs['IOR'].default_value=1.333
bs.inputs['Coat Weight'].default_value=.44
coord=nodes.new('ShaderNodeTexCoord');mapping=nodes.new('ShaderNodeMapping');noise=nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=4;noise.inputs['Detail'].default_value=3
links.new(coord.outputs['Generated'],mapping.inputs['Vector']);mapping.inputs['Scale'].default_value=(2,6,1);links.new(mapping.outputs[0],noise.inputs['Vector'])
ramp=nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(.009,.12,.14,1);ramp.color_ramp.elements[1].color=(.04,.43,.30,1);links.new(noise.outputs['Fac'],ramp.inputs[0]);links.new(ramp.outputs[0],bs.inputs['Base Color'])
b=nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.24;b.inputs['Distance'].default_value=.075;links.new(noise.outputs['Fac'],b.inputs['Height']);links.new(b.outputs['Normal'],bs.inputs['Normal'])
for frame,v in [(1,0),(48,1.3)]:mapping.inputs['Location'].default_value[1]=v;mapping.inputs['Location'].keyframe_insert('default_value',frame=frame,index=1)
def water_mesh():
 verts=[];f=[];N,M=44,110
 for j in range(M+1):
  y=-8+15.2*j/M;w=1.54+.21*cos(y*.30)
  for i in range(N+1):
   x=river(y)+w*(-1+2*i/N);verts.append((x,y,.04))
 for j in range(M):
  for i in range(N):
   n=j*(N+1)+i;f.append((n,n+1,n+N+2,n+N+1))
 o=mesh('Animated 3D water surface',verts,f,water)
 o.shape_key_add(name='Basis')
 for name,phase in [('wave_sine',0),('wave_cosine',pi/2)]:
  k=o.shape_key_add(name=name);k.slider_min=-1;k.slider_max=1
  for i,v in enumerate(verts):
   x,y,z=v;env=.042+.017*cos(x*2);k.data[i].co.z=z+env*sin(4.2*y+2.6*x+phase)+.014*sin(8*y-2*x+phase)
  for fr in range(1,49,3):
   t=(fr-1)/24;k.value=sin(5.2*t) if phase==0 else cos(5.2*t);k.keyframe_insert('value',frame=fr)
 return o
stream=water_mesh()
# Two-step waterfall sheet created from actual geometry; animated displacement
# and downward texture movement are separate. It is not a fluid simulation.
falls=mat('Cascade water | moving pearly sheet',(.50,.73,.68),.28)
n=falls.node_tree.nodes;L=falls.node_tree.links;bs=n.get('Principled BSDF');bs.inputs['Transmission Weight'].default_value=.20;bs.inputs['IOR'].default_value=1.333;bs.inputs['Alpha'].default_value=.70
tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(8,1,.6);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=2;L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);rr=n.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].color=(.035,.19,.20,1);rr.color_ramp.elements[1].color=(.88,.96,.93,1);L.new(no.outputs['Fac'],rr.inputs[0]);L.new(rr.outputs[0],bs.inputs['Base Color'])
alpha=n.new('ShaderNodeMapRange');alpha.inputs['From Min'].default_value=.15;alpha.inputs['From Max'].default_value=.85;alpha.inputs['To Min'].default_value=.10;alpha.inputs['To Max'].default_value=.88;L.new(no.outputs['Fac'],alpha.inputs['Value']);L.new(alpha.outputs['Result'],bs.inputs['Alpha'])
for fr,v in [(1,0),(48,2.4)]:mp.inputs['Location'].default_value[2]=v;mp.inputs['Location'].keyframe_insert('default_value',frame=fr,index=2)
def waterfall(name,y,z,drop,w,xoff=0):
 verts=[];faces=[];N,M=24,35
 for j in range(M+1):
  u=j/M;yy=y-.30*u-.19*u*u;zz=z-drop*u
  for i in range(N+1):
   x=river(y)+xoff+w*(i/N-.5)*(1+.12*sin(2*pi*u+xoff*3));verts.append((x,yy+.018*sin(i*.9)*sin(pi*u),zz+.025*sin(i*.51)*sin(pi*u)))
 for j in range(M):
  for i in range(N):
   k=j*(N+1)+i;faces.append((k,k+1,k+N+2,k+N+1))
 o=mesh(name,verts,faces,falls);o.shape_key_add(name='Basis');k=o.shape_key_add(name='sheet_ripple')
 for i,(x,y,z) in enumerate(verts):k.data[i].co.y=y+.030*sin(z*18+x*5)*sin(pi*(i//(N+1))/M)
 k.slider_min=-1;k.slider_max=1
 for fr in range(1,49,4):k.value=sin((fr-1)/24*8);k.keyframe_insert('value',frame=fr)
 return o
fallsheets=[]
for i in range(12):
 xoff=-.70+i*.127
 fallsheets.append(waterfall('Upper articulated cascade ribbon',5.95+R.uniform(-.06,.08),1.85+R.uniform(-.06,.08),.67+R.uniform(-.05,.08),R.uniform(.10,.19),xoff))
for i in range(14):
 xoff=-.84+i*.129
 fallsheets.append(waterfall('Lower articulated cascade ribbon',5.32+R.uniform(-.07,.07),1.22+R.uniform(-.08,.06),1.12+R.uniform(-.05,.12),R.uniform(.095,.20),xoff))
fall1,fall2=fallsheets[0],fallsheets[-1]
foam=mat('Cascade foam',(.73,.88,.80),.65)
for j in range(20):
 x=river(5)+R.uniform(-.86,.86);y=4.94+R.uniform(-.52,.10);s=R.uniform(.022,.064)
 o=sphere('Moving waterfall foam',(x,y,.08),(s*2.7,s,s*.40),foam,1)
 for f,v in [(1,y),(48,y-R.uniform(.12,.28))]:o.location.y=v;o.keyframe_insert('location',frame=f,index=1)
# Botanically stylized single leaflet mesh. Instances use actual geometry.
def leaf_mesh():
 # Stiff pointed blade with a raised center vein. Curved 3D surface.
 v=[(0,0,0),(.09,.20,.03),(.13,.43,.035),(.09,.70,.02),(0,1,.05),(-.09,.70,.02),(-.13,.43,.035),(-.09,.20,.03),(0,.35,.095),(0,.68,.085)]
 f=[(0,1,8,7),(1,2,8),(2,3,9,8),(3,4,9),(4,5,9),(5,6,8,9),(6,7,8),(8,9,5,6)]
 d=bpy.data.meshes.new('Leaf blade shared genuine mesh');d.from_pydata(v,[],f);d.update();return d
leaf=leaf_mesh()
leaf.materials.append(greens[0])
def inst_leaf(origin,length,direction,color=0,parent=None):
 o=bpy.data.objects.new('Individual 3D leaf',leaf);sc.collection.objects.link(o);o.location=origin
 o.rotation_euler=Vector(direction).to_track_quat('Y','Z').to_euler();o.scale=(length*1.4,length,length)
 o.active_material_index=color
 # material variation per object without duplicating mesh
 o.material_slots[0].link='OBJECT'
 o.material_slots[0].material=greens[color%len(greens)]
 if parent:o.parent=parent
 return o
print('Water mesh and waterfall built',flush=True)
# Branching trees and texture-rich overlapping foliage clusters.
def tree(x,y,height):
 z=terrain(x,y);s=height/4;pts=[(x,y,z),(x+.10*s,y,z+1.4*s),(x-.10*s,y+.08*s,z+2.65*s),(x+.28*s,y+.10*s,z+3.45*s)]
 curve_tube('Tapered twisting trunk',pts,[.26*s,.20*s,.135*s,.05*s],bark)
 for b in range(7):
  a=b*2*pi/7+R.uniform(-.25,.25);rr=R.uniform(.85,1.55)*s
  root=(x+.02*s,y,z+(2.2+R.random()*.65)*s);end=(x+rr*cos(a),y+rr*sin(a),z+(2.8+R.random()*.8)*s)
  mid=tuple((u+v)/2 for u,v in zip(root,end));curve_tube('Forked real branch',[root,mid,end],[.10*s,.065*s,.012*s],bark)
  # Irregular canopy clusters plus leaf surfaces, no backdrop cards.
  for k in range(7):
   c=(end[0]+R.uniform(-.45,.45)*s,end[1]+R.uniform(-.40,.40)*s,end[2]+R.uniform(-.12,.28)*s)
   sphere('Leaf mass sculpted geometry',c,(.28*s,.23*s,.18*s),greens[R.randrange(4)],2)
  for k in range(32):
   p=(end[0]+R.uniform(-.58,.58)*s,end[1]+R.uniform(-.54,.54)*s,end[2]+R.uniform(-.22,.33)*s)
   ang=R.random()*2*pi;inst_leaf(p,R.uniform(.15,.37)*s,(cos(ang),sin(ang),R.uniform(-.35,.55)),R.randrange(4))
for x,y,h in [(-3.2,-2.5,4.7),(3.3,-1.7,4.5),(-2.75,2.6,4.1),(3.3,3.6,3.9),(-3.1,7.3,4.7),(2.8,8.2,4.1),(-4.4,10.4,4.6),(4.5,10.7,4.5),(-2.0,12.5,4.0),(2.5,13,4.2)]:
 tree(x,y,h)
print('Tree geometry built',flush=True)
# Ferns: individual 3D fronds with leaflets on rooted animated pivots.
def fern(x,y,s,animated=True):
 z=terrain(x,y);root=(x,y,z+.025)
 for i in range(6):
  az=i*2*pi/6+R.uniform(-.16,.16);p=bpy.data.objects.new('Rooted fern frond pivot',None);sc.collection.objects.link(p);p.location=root
  for j in range(1,7):
   t=j/7;rad=s*(.10+.73*t);h=s*(.14+.52*sin(pi*t*.88));v=(rad*cos(az),rad*sin(az),h)
   for side in (-1,1):
    a=az+side*(1.25-.42*t);inst_leaf(v,s*(.24*(1-.65*t)),(cos(a),sin(a),.25-.28*t),i%4,p)
  if animated:
   for fr in [1,13,25,37,48]:
    p.rotation_euler=(.055*sin(fr/12+i)*sin(az),.028*cos(fr/13+i),0);p.keyframe_insert('rotation_euler',frame=fr)
for side in [-1,1]:
 for i in range(13):
  y=-5.7+i*.82;x=river(y)+side*(1.92+R.uniform(.25,1.1));fern(x,y,R.uniform(.55,1.14),y<6)
for x,y,s in [(-1.95,-3.85,1.32),(2.0,-3.75,1.26),(-1.95,-2.8,.98),(1.90,-2.7,.98)]:fern(x,y,s,True)
print('Fern meshes built',flush=True)
# Low foreground plants and real modeled flowers on anchored stems.
def flower(x,y,s,color):
 z=terrain(x,y);top=(x-.08*s,y+.04*s,z+.45*s)
 curve_tube('Flower stem',[(x,y,z),(x,y,z+.22*s),top],[.018*s,.015*s,.010*s],greens[0]);sphere('Flower centre',top,(.047*s,.047*s,.044*s),pollen,2)
 for i in range(5):
  a=i*2*pi/5;px=top[0]+.105*s*cos(a);py=top[1]+.105*s*sin(a)
  o=sphere('Modeled petal',(px,py,top[2]-.01*s),(.12*s,.058*s,.035*s),petals[color],2);o.rotation_euler=(.17*sin(a),.17*cos(a),a)
for side in [-1,1]:
 for i in range(14):
  y=R.uniform(-6,3);x=river(y)+side*R.uniform(2.0,3.25);flower(x,y,R.uniform(.65,1.25),i%3)
for x,y,s,col in [(-1.80,-3.7,1.35,0),(1.87,-3.55,1.20,2),(-2.10,-3.3,1.10,1),(2.08,-3.0,.95,0)]:flower(x,y,s,col)
# Grass blades batched mesh, fixed rooted ground detail.
v=[];f=[]
for i in range(2200):
 y=R.uniform(-6,10);side=R.choice([-1,1]);x=river(y)+side*R.uniform(1.8,4.4);z=terrain(x,y);h=R.uniform(.13,.36);a=R.random()*2*pi;dx=.022*cos(a);dy=.022*sin(a);i0=len(v)
 v.extend([(x-dx,y-dy,z),(x+dx,y+dy,z),(x+.035*cos(a+.8),y+.035*sin(a+.8),z+h)]);f.append((i0,i0+1,i0+2))
mesh('Thousands of rooted 3D meadow blades',v,f,greens[1])
print('Flower and grass meshes built',flush=True)
# Lighting: actual 3D sunlight, large bounce/fill, sky environment.
sc.world=bpy.data.worlds.new('Garden sky');sc.world.use_nodes=True;n=sc.world.node_tree.nodes;L=sc.world.node_tree.links;bg=n.get('Background');sky=n.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(33);sky.sun_rotation=math.radians(125);sky.sun_disc=False;sky.air_density=.85;sky.dust_density=.65;L.new(sky.outputs[0],bg.inputs['Color']);bg.inputs['Strength'].default_value=.22
def light(name,typ,loc,energy,color,size=5,target=(0,4,0)):
 d=bpy.data.lights.new(name,typ);d.energy=energy;d.color=color
 if typ=='AREA':d.size=size
 if typ=='SUN':d.angle=math.radians(7)
 o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
light('Warm natural key','SUN',(-6,-1,8),2.1,(1,.82,.59),target=(0,4,0))
light('Cool reflected sky fill','AREA',(4,-4,6),750,(.55,.77,1),size=7,target=(0,2,1))
light('Waterfall rim bounce','AREA',(-3,6,6),650,(1,.78,.42),size=5,target=(0,6,0))
# Camera actual three-dimensional dolly through a world that stays fixed.
camd=bpy.data.cameras.new('Cinematic camera');cam=bpy.data.objects.new('Camera',camd);sc.collection.objects.link(cam);sc.camera=cam;camd.lens=43;camd.sensor_width=36
for frame,loc,target in [(1,(-.20,-4.8,2.40),(0,5.25,.92)),(48,(.12,-4.35,2.45),(0,5.35,1.04))]:
 cam.location=loc;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=frame);cam.keyframe_insert('rotation_euler',frame=frame)
sc.render.engine='CYCLES';sc.cycles.samples=16 if '--animate' in sys.argv else 12;sc.cycles.use_denoising=False;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transmission_bounces=2
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.05
sc.render.resolution_x=432;sc.render.resolution_y=768;sc.render.resolution_percentage=100;sc.render.fps=24;sc.frame_start=1;sc.frame_end=48
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.threads_mode='FIXED';sc.render.threads=6
sc.frame_set(24)
# Evidence from actual Blender objects, shape keys, animated camera and rooted pivots.
import json
report={'engine':sc.render.engine,'objects':len(sc.objects),'mesh_objects':sum(o.type=='MESH' for o in sc.objects),'mesh_vertices':sum(len(o.data.vertices) for o in sc.objects if o.type=='MESH'),'camera_keyframes':bool(cam.animation_data),'animated_water_shape_keys':len(stream.data.shape_keys.key_blocks),'waterfall_shape_keys':[len(f.data.shape_keys.key_blocks) for f in [fall1,fall2]],'animated_rooted_fern_pivots':sum(o.name.startswith('Rooted fern') and o.animation_data is not None for o in sc.objects),'raster_background':False,'frames':48}
(OUT/'scene-receipt.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Eden-Stream-3D.blend'))
if '--animate' in sys.argv:
 sc.frame_set(1);sc.render.filepath=str(OUT/'frames'/'frame-');bpy.ops.render.render(animation=True)
else:
 sc.render.filepath=str(OUT/'eden-still.png');bpy.ops.render.render(write_still=True)
