from sets import *
S=start();dark((.3,.32,.36));sets_l=[lion((0,0,0),0),lion((1.9,0,0),90,seed=2)];area((3,-5,4),(0,0,.5),500,3);bpy.ops.mesh.primitive_plane_add(size=20);camera((.9,-5.2,1.3),(.95,0,.42),42);S.render.resolution_x=900;S.render.resolution_y=500;S.cycles.samples=24;S.render.filepath=os.path.abspath('lt.png');bpy.ops.render.render(write_still=True)
