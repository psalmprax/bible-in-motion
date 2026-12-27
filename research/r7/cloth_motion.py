"""Armature-driven, pinned cloth proxy for secondary skirt motion.
The upper garment is intentionally guided by the authored skinning; cloth dynamics
operate on the loose skirt. Simulation must be baked and visually reviewed per shot.
"""
import math
import bpy
from mathutils import Vector

def smoothstep(a,b,x):
    v=min(1.,max(0.,(x-a)/(b-a)))
    return v*v*(3-2*v)

def prepare_proxy(garment,body,rig,ratio=.12):
    if not .02<=ratio<=.5:raise ValueError('unsupported proxy ratio')
    # Collapse the rest mesh once, retaining vertex groups. No varying topology during simulation.
    proxy=garment.copy();proxy.data=garment.data.copy();proxy.name='R7 simulated skirt proxy';bpy.context.scene.collection.objects.link(proxy)
    for mod in list(proxy.modifiers):proxy.modifiers.remove(mod)
    bpy.ops.object.select_all(action='DESELECT');proxy.select_set(True);bpy.context.view_layer.objects.active=proxy
    dec=proxy.modifiers.new('Fixed topology proxy','DECIMATE');dec.decimate_type='COLLAPSE';dec.ratio=ratio;bpy.ops.object.modifier_apply(modifier=dec.name)
    arm=proxy.modifiers.new('Authored character deformation','ARMATURE');arm.object=rig;arm.use_deform_preserve_volume=True
    belt=bpy.data.objects.get('belt');waist=sum(v.co.z for v in belt.data.vertices)/len(belt.data.vertices) if belt else 1.02
    pin=proxy.vertex_groups.new(name='R7 waist and upper-body guide')
    for v in proxy.data.vertices:
        w=smoothstep(waist-.18,waist-.055,v.co.z)
        if w>0:pin.add([v.index],w,'REPLACE')
    baseline=proxy.copy();baseline.data=proxy.data.copy();baseline.name='R7 authored proxy control';bpy.context.scene.collection.objects.link(baseline);baseline.hide_render=True
    for m in body.modifiers:
        if m.type=='ARMATURE':m.object=rig;m.show_viewport=True;m.show_render=True;m.use_deform_preserve_volume=True
    collision=body.modifiers.new('R7 dynamic body collision','COLLISION');body.collision.thickness_outer=.004;body.collision.thickness_inner=.003;body.collision.cloth_friction=5
    cloth=proxy.modifiers.new('R7 garment dynamics','CLOTH');s=cloth.settings;s.quality=7;s.mass=.24;s.tension_stiffness=20;s.compression_stiffness=20;s.shear_stiffness=12;s.bending_stiffness=.15;s.tension_damping=8;s.compression_damping=8;s.shear_damping=5;s.air_damping=2;s.vertex_group_mass=pin.name;s.pin_stiffness=1;s.use_dynamic_mesh=True
    c=cloth.collision_settings;c.use_collision=True;c.distance_min=.004;c.collision_quality=4;c.use_self_collision=True;c.self_distance_min=.003;c.self_friction=5
    cloth.point_cache.frame_start=1;cloth.point_cache.frame_end=bpy.context.scene.frame_end
    garment.hide_render=True;garment.hide_viewport=True
    return proxy,baseline,cloth,waist
