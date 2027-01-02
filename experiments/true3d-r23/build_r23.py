"""Eden R23: authored geometry, physically shaded 3D set, animated original bird rig.
No image backplate, music, or external assets. Blender 4.3.
"""
import bpy,bmesh,math,random,sys
from pathlib import Path
from mathutils import Vector
from mathutils.noise import noise_vector,fractal
from math import sin,cos,pi
P=Path(__file__).resolve().parent
R=random.Random(310732)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
for m in list(bpy.data.materials):bpy.data.materials.remove(m)
s=bpy.context.scene
def mat(name,c,rough=.6,metal=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*c,1)
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
 return m,b
def noise_mat(name,colors,scale,rough=.72,bump=.2,strata=False):
 m,b=mat(name,colors[0],rough);N=m.node_tree.nodes;L=m.node_tree.links
 t=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(1,1,6 if strata else 1);L.new(t.outputs['Object'],v.inputs[0])
 n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4;n.inputs['Roughness'].default_value=.65;L.new(v.outputs[0],n.inputs[0])
 r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.15;r.color_ramp.elements[0].color=(*colors[0],1);r.color_ramp.elements[1].position=.85;r.color_ramp.elements[1].color=(*colors[-1],1)
 if len(colors)>2:r.color_ramp.elements.new(.5).color=(*colors[1],1)
 L.new(n.outputs['Fac'],r.inputs[0]);L.new(r.outputs['Color'],b.inputs['Base Color'])
 k=N.new('ShaderNodeBump');k.inputs['Strength'].default_value=bump;k.inputs['Distance'].default_value=.14;L.new(n.outputs['Fac'],k.inputs['Height']);L.new(k.outputs[0],b.inputs['Normal']);return m
stone=noise_mat('Basalt sandstone - ochre seams and blue slate',[(.037,.048,.045),(.18,.115,.065),(.46,.29,.12)],2.8,.87,.42,True)
moss=noise_mat('Moss velvet - jade to golden fern',[(.012,.045,.02),(.045,.15,.035),(.20,.36,.065)],5,.84,.30)
soil=noise_mat('Forest soil - leaf litter and moss',[(.040,.026,.014),(.12,.095,.037),(.12,.21,.045)],3,.95,.25)
bark=noise_mat('Weathered dark bark',[(.022,.012,.008),(.09,.044,.019),(.27,.12,.038)],5,.92,.35,True)
leafm=[]
for i,c in enumerate([(.018,.075,.026),(.024,.135,.044),(.07,.24,.065),(.21,.36,.07),(.09,.24,.14)]):
 m,b=mat('Leaf jewel palette '+str(i),c,.46);b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Coat Weight'].default_value=.16;leafm.append(m)
flower=[]
for c in [(.65,.20,.055),(.72,.09,.13),(.44,.16,.49),(.90,.73,.40)]:
 flower.append(mat('Wild petal '+str(len(flower)),c,.43)[0])
gold=mat('Stamen amber',(.93,.42,.04),.43)[0]
foam=mat('Foam pearl',(.74,.90,.85),.38)[0]
def mesh(name,vs,fs,mats,ids=None,smooth=True):
 d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();o=bpy.data.objects.new(name,d);s.collection.objects.link(o)
 for m in mats:d.materials.append(m)
 for i,p in enumerate(d.polygons):
  p.use_smooth=smooth
  if ids:p.material_index=ids[i]
 return o
def tube(name,pts,rs,m,seg=10):
 vs=[];fs=[]
 for j,p in enumerate(pts):
  p=Vector(p);axis=Vector(pts[min(j+1,len(pts)-1)])-Vector(pts[max(0,j-1)]);axis.normalize()
  u=axis.cross(Vector((0,0,1)))
  if u.length<.05:u=axis.cross(Vector((1,0,0)))
  u.normalize();v=axis.cross(u)
  for k in range(seg):vs.append(tuple(p+rs[j]*(cos(2*pi*k/seg)*u+sin(2*pi*k/seg)*v)))
 for j in range(len(pts)-1):
  a=j*seg
  for k in range(seg):fs.append((a+k,a+(k+1)%seg,a+seg+(k+1)%seg,a+seg+k))
 fs.extend([tuple(range(seg-1,-1,-1)),tuple(range((len(pts)-1)*seg,len(pts)*seg))])
 return mesh(name,vs,fs,[m])
def rock(name,loc,scale,seed,m=stone):
 # Horizontal fractures, broad flat faces and randomized but coherent profile.
 rr=random.Random(seed);N=11;M=8;vs=[];fs=[]
 for j in range(M):
  t=j/(M-1);z=(2*t-1)
  ring=sin(pi*(.08+.84*t))**.35
  for k in range(N):
   a=2*pi*k/N;factor=ring*(1+.12*sin(3*a+seed)+.10*cos(5*a+2*j))
   vs.append((scale[0]*factor*cos(a)+.11*scale[0]*sin(j+seed),scale[1]*factor*sin(a),scale[2]*(z+.045*sin(a*3+seed))))
 for j in range(M-1):
  for k in range(N):
   x=j*N+k;fs.append((x,j*N+(k+1)%N,(j+1)*N+(k+1)%N,x+N))
 fs.extend([tuple(range(N-1,-1,-1)),tuple(range((M-1)*N,M*N))])
 o=mesh(name,vs,fs,[m],smooth=False);o.location=loc
 bevel=o.modifiers.new('Soft weathered fractures','BEVEL');bevel.width=.075;bevel.segments=2
 norm=o.modifiers.new('Weighted stone normals','WEIGHTED_NORMAL');return o
def terrain(x,y):
 # Winding river channel with banks on both sides.
 cx=.36*sin(.31*y)+.58*sin(.14*y);w=2.0+.28*cos(.32*y)
 d=abs(x-cx)-w
 return -.23 if d<-.15 else -0.02+.32*max(0,d)+.25*sin(x*1.35+y*.31)*min(max(d,0),1.2)+.18*cos(y*.61-x*.4)*min(max(d,0),1.6)
# Long meandering watercourse, no planar matte.
n=85;m=110;vs=[];fs=[]
for j in range(m+1):
 y=-13+39*j/m
 for i in range(n+1):
  x=-19+38*i/n;vs.append((x,y,terrain(x,y)))
for j in range(m):
 for i in range(n):
  a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
mesh('Sculpted riparian terrain',vs,fs,[soil])
# Granite escarpment creates actual composed framing, and depth behind the river.
for i in range(40):
 side=-1 if i%2 else 1;y=R.uniform(3.5,19);x=side*R.uniform(4.0,12.0)
 z=terrain(x,y)+R.uniform(.6,1.9);scal=(R.uniform(1,3.1),R.uniform(1,3),R.uniform(1.0,4))
 o=rock('Stratified escarpment %02d'%i,(x,y,z),scal,300+i);o.rotation_euler[2]=R.uniform(-1.4,1.4)
 if i%3==0:rock('Moss on escarpment', (x,y,z+scal[2]*.73),(scal[0]*.85,scal[1]*.83,.19),700+i,moss)
# Waterfall cliff behind focal river. Offset cascades, some receding into view.
for i in range(21):
 x=(i%7-3)*1.5;y=14.9+(i//7)*.4;z=1.0+(i//7)*1.78
 rock('Waterfall cliff strata %02d'%i,(x,y,z),(1.2,1.4,1.3),900+i)
# Sculpted distant ridges, stepped atmosphere by distance.
for band,(y,base,col) in enumerate([(30,7,(.025,.10,.10)),(45,11,(.050,.15,.17)),(67,14,(.10,.23,.27)),(90,17,(.20,.34,.38))]):
 mtl=mat('Distant atmospheric ridge '+str(band),col,.92)[0];vs=[];fs=[];N=68;M=15
 for j in range(M+1):
  for i in range(N+1):
   x=-55+110*i/N;h=base*(.55+.21*sin(x*.13+band)+.17*cos(x*.29+band*2)+.10*sin(x*.6+band))
   yy=y+(j/M-.5)*18;z=h*(sin(pi*j/M)**.75)+1.2+1.4*sin(x*.09)
   vs.append((x,yy,z))
 for j in range(M):
  for i in range(N):
   a=j*(N+1)+i;fs.append((a,a+1,a+N+2,a+N+1))
 mesh('Ridgeline '+str(band),vs,fs,[mtl])
# Rippling smooth reflective jade river. Scrolling texture and keyed geometry.
water,b=mat('River - flowing emerald teal',(.012,.19,.16),.19);b.inputs['IOR'].default_value=1.333;b.inputs['Coat Weight'].default_value=.45;b.inputs['Transmission Weight'].default_value=.24
N=water.node_tree.nodes;L=water.node_tree.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(4,1.3,1);L.new(tc.outputs['Object'],mp.inputs[0])
nt=N.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=3.5;nt.inputs['Detail'].default_value=4;L.new(mp.outputs[0],nt.inputs[0])
r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.011,.075,.071,1);r.color_ramp.elements[1].color=(.029,.275,.21,1);L.new(nt.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
bump=N.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.32;bump.inputs['Distance'].default_value=.048;L.new(nt.outputs['Fac'],bump.inputs['Height']);L.new(bump.outputs[0],b.inputs['Normal'])
for fr,v in [(1,0),(60,1.7)]:mp.inputs['Location'].default_value[1]=v;mp.inputs['Location'].keyframe_insert('default_value',frame=fr,index=1)
vs=[];fs=[];Nx=42;Ny=116
for j in range(Ny+1):
 y=-13+27*j/Ny;cx=.36*sin(.31*y)+.58*sin(.14*y);w=2.02+.28*cos(.32*y)
 for i in range(Nx+1):vs.append((cx+w*(2*i/Nx-1),y,.055))
for j in range(Ny):
 for i in range(Nx):
  a=j*(Nx+1)+i;fs.append((a,a+1,a+Nx+2,a+Nx+1))
o=mesh('Running river surface',vs,fs,[water]);o.shape_key_add(name='Basis')
for name,phase in [('Traveling sine',0),('Traveling cosine',pi/2)]:
 k=o.shape_key_add(name=name);k.slider_min=-1;k.slider_max=1
 for i,(x,y,z) in enumerate(vs):k.data[i].co.z=z+.036*sin(4*y+2.4*x+phase)+.014*cos(8*y-1.6*x+phase)
 for f in range(1,61,3):k.value=cos((f-1)*.32+phase);k.keyframe_insert('value',frame=f)
# White water: curved geometry sheets with anisotropic flowing texture.
cascade,b=mat('Flowing waterfall sheets',(.22,.57,.60),.21);b.inputs['Transmission Weight'].default_value=.15;b.inputs['Coat Weight'].default_value=.38
N=cascade.node_tree.nodes;L=cascade.node_tree.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(12,3,.6);L.new(tc.outputs['Object'],mp.inputs['Vector']);nt=N.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=6;nt.inputs['Detail'].default_value=3;L.new(mp.outputs[0],nt.inputs[0])
rr=N.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].color=(.03,.22,.24,1);rr.color_ramp.elements[1].color=(.86,.97,.92,1);L.new(nt.outputs['Fac'],rr.inputs[0]);L.new(rr.outputs[0],b.inputs['Base Color'])
for f,v in [(1,0),(60,2.4)]:mp.inputs['Location'].default_value[2]=v;mp.inputs['Location'].keyframe_insert('default_value',frame=f,index=2)
for i in range(15):
 x=(i-7)*.215+.2;vs=[];fs=[];A=6;B=50
 for j in range(B+1):
  u=j/B;y=13.0-.52*u-1.0*u*u;z=5.75*(1-u)+.06
  for k in range(A+1):vs.append((x+(k/A-.5)*.24*(1+.15*sin(u*8+i)),y+.025*sin(i+u*30+k),z))
 for j in range(B):
  for k in range(A):
   a=j*(A+1)+k;fs.append((a,a+1,a+A+2,a+A+1))
 o=mesh('Animated waterfall ribbon %02d'%i,vs,fs,[cascade]);o.shape_key_add(name='Basis');k=o.shape_key_add(name='Water ripple');k.slider_min=-1;k.slider_max=1
 for z,(x,y,h) in enumerate(vs):k.data[z].co.y=y+.045*sin(h*10+i)*sin(pi*(z//(A+1))/B)
 for fr in range(1,61,4):k.value=sin(fr*.4+i);k.keyframe_insert('value',frame=fr)
# River stones and lush bank geometry planted at precise shoreline.
for side in [-1,1]:
 for j in range(46):
  y=-11+j*.54;x=.36*sin(.31*y)+.58*sin(.14*y)+side*R.uniform(2.15,3.1);z=terrain(x,y);q=R.uniform(.20,.72)
  rock('Bank stone', (x,y,z+.10),(q*1.25,q*.9,q*.65),1000+side*100+j,stone)
  if j%3==0:rock('Mossy shoulder',(x,y,z+q*.5),(q*.9,q*.75,.10),2000+j,moss)
# Curved leaf geometry (not billboards), with central crease and true tapered tip.
def leaflet(vs,fs,ids,root,direction,length,width,index,roll=0):
 root=Vector(root);direction=Vector(direction).normalized();side=direction.cross(Vector((0,0,1)))
 if side.length<.05:side=direction.cross(Vector((0,1,0)))
 side.normalize();normal=side.cross(direction);a=len(vs);segments=7
 for i in range(segments+1):
  t=i/segments;center=root+direction*length*t+normal*(.14*sin(pi*t)-.10*t*t)*length
  w=width*(sin(pi*t)**.82 if 0<t<1 else .018)
  for k in [-1,0,1]:
   p=center+side*w*k+normal*(abs(k)*-.12*w);vs.append(tuple(p))
 for i in range(segments):
  for k in (0,1):
   z=a+i*3+k;fs.append((z,z+1,z+4,z+3));ids.append(index)
def canopy(name,root,anchor,scale,seed,count=140):
 rr=random.Random(seed);vs=[];fs=[];ids=[]
 for k in range(count):
  theta=rr.uniform(0,2*pi);rad=rr.random()**.5*scale;dz=rr.uniform(-.35,.55)*scale
  pos=Vector(anchor)+Vector((rad*cos(theta),rad*sin(theta),dz))
  direction=(Vector((cos(theta),sin(theta),rr.uniform(-.4,.4)))+Vector((rr.uniform(-.5,.5),rr.uniform(-.5,.5),0))).normalized()
  length=rr.uniform(.35,.76)*(.65+.25*scale);leaflet(vs,fs,ids,tuple(pos),direction,length,length*.22,rr.choices(range(5),[15,28,30,15,12])[0])
 o=mesh(name,vs,fs,leafm,ids);# origin at branch point, animated sway not translation.
 o.location=anchor
 for v in o.data.vertices:v.co-=Vector(anchor)
 for f,ang in [(1,-.015),(16,.020),(31,-.012),(46,.018),(60,-.015)]:o.rotation_euler[1]=ang*cos(seed*.13);o.rotation_euler[0]=ang*sin(seed*.9);o.keyframe_insert('rotation_euler',frame=f)
 return o
# Major trees with believable branching; foreground silhouettes form a natural frame.
for ti,(x,y,h) in enumerate([(-4.9,-3,6.8),(5.4,-1.7,7.6),(-5.4,4.7,7.8),(5.4,6.5,8.4),(-6.4,11,7.6),(6.1,13,7.4),(-9.0,14,9.0),(10,13,8.5),(-8,4,8.3),(8,5.4,7.2)]):
 z=terrain(x,y);base=Vector((x,y,z));top=base+Vector((R.uniform(-.65,.65),.2,h));rad=.29+h*.035
 pts=[base,base+Vector((.12,.08,h*.25)),base+Vector((-.20,.15,h*.55)),top];tube('Rooted sculptural tree %02d'%ti,pts,[rad,rad*.8,rad*.54,rad*.19],bark,14)
 for k in range(6):
  az=2*pi*k/6+R.uniform(-.25,.25);root=base+Vector((0,.1,h*(.45+.063*k)));length=R.uniform(1.65,3.0);end=root+Vector((length*cos(az),length*sin(az),R.uniform(.65,1.50)))
  tube('Tapered branching bough',[root,root.lerp(end,.48)+Vector((0,0,.20)),end],[rad*.40,rad*.21,.045],bark,9)
  for k2 in range(2):
   a=az+(k2-.5)*1.30;last=end+Vector((cos(a)*.95,sin(a)*.95,.32));tube('Terminal twig',[end,last],[.05,.014],bark,7)
   canopy('Rooted living canopy',root,last,R.uniform(.9,1.6),ti*100+k*9+k2,120)
# Individual three-dimensional ferns and wildflowers along shore.
for i in range(175):
 side=-1 if i%2 else 1;y=R.uniform(-9.5,13.4);x=.36*sin(.31*y)+.58*sin(.14*y)+side*R.uniform(2.4,4.5);z=terrain(x,y);vs=[];fs=[];ids=[]
 height=R.uniform(.35,.90);base=Vector((x,y,z))
 for k in range(7):
  a=k*2*pi/7+R.random()*.2;d=Vector((cos(a),sin(a),.8))
  leaflet(vs,fs,ids,base,d,height,R.uniform(.06,.13),R.randrange(1,5))
 o=mesh('Rooted bank plant',vs,fs,leafm,ids);o.location=base
 for v in o.data.vertices:v.co-=base
 for fr,ang in [(1,-.022),(21,.025),(41,-.011),(60,.016)]:o.rotation_euler[1]=ang*cos(i);o.keyframe_insert('rotation_euler',frame=fr)
 if i%4==0:
  pt=base+Vector((.07,.04,height*.87));tube('Wildflower stem',[base,base.lerp(pt,.6),pt],[.012,.010,.008],leafm[1],6)
  vs=[];fs=[];ids=[]
  for k in range(5):leaflet(vs,fs,ids,pt,Vector((cos(k*2*pi/5),sin(k*2*pi/5),.24)),.14,.055,0)
  mesh('Wildflower bloom',vs,fs,[flower[i%4]],ids)
# Tiny real foam patches at cascade foot (keyed positions).
for i in range(42):
 rr=random.Random(400+i);x=rr.uniform(-1.4,1.8);y=rr.uniform(9.8,11.9)
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1,location=(x,y,.11));o=bpy.context.object;o.name='Animated foam fleck';o.scale=(rr.uniform(.06,.17),rr.uniform(.12,.30),.022);o.data.materials.append(foam)
 for f,dy in [(1,0),(60,-.82)]:o.location.y=y+dy;o.keyframe_insert('location',frame=f,index=1)
# Original 31-bone character, genuine native skinning. Move along a clear path.
with bpy.data.libraries.load(str(P/'baseline/true3d/Dove-Articulated-R21.blend'),link=False) as (src,dst):dst.collections=['DOVE_NATIVE_RIG']
col=dst.collections[0];s.collection.children.link(col);root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'));root.scale=(.96,.96,.96)
for fr,loc,angle in [(1,(-1.1,-.7,3.0),.09),(24,(-.10,-.44,3.18),.15),(48,(1.2,-.12,3.33),.23),(60,(1.8,.08,3.39),.28)]:
 root.location=loc;root.rotation_euler=(0,0,angle);root.keyframe_insert('location',frame=fr);root.keyframe_insert('rotation_euler',frame=fr)
# Sun and a warm soft rim separated from blue sky bounce.
def light(name,typ,loc,target,energy,color,size=5):
 d=bpy.data.lights.new(name,typ);d.energy=energy;d.color=color
 if typ=='SUN':d.angle=math.radians(7)
 else:d.size=size
 o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
light('Golden dawn sun','SUN',(-8,15,12),(1,-2,0),2.6,(1,.69,.34))
light('Soft cyan sky bounce','AREA',(2,-5,9),(0,1,3),840,(.50,.77,1),10)
light('Warm feather key','AREA',(-3,0,8),(0,0,3),520,(1,.88,.61),6)
light('Water surface highlight','AREA',(3,5,8),(0,1,0),640,(.72,.94,1),8)
# Camera visible sky gradient (procedural, no image), physical Nishita world bounce.
w=bpy.data.worlds.new('Dawn atmospheric sky');w.use_nodes=True;s.world=w;N=w.node_tree.nodes;L=w.node_tree.links;bg=N.get('Background');out=N.get('World Output');sky=N.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(16);sky.sun_rotation=math.radians(122);L.new(sky.outputs[0],bg.inputs[0]);bg.inputs['Strength'].default_value=.22
tc=N.new('ShaderNodeTexCoord');sep=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Normal'],sep.inputs[0]);a=N.new('ShaderNodeMath');a.operation='ABSOLUTE';L.new(sep.outputs['Z'],a.inputs[0]);rr=N.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].color=(.69,.44,.19,1);rr.color_ramp.elements[1].position=.68;rr.color_ramp.elements[1].color=(.018,.12,.24,1);rr.color_ramp.elements.new(.20).color=(.26,.40,.44,1);L.new(a.outputs[0],rr.inputs[0]);bg2=N.new('ShaderNodeBackground');L.new(rr.outputs[0],bg2.inputs[0]);bg2.inputs['Strength'].default_value=.95;lp=N.new('ShaderNodeLightPath');mi=N.new('ShaderNodeMixShader');L.new(lp.outputs['Is Camera Ray'],mi.inputs[0]);L.new(bg.outputs[0],mi.inputs[1]);L.new(bg2.outputs[0],mi.inputs[2]);L.new(mi.outputs[0],out.inputs['Surface'])
# Camera is a subtle continuous dolly, with room for environment storytelling.
d=bpy.data.cameras.new('Dawn tracking dolly');cam=bpy.data.objects.new('Dawn tracking dolly',d);s.collection.objects.link(cam);s.camera=cam;d.lens=42;d.sensor_width=36;d.dof.use_dof=True;d.dof.focus_object=root;d.dof.aperture_fstop=5.6
for f,c,t in [(1,(.0,-7.7,3.7),(-.40,5,2.9)),(30,(.75,-7.4,3.72),(.32,5,2.98)),(60,(1.75,-7.0,3.77),(1.18,5,3.05))]:
 cam.location=c;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.055;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=2
s.render.fps=24;s.frame_start=1;s.frame_end=60;s.render.resolution_x=720;s.render.resolution_y=405;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.35
s.frame_set(24)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Depth-of-Dawn.blend'),compress=True)
s.render.resolution_x=640;s.render.resolution_y=360;s.cycles.samples=28;s.render.filepath=str(P/'r23-hero.png');bpy.ops.render.render(write_still=True)
