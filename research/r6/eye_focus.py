"""Bounded binocular world-space gaze targeting for the restored actor rig.
Capture reference after the head's authored pose, then point each eye separately.
Keep this independent of facial emotion or lip movements.
"""
import math
from mathutils import Vector,Quaternion
import bpy

def capture_eye_reference(rig):
    bpy.context.view_layer.update()
    return {s:rig.pose.bones['eye.'+s].matrix_basis.copy() for s in ('L','R')}

def focus_eyes(rig, reference, target_world, max_degrees=24):
    if not 0<max_degrees<=45:raise ValueError('invalid ocular rotation limit')
    target=Vector(target_world);limit=math.radians(max_degrees);clamped={}
    for side in ('L','R'):
        bone=rig.pose.bones['eye.'+side];bone.matrix_basis=reference[side];bpy.context.view_layer.update();W=rig.matrix_world @ bone.matrix; origin=W.translation;desired=target-origin
        if desired.length<1e-6:raise ValueError('gaze target coincides with eye')
        desired.normalize();neutral=(W.to_3x3() @ Vector((0,1,0))).normalized();q=neutral.rotation_difference(desired);angle=q.angle
        clamped[side]=bool(angle>limit);q=Quaternion(q.axis,min(angle,limit))
        M=W.copy();rot=q.to_matrix()@W.to_3x3();M=rot.to_4x4();M.translation=origin;bone.matrix=rig.matrix_world.inverted()@M
    bpy.context.view_layer.update();return clamped
