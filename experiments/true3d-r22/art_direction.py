"""Genuine 3D color pass. Geometry, keys and camera untouched.
New palette is based on the project's original teal/gold art direction, not a 2D image.
"""
import bpy,json,math,sys
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
sc=bpy.context.scene
def setp(name,color,rough=None):
 m=bpy.data.materials.get(name)
 if not m:return
 m.diffuse_color=(*color,1)
 if m.use_nodes:
  s=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
  if s:
   s.inputs['Base Color'].default_value=(*color,1)
   if rough is not None:s.inputs['Roughness'].default_value=rough
def ramp(name,lo,hi):
 m=bpy.data.materials.get(name)
 if not m:return
 n=next((n for n in m.node_tree.nodes if n.type=='VALTORGB'),None)
 if n:
  n.color_ramp.elements[0].color=(*lo,1);n.color_ramp.elements[-1].color=(*hi,1)
# Emerald/moss base greens, golden illuminated foliage and warm bark.
for name,color in [('Leaf jade',(.018,.21,.038)),('Leaf emerald',(.025,.34,.048)),('Leaf sunlight',(.28,.61,.035)),('Leaf deep shade',(.008,.085,.027))]:setp(name,color,.47)
ramp('Sandstone | honey and umber',(.075,.035,.012),(.68,.35,.095))
ramp('Wet river stone',(.021,.036,.035),(.12,.22,.20))
ramp('Forest ground | amber soil and moss',(.036,.090,.012),(.34,.48,.050))
ramp('Velvet moss',(.015,.16,.012),(.34,.52,.06))
ramp('Warm sculptural bark',(.038,.014,.006),(.25,.095,.023))
ramp('Stream | moving dielectric roughness',(.006,.085,.11),(.035,.49,.39))
m=bpy.data.materials.get('Stream | moving dielectric roughness')
if m:
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Roughness'].default_value=.21;b.inputs['Coat Weight'].default_value=.44
ramp('Cascade water | moving pearly sheet',(.045,.28,.32),(.97,.94,.76))
for mat in bpy.data.materials:
 if mat.name.startswith('Atmospheric distant hill '):
  try:i=int(mat.name.split()[-1])
  except ValueError:i=0
  setp(mat.name,(.033+.008*i,.15+.019*i,.16+.020*i),.9)
# Preserve original ivory plumage values; replace flat fill/lighting with warm
# directional highlights and cool environmental bounce.
for o in sc.objects:
 if o.type!='LIGHT':continue
 if o.name=='Warm natural key':
  o.data.energy=3.0;o.data.color=(1,.72,.44);o.data.angle=math.radians(5.5)
 elif o.name=='Cool reflected sky fill':
  o.data.energy=470;o.data.color=(.52,.80,1)
 elif o.name=='Waterfall rim bounce':
  o.data.energy=800;o.data.color=(1,.76,.38)
def area(name,loc,energy,color,size,target):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.color=color;d.size=size
 o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);o.location=loc
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area('Golden feather rim',(-3,2.4,6.4),650,(1,.69,.34),4,(0,.2,4.5))
area('Subtle sky front fill',(1,-4,6),180,(.65,.85,1),4,(0,.2,4.5))
# Physical Nishita world continues to illuminate all non-camera rays. The
# visible sky uses a purely procedural color gradient, no raster backdrop.
w=sc.world;n=w.node_tree.nodes;L=w.node_tree.links
original=n.get('Background');out=n.get('World Output');original.inputs['Strength'].default_value=.13
coord=n.new('ShaderNodeTexCoord');sep=n.new('ShaderNodeSeparateXYZ');L.new(coord.outputs['Normal'],sep.inputs[0])
absz=n.new('ShaderNodeMath');absz.operation='ABSOLUTE';L.new(sep.outputs['Z'],absz.inputs[0])
r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=(.54,.59,.56,1);r.color_ramp.elements[1].position=.60;r.color_ramp.elements[1].color=(.025,.22,.61,1)
middle=r.color_ramp.elements.new(.15);middle.color=(.10,.36,.68,1)
L.new(absz.outputs[0],r.inputs[0]);sky=n.new('ShaderNodeBackground');sky.inputs['Strength'].default_value=.85;L.new(r.outputs['Color'],sky.inputs['Color'])
lp=n.new('ShaderNodeLightPath');mix=n.new('ShaderNodeMixShader');L.new(lp.outputs['Is Camera Ray'],mix.inputs[0]);L.new(original.outputs[0],mix.inputs[1]);L.new(sky.outputs[0],mix.inputs[2])
for link in list(out.inputs['Surface'].links):L.remove(link)
L.new(mix.outputs[0],out.inputs['Surface'])
sc.frame_set(24)
sc.cycles.samples=36;sc.render.resolution_x=432;sc.render.resolution_y=768;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Khronos PBR Neutral';sc.view_settings.look='None';sc.view_settings.exposure=-.08
sc.render.filepath=str(P/'neutral-color-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-Flight-R22-Neutral.blend'),compress=True)
bpy.ops.render.render(write_still=True)
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.20
sc.render.filepath=str(P/'agx-color-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-Flight-R22-AgX.blend'),compress=True)
bpy.ops.render.render(write_still=True)
