import bpy,math
from pathlib import Path
p=Path(__file__).resolve().parent
s=bpy.context.scene
# AgX shoulder keeps ivory feathers readable. Replace neon yellow-green with forest canopy.
for name,color in [('Leaf jade',(.012,.13,.048)),('Leaf emerald',(.017,.22,.07)),('Leaf sunlight',(.19,.35,.043)),('Leaf deep shade',(.006,.057,.024))]:
 m=bpy.data.materials[name]; m.diffuse_color=(*color,1)
 b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*color,1)
for name,energy in [('Warm natural key',2.2),('Cool reflected sky fill',320),('Waterfall rim bounce',570),('Golden feather rim',560),('Subtle sky front fill',120)]:
 bpy.data.objects[name].data.energy=energy
# Direct camera sky becomes atmospheric teal, while all illumination stays physical.
r=[n for n in s.world.node_tree.nodes if n.type=='VALTORGB'][-1]
r.color_ramp.elements[0].color=(.27,.41,.42,1);r.color_ramp.elements[1].color=(.035,.25,.44,1);r.color_ramp.elements[2].color=(.012,.13,.33,1)
s.view_settings.exposure=.35
s.cycles.use_denoising=False;s.cycles.samples=36
s.frame_set(24);s.render.filepath=str(p/'final-color-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Eden-Flight-R22-Cinematic.blend'),compress=True)
bpy.ops.render.render(write_still=True)
