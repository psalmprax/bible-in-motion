import bpy,math,random
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
P=Path(__file__).resolve().parent;s=bpy.context.scene
# Open the composition: remove obstructing walls from the camera corridor.
for o in list(s.objects):
 if o.name.startswith('Stratified escarpment'):
  o.location.x*=1.46;o.scale.x*=.88;o.scale.z*=.72;o.location.z-=.8
 if o.name.startswith('Moss on escarpment'):
  o.location.x*=1.46;o.location.z-=1.1
 if o.name.startswith('Waterfall cliff strata'):
  # cliff spans water but does not become an artificial rectangular wall
  i=int(o.name.split()[-1]);o.location.z+=.5*sin(i*.68);o.rotation_euler[2]=.12*sin(i*1.8)
# The waterfall now has three independently animated descending chutes, with
# irregular width and soft varying heights. Every ribbon remains a surface.
for o in s.objects:
 if o.name.startswith('Animated waterfall ribbon'):
  i=int(o.name.split()[-1]);group=i//5;offset=(-1.5,.1,1.65)[group];idx=i%5
  for v in o.data.vertices:
   old=v.co.copy();u=(5.75-old.z)/5.7;v.co.x=offset+(old.x-(i-7)*.215-.2)*.74+(idx-2)*.116+.09*sin(u*6+group);v.co.z=old.z*(.8+.08*group)+.08
  if o.data.shape_keys:
   for key in o.data.shape_keys.key_blocks:
    for v in key.data:
     old=v.co.copy();u=(5.75-old.z)/5.7;v.co.x=offset+(old.x-(i-7)*.215-.2)*.74+(idx-2)*.116+.09*sin(u*6+group);v.co.z=old.z*(.8+.08*group)+.08
# More saturated green, a controlled soft sun and directional rim.
for o in s.objects:
 if o.type=='LIGHT':
  if o.name=='Golden dawn sun':o.data.energy=1.6;o.data.color=(1,.76,.50);o.data.angle=math.radians(16)
  if o.name=='Soft cyan sky bounce':o.data.energy=680
  if o.name=='Warm feather key':o.data.energy=370
  if o.name=='Water surface highlight':o.data.energy=420
for name in ['Basalt sandstone - ochre seams and blue slate','Moss velvet - jade to golden fern','Forest soil - leaf litter and moss']:
 m=bpy.data.materials[name]
 for n in m.node_tree.nodes:
  if n.type=='BUMP':n.inputs['Strength'].default_value*=.4;n.inputs['Distance'].default_value*=.32
  if n.type=='VALTORGB' and 'Basalt' in name:
   n.color_ramp.elements[0].color=(.026,.041,.045,1);n.color_ramp.elements[1].color=(.10,.14,.12,1);n.color_ramp.elements[2].color=(.30,.26,.15,1)
m=bpy.data.materials['Flowing waterfall sheets'];bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.31
for n in m.node_tree.nodes:
 if n.type=='VALTORGB':n.color_ramp.elements[0].color=(.12,.34,.31,1);n.color_ramp.elements[1].color=(.67,.85,.77,1)
# Camera sees restrained teal/gold sky; physical sky supplies environmental fill.
for n in s.world.node_tree.nodes:
 if n.type=='VALTORGB':
  n.color_ramp.elements[0].color=(.78,.53,.27,1);n.color_ramp.elements[1].color=(.11,.34,.50,1);n.color_ramp.elements[2].color=(.012,.12,.27,1)
# Atmosphere: true volume scattering, weak enough to preserve bird contour.
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,12,6));o=bpy.context.object;o.name='Valley aerial perspective volume';o.scale=(25,28,12);m=bpy.data.materials.new('Aerial perspective - mist volume');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();out=nt.nodes.new('ShaderNodeOutputMaterial');v=nt.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=.012;v.inputs['Color'].default_value=(.66,.82,.86,1);v.inputs['Anisotropy'].default_value=.35;nt.links.new(v.outputs[0],out.inputs['Volume']);o.data.materials.append(m)
# Bring distant terrain into view and let river lead to the valley, keep bird profile.
cam=s.camera;cam.animation_data_clear();cam.data.lens=40;cam.data.dof.aperture_fstop=6.3
for f,c,t in [(1,(.0,-8.4,4.0),(-.48,6,3.8)),(30,(.65,-8.1,4.02),(.25,6,3.85)),(60,(1.6,-7.8,4.05),(1.15,6,3.9))]:
 cam.location=c;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.cycles.volume_bounces=1;s.cycles.samples=48;s.view_settings.exposure=.20
s.frame_set(24);s.render.filepath=str(P/'r23-refined-hero.png');s.render.resolution_x=720;s.render.resolution_y=405;s.render.resolution_percentage=100
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Depth-of-Dawn-Refined.blend'),compress=True);bpy.ops.render.render(write_still=True)
