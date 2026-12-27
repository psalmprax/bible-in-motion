"""Bible-in-Motion R4 design study: deterministic fully 3D Noah storm shot.
No external assets, no generative video, no soundtrack. Blender 4.3/Cycles.
Usage: blender -b --factory-startup --python noah_cinematic.py -- OUTPUT_DIR [SAMPLES] [WIDTH] [HEIGHT] [FRAMES]
"""
import bpy, math, random, sys, os
from mathutils import Vector
from math import sin, cos, pi
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=argv[0] if argv else os.getcwd(); SAMPLES=int(argv[1])if len(argv)>1 else 48;W=int(argv[2])if len(argv)>2 else 540;H=int(argv[3])if len(argv)>3 else 960;FRAMES=int(argv[4])if len(argv)>4 else 1; INTERVAL=float(argv[5]) if len(argv)>5 else 1/24; HDRI=argv[6] if len(argv)>6 else None
os.makedirs(OUT,exist_ok=True);random.seed(6718);R=random.Random(6718)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
sc=bpy.context.scene; sc.render.engine='CYCLES';sc.cycles.samples=SAMPLES;sc.cycles.use_denoising=False;sc.cycles.max_bounces=6;sc.cycles.transmission_bounces=4;sc.cycles.transparent_max_bounces=4;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG';sc.render.fps=24;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.16
sc.render.threads_mode='FIXED';sc.render.threads=8;sc.render.use_persistent_data=True

def mat(name,col,rough=.5,metal=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m,p

def wood(name,tint):
 m,p=mat(name,tint,.64);n=m.node_tree.nodes;l=m.node_tree.links;tex=n.new('ShaderNodeTexCoord');mapping=n.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.inputs[1].default_value=(.48,10.,22.);l.new(tex.outputs['Object'],mapping.inputs[0]);noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=5.;noise.inputs['Detail'].default_value=5.;noise.inputs['Roughness'].default_value=.73;l.new(mapping.outputs[0],noise.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.15;r.color_ramp.elements[0].color=(*(x*.25 for x in tint),1);r.color_ramp.elements[1].position=.84;r.color_ramp.elements[1].color=(*(min(1,x*1.42) for x in tint),1);l.new(noise.outputs['Fac'],r.inputs[0]);l.new(r.outputs['Color'],p.inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.34;b.inputs['Distance'].default_value=.072;l.new(noise.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal']);p.inputs['Coat Weight'].default_value=.16;p.inputs['Coat Roughness'].default_value=.31;return m
woods=[wood('Wet timber %02d'%i,(.19*(.77+i*.09),.085*(.77+i*.09),.036*(.77+i*.09)))for i in range(7)]
trim=wood('Dark pitch-sealed beams',(.055,.024,.011)); iron,_=mat('Weathered dark fastening',(.035,.035,.032),.58,.65)
window,p=mat('Amber interior light',(.29,.10,.018),.28);p.inputs['Emission Color'].default_value=(1,.32,.045,1);p.inputs['Emission Strength'].default_value=9.
interior,_=mat('Interior shadow',(.008,.003,.001),.85)

def mesh(name,v,f,m,par=None):
 me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);o.data.materials.append(m);o.parent=par;return o

def cube(name,loc,scale,m,par=None,bevel=.04):
 bpy.ops.mesh.primitive_cube_add(size=2,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);o.parent=par
 if bevel:mod=o.modifiers.new('Worn edges','BEVEL');mod.width=bevel;mod.segments=2;mod=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o

def rod(name,a,b,width,m,par=None):
 a,b=Vector(a),Vector(b);o=cube(name,(a+b)/2,(width,width,(b-a).length/2),m,par,.012);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o

ark=bpy.data.objects.new('ARK — rigid body root',None);sc.collection.objects.link(ark)
L=10.4;B=3.12
# Real hull surfaces: tapered cross sections, longitudinal planked construction.
def endshape(x):return .69+.31*max(0,1-(abs(x)/L)**5)
def point(x,z,side):
 zw=(z+1.50)/4.3; section=.54+.53*math.sin(math.pi*.57*max(0,min(1,zw))); return (x,side*B*endshape(x)*section,z+.32*(abs(x)/L)**4)
for side in (-1,1):
 for band in range(17):
  z0=-1.5+band*.249;z1=z0+.237;v=[]
  for i in range(41):
   x=-L+2*L*i/40;v.extend((point(x,z0,side),point(x,z1,side)))
  f=[(2*i,2*i+1,2*i+3,2*i+2)for i in range(40)];o=mesh('Longitudinal hull plank',v,f,woods[R.randrange(7)],ark);s=o.modifiers.new('Plank thickness','SOLIDIFY');s.thickness=.055;be=o.modifiers.new('Soft plank edges','BEVEL');be.width=.017;be.segments=2
# End closure, decks, keel, exposed vertical reinforcing timbers.
for end in (-1,1):
 for band in range(17):
  z=-1.5+band*.249+.118;y=abs(point(end*L,z,1)[1]);cube('End board',(end*L,0,z+.32),(.074,y,.118),woods[R.randrange(7)],ark,.012)
for i in range(9):cube('Deck planking',(0,(i-4)*.68,2.79),(L,.33,.10),woods[i%7],ark,.015)
for side in (-1,1):
 for x in [-9.3,-7.2,-4.8,-2.4,0,2.4,4.8,7.2,9.3]:
  a=point(x,.1,side);b=point(x,2.65,side);rod('Exterior hull rib',a,b,.115,trim,ark)
 for z in (.1,2.65):
  v=[]
  for i in range(41):
   x=-L+2*L*i/40;y=point(x,z,side)[1]+side*.07;v.extend([(x,y,z-.095),(x,y,z+.095)])
  o=mesh('Long reinforcing strake',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(40)],trim,ark);o.modifiers.new('Thick oak','SOLIDIFY').thickness=.11
# Long low superstructure with recessed lamps; window apertures are assembled, not painted.
for side in (-1,1):
 y=side*2.7
 for i in range(7):
  x=-8.05+i*2.30
  cube('Upper wall lower planks',(x,y,3.15),(1.13,.115,.38),woods[i%7],ark,.025)
  cube('Upper wall top beam',(x,y,4.47),(1.13,.12,.17),trim,ark,.02)
  cube('Wall panel L',(x-.78,y,3.90),(.35,.115,.41),woods[(i+2)%7],ark,.02)
  cube('Wall panel R',(x+.78,y,3.90),(.35,.115,.41),woods[(i+4)%7],ark,.02)
  cube('Window backing',(x,y-side*.18,3.90),(.38,.045,.36),interior,ark,.015)
  cube('Glowing window',(x,y-side*.11,3.91),(.303,.027,.29),window,ark,.012)
  for xx in (-.37,.37):cube('Recessed jamb',(x+xx,y+side*.025,3.91),(.055,.085,.36),trim,ark,.012)
  for zz in (3.56,4.27):cube('Recessed sill/lintel',(x,y+side*.025,zz),(.42,.085,.055),trim,ark,.012)
  cube('Window mullion',(x,y+side*.05,3.91),(.037,.045,.30),trim,ark,.007)
for side in (-1,1):
 for x in [-9.18,-6.9,-4.6,-2.3,0,2.3,4.6,6.9,9.18]:
  cube('Upper wall weathered structural post',(x,side*2.83,3.78),(.083,.075,.84),trim,ark,.015)
 for x in (-7.6,-3.0,1.6,6.2):
  rod('Cabin diagonal detail',(x,side*2.835,2.88),(x+.54,side*2.835,3.43),.055,trim,ark)
for end in (-1,1):
 for i in range(13):cube('Cabin end plank',(end*9.18,0,2.86+i*.128),(.105,2.69,.062),woods[i%7],ark,.012)
# Gabled roof, physically separate boards, rafters and ridge.
for side in (-1,1):
 for i in range(12):
  x=-10.3+(i+.5)*20.6/12;o=cube('Rough cedar roof board',(x,side*1.61,4.74),(20.6/24-.012,1.77,.075),woods[R.randrange(7)],ark,.016);o.rotation_euler.x=-side*math.atan2(.88,3.22)
 for x in (-9.8,-6.8,-3.4,0,3.4,6.8,9.8):rod('Roof exposed rafter',(x,0,5.25),(x,side*3.23,4.34),.075,trim,ark)
cube('Ridge beam',(0,0,5.24),(10.48,.13,.13),trim,ark,.03)
# Seawater: Ocean modifier is the same actual animated geometry for reflections and foam.
sea,p=mat('Rough storm ocean',(.017,.041,.046),.16);p.inputs['IOR'].default_value=1.333;p.inputs['Transmission Weight'].default_value=.34;p.inputs['Coat Weight'].default_value=.20
n=sea.node_tree.nodes;l=sea.node_tree.links;noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=13.;noise.inputs['Detail'].default_value=4.;noise.inputs['Roughness'].default_value=.72;tex=n.new('ShaderNodeTexCoord');l.new(tex.outputs['Object'],noise.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.075;l.new(noise.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs['Normal'],p.inputs['Normal']);a=n.new('ShaderNodeAttribute');a.attribute_name='foam';rr=n.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].position=.10;rr.color_ramp.elements[0].color=(0,0,0,1);rr.color_ramp.elements[1].position=.55;rr.color_ramp.elements[1].color=(.95,.95,.95,1);l.new(a.outputs['Fac'],rr.inputs[0]);foam=n.new('ShaderNodeBsdfPrincipled');foam.inputs['Base Color'].default_value=(.45,.57,.58,1);foam.inputs['Roughness'].default_value=.7;l.new(bu.outputs['Normal'],foam.inputs['Normal']);mix=n.new('ShaderNodeMixShader');l.new(rr.outputs['Color'],mix.inputs[0]);l.new(p.outputs['BSDF'],mix.inputs[1]);l.new(foam.outputs['BSDF'],mix.inputs[2]);l.new(mix.outputs[0],n.get('Material Output').inputs['Surface'])
bpy.ops.mesh.primitive_plane_add(size=2,location=(0,0,0));o=bpy.context.object;o.name='Animated ocean — reflection, foam, displacement';o.data.materials.append(sea);mod=o.modifiers.new('Physical wave spectrum','OCEAN');mod.geometry_mode='GENERATE';mod.resolution=11;mod.viewport_resolution=11;mod.spatial_size=90;mod.repeat_x=2;mod.repeat_y=2;mod.wave_scale=2.1;mod.choppiness=1.4;mod.wind_velocity=15.;mod.wave_alignment=.42;mod.wave_direction=.55;mod.use_foam=True;mod.foam_layer_name='foam';mod.foam_coverage=.30;mod.time=1.
# Cloud layer is a directional shader (not a flat composited illustration).
world=bpy.data.worlds.new('Storm sky') if not sc.world else sc.world;sc.world=world;world.use_nodes=True;n=world.node_tree.nodes;l=world.node_tree.links;n.clear();out=n.new('ShaderNodeOutputWorld');bg=n.new('ShaderNodeBackground');bg.inputs['Strength'].default_value=.65;tex=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(2.7,2.7,7.9);l.new(tex.outputs['Normal'],v.inputs[0]);noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=4.2;noise.inputs['Detail'].default_value=5.0;noise.inputs['Roughness'].default_value=.68;l.new(v.outputs[0],noise.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.20;r.color_ramp.elements[0].color=(.025,.033,.052,1);r.color_ramp.elements[1].position=.83;r.color_ramp.elements[1].color=(.46,.56,.67,1);mid=r.color_ramp.elements.new(.57);mid.color=(.115,.16,.22,1);l.new(noise.outputs['Fac'],r.inputs[0]);direction=n.new('ShaderNodeVectorMath');direction.operation='DOT_PRODUCT';direction.inputs[1].default_value=(-.57,.79,.23);l.new(tex.outputs['Normal'],direction.inputs[0]);clear=n.new('ShaderNodeMapRange');clear.inputs['From Min'].default_value=.84;clear.inputs['From Max'].default_value=.997;clear.inputs['To Min'].default_value=0.;clear.inputs['To Max'].default_value=.62;l.new(direction.outputs['Value'],clear.inputs['Value']);glow=n.new('ShaderNodeMixRGB');glow.blend_type='SCREEN';l.new(clear.outputs['Result'],glow.inputs[0]);l.new(r.outputs['Color'],glow.inputs[1]);glow.inputs[2].default_value=(.24,.34,.45,1);l.new(glow.outputs[0],bg.inputs[0]);l.new(bg.outputs[0],out.inputs[0])
# Optional photographed HDR sky; CC0 Poly Haven asset is pinned in the receipt.
# The same sky illuminates, reflects onto water, and fills the actual camera.
if HDRI:
 env=n.new('ShaderNodeTexEnvironment');env.image=bpy.data.images.load(HDRI);env.projection='EQUIRECTANGULAR';rot=n.new('ShaderNodeVectorRotate');rot.rotation_type='AXIS_ANGLE';rot.inputs['Axis'].default_value=(0,0,1);rot.inputs['Angle'].default_value=.60;l.new(tex.outputs['Normal'],rot.inputs['Vector']);l.new(rot.outputs[0],env.inputs['Vector']);l.new(env.outputs['Color'],bg.inputs[0]);bg.inputs['Strength'].default_value=.58
# A broad break in the storm lights the wet timber with a backlit edge.
def area(name,loc,target,energy,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.shape='DISK';d.size=size;d.color=color;ob=bpy.data.objects.new(name,d);sc.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
area('Soft storm opening',(9,19,18),(0,0,2),6800,18,(.72,.83,1.0));area('Sea reflected fill',(-12,-19,8),(0,0,2),3700,13,(.60,.79,1.0))
d=bpy.data.lights.new('Sun through distant cloud','SUN');d.energy=.52;d.angle=.23;d.color=(.91,.78,.62);ob=bpy.data.objects.new(d.name,d);sc.collection.objects.link(ob);ob.rotation_euler=(math.radians(26),math.radians(-18),math.radians(-135));
# Camera is a real 3D camera, not independent actor scale and pan.
camdat=bpy.data.cameras.new('Cinema camera');cam=bpy.data.objects.new('Cinema camera',camdat);sc.collection.objects.link(cam);sc.camera=cam;camdat.lens=53;camdat.sensor_fit='HORIZONTAL';camdat.dof.use_dof=True;camdat.dof.focus_distance=41;camdat.dof.aperture_fstop=8.;camdat.clip_end=350
# Atmospheric rain is a 3D layer with varying streak size and parallax.
rainmat,pp=mat('Backlit rain drops',(.27,.40,.48),.17);pp.inputs['Metallic'].default_value=.16;pp.inputs['Alpha'].default_value=.30;pp.inputs['Emission Color'].default_value=(.12,.18,.23,1);pp.inputs['Emission Strength'].default_value=.10
rv=[];rf=[]
# Thin camera-facing quads in foreground only; physical separation keeps depth of field.
for k in range(700):
 x=R.uniform(-24,30);y=R.uniform(-29,12);z=R.uniform(1,21);length=R.uniform(.13,.63);wd=R.uniform(.009,.021);start=len(rv);rv.extend([(x,y,z),(x+wd,y,z),(x-.16*length+wd,y+.10*length,z-length),(x-.16*length,y+.10*length,z-length)]);rf.append((start,start+1,start+2,start+3))
rain=mesh('Depth layered rain',rv,rf,rainmat)
# Human-independent physical motion: ocean, boat pitch/roll, camera travel and rain.
def frame(t):
 mod.time=1.4+t*.74;ark.location.z=.10+.24*sin(t*1.75);ark.rotation_euler=(.035*sin(t*1.1),.027*sin(t*1.75+.7),.015*sin(t*.4));cam.location=(22.4-.42*t,-35.8+.68*t,6.0+.08*sin(t*1.3));cam.rotation_euler=(Vector((0,0,2.4))-cam.location).to_track_quat('-Z','Y').to_euler();rain.location.z=-.42*(t%3)
for i in range(FRAMES):
 t=1.0+i*INTERVAL;frame(t);sc.render.filepath=os.path.join(OUT,f'noah-{i:04d}.png');bpy.ops.render.render(write_still=True)
print('CINEMA RENDER COMPLETE',FRAMES,flush=True)
