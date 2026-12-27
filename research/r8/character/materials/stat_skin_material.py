"""Non-destructive, restrained skin finish inspired by licensed Einar source
statistics. The generic tiles contain synthesized random phase, no direct face
albedo or placement of Einar's identity-specific details.
Credit: Einar Rig (CC-BY) Blender Foundation | studio.blender.org
"""
from pathlib import Path
import bpy
def add_statistical_skin(material,scale=45.,height=.000055,albedo_range=(.91,1.08),roughness_range=(.43,.57),strength=.38,root=None):
    root=Path(root) if root else Path(__file__).resolve().parent/'swatches'
    n=material.node_tree.nodes;l=material.node_tree.links;p=next(c for c in n if c.type=='BSDF_PRINCIPLED')
    tc=n.new('ShaderNodeTexCoord');mul=n.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(scale,scale,scale);l.new(tc.outputs['Object'],mul.inputs[0])
    def img(chan):
        x=n.new('ShaderNodeTexImage');x.image=bpy.data.images.load(str(root/('neutral-'+chan+'-statistical-tile16.png')),check_existing=True);x.image.colorspace_settings.name='Non-Color';x.projection='BOX';x.projection_blend=.28;x.extension='REPEAT';l.new(mul.outputs[0],x.inputs['Vector']);return x.outputs['Color']
    def map_range(v,lo,hi):
        r=n.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=lo;r.inputs['To Max'].default_value=hi;l.new(v,r.inputs[0]);return r.outputs[0]
    old=p.inputs['Base Color'].links[0].from_socket if p.inputs['Base Color'].is_linked else None
    col=map_range(img('albedo'),*albedo_range);m=n.new('ShaderNodeMixRGB');m.blend_type='MULTIPLY';m.inputs[0].default_value=1
    if old:l.new(old,m.inputs[1])
    else:m.inputs[1].default_value=p.inputs['Base Color'].default_value
    l.new(col,m.inputs[2]);l.new(m.outputs[0],p.inputs['Base Color'])
    l.new(map_range(img('roughness'),*roughness_range),p.inputs['Roughness'])
    previous=p.inputs['Normal'].links[0].from_socket if p.inputs['Normal'].is_linked else None
    b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=height;l.new(img('displacement'),b.inputs['Height'])
    if previous:l.new(previous,b.inputs['Normal'])
    l.new(b.outputs[0],p.inputs['Normal']);return b
