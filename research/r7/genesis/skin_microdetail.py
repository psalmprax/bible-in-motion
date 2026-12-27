"""Non-destructive physically scaled CC0 pore-height layer for existing skin material."""
import bpy
from pathlib import Path
def add_skin_microdetail(material,scale=90.0,height=.000075,strength=.34,root=None):
    root=Path(root) if root else Path(__file__).resolve().parent/'skin-stamps'
    n=material.node_tree.nodes;l=material.node_tree.links;p=next(c for c in n if c.type=='BSDF_PRINCIPLED')
    previous=p.inputs['Normal'].links[0].from_socket if p.inputs['Normal'].is_linked else None
    tc=n.new('ShaderNodeTexCoord');mul=n.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(scale,scale,scale);l.new(tc.outputs['Object'],mul.inputs[0])
    def img(name):
        x=n.new('ShaderNodeTexImage');x.image=bpy.data.images.load(str(root/name),check_existing=True);x.image.colorspace_settings.name='Non-Color';x.projection='BOX';x.projection_blend=.28;x.extension='REPEAT';l.new(mul.outputs[0],x.inputs['Vector']);return x.outputs['Color']
    a=img('CGC_skin-pores-small-tile16.png');b=img('CGC_skin-pores-big-tile16.png')
    mix=n.new('ShaderNodeMixRGB');mix.blend_type='MIX';mix.inputs[0].default_value=.31;l.new(a,mix.inputs[1]);l.new(b,mix.inputs[2])
    bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=strength;bump.inputs['Distance'].default_value=height;l.new(mix.outputs[0],bump.inputs['Height'])
    if previous:l.new(previous,bump.inputs['Normal'])
    l.new(bump.outputs[0],p.inputs['Normal'])
    return bump
