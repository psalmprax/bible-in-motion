"""World-space planted-foot setup for the restored MakeHuman rig.
Use only during explicitly planted phases. It is not a gait generator.
"""
import bpy
from mathutils import Vector

def plant_feet(rig,collection=None):
    if rig.type!='ARMATURE':raise ValueError('armature required')
    collection=collection or bpy.context.scene.collection
    bpy.context.view_layer.update();result={}
    for side in ('L','R'):
        foot=rig.pose.bones['foot.'+side]; shin=foot.parent
        if shin.name!='lowerleg02.'+side:raise ValueError('unrecognized rig chain')
        target=bpy.data.objects.new('plantTarget.'+side,None);collection.objects.link(target)
        target.matrix_world=rig.matrix_world @ foot.matrix
        target.empty_display_size=.07
        chain=shin.constraints.new('IK');chain.name='R6 Plant IK';chain.target=target;chain.chain_count=4;chain.use_stretch=False;chain.iterations=128
        # Keep the twist bones as one contiguous chain without length changes.
        b=shin
        for _ in range(4):b.ik_stretch=0;b=b.parent
        rotation=foot.constraints.new('COPY_ROTATION');rotation.name='R6 Plant orientation';rotation.target=target;rotation.target_space='WORLD';rotation.owner_space='WORLD'
        result[side]=(target,chain,rotation)
    bpy.context.view_layer.update();return result

def set_plant_weight(controls, side, influence):
    if not 0<=influence<=1:raise ValueError('influence outside [0,1]')
    _,ik,rot=controls[side];ik.influence=rot.influence=influence
