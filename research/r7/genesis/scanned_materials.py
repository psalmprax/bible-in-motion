"""Reusable, verified scanned PBR material builder. Uses box projection for
assets without UV unwrap; grayscale height map feeds bump, not displacement.
All assets are local CC0 scans pinned in pbr/MANIFEST.json.
"""
from pathlib import Path
import bpy
def scanned_material(name,asset,scale=(1,1,1),height=.045,color_multiplier=(1,1,1,1),root=None):
    root=Path(root) if root else Path(__file__).resolve().parents[2]/'r6/genesis/pbr'
    m=bpy.data.materials.new(name);m.use_nodes=True
    n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
    tc=n.new('ShaderNodeTexCoord');mul=n.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=scale;l.new(tc.outputs['Object'],mul.inputs[0])
    def img(chan,typ):
        i=n.new('ShaderNodeTexImage');i.image=bpy.data.images.load(str(root/(asset+'-'+chan+'.jpg')),check_existing=True);i.image.colorspace_settings.name=typ;i.projection='BOX';i.projection_blend=.28;l.new(mul.outputs[0],i.inputs['Vector']);return i
    c=img('Diffuse','sRGB');rough=img('Rough','Non-Color');h=img('Displacement','Non-Color')
    mix=n.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[2].default_value=color_multiplier;l.new(c.outputs['Color'],mix.inputs[1]);l.new(mix.outputs[0],p.inputs['Base Color'])
    l.new(rough.outputs['Color'],p.inputs['Roughness']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.65;b.inputs['Distance'].default_value=height;l.new(h.outputs['Color'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal']);return m
