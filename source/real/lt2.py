from sets import *
S=start();r=lion((1.9,0,0),90,seed=2);bpy.context.view_layer.update();print('RT',r.name,r.type,r.rotation_mode,r.rotation_euler[:],r.location[:],[ (c.name,c.type,[round(x,2) for x in c.matrix_world.to_euler()]) for c in r.children][:4],r.matrix_world)
