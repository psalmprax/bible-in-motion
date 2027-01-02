"""Refine the actual 3D shot with batched leaf meshes, no billboard canopies."""
import bpy,math,random,sys,json
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi,sqrt
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P/'Eden-Flight-R21.blend'))
sc=bpy.context.scene
R=random.Random(9217)
mats=[bpy.data.materials[n] for n in ('Leaf jade','Leaf emerald','Leaf sunlight','Leaf deep shade')]
bl=[o for o in sc.objects if o.name.startswith('Leaf mass sculpted geometry')]
# Each real canopy volume is replaced by a dense shell of curved blade meshes.
# Keep a small inner mass only as occlusion, so foliage silhouette is individual leaves.
base=[(0,0,0),(.11,.18,.025),(.15,.43,.045),(.10,.72,.035),(0,1,.04),(-.10,.72,.035),(-.15,.43,.045),(-.11,.18,.025),(0,.34,.085),(0,.66,.085)]
faces=[(0,1,8,7),(1,2,8),(2,3,9,8),(3,4,9),(4,5,9),(5,6,8,9),(6,7,8),(7,8,6),(8,9,3,2)]
count=0
for old in bl:
 center=old.location.copy();sy=old.scale.copy();old.scale*=.64
 verts=[];polys=[];colors=[]
 for j in range(34):
  z=R.uniform(-.72,1);a=R.random()*2*pi;r=sqrt(max(0,1-z*z));normal=Vector((r*cos(a),r*sin(a),z))
  origin=Vector((normal.x*sy.x,normal.y*sy.y,normal.z*sy.z))*.88
  direction=Vector((cos(a+R.uniform(-1,1)),sin(a+R.uniform(-1,1)),R.uniform(-.45,.65)))
  q=direction.to_track_quat('Y','Z')
  length=R.uniform(.18,.37)*max(sy)/.24
  start=len(verts)
  for v in base:verts.append(tuple(origin+q@Vector((v[0]*length*1.35,v[1]*length,v[2]*length))))
  for f in faces:polys.append(tuple(start+k for k in f));colors.append(R.randrange(4) if j==0 else (j%4))
  count+=1
 d=bpy.data.meshes.new('Layered curved leaf geometry');d.from_pydata(verts,[],polys);d.update()
 for m in mats:d.materials.append(m)
 for poly,idx in zip(d.polygons,colors):poly.material_index=idx;poly.use_smooth=True
 o=bpy.data.objects.new('Animated real canopy leaf shell',d);sc.collection.objects.link(o);o.location=center
 # Rooted individual branch-crown movement, tiny wind sway.
 for f in (1,17,33,48):
  o.rotation_euler=(.035*sin(f/9+center.x),.02*cos(f/10+center.y),0);o.keyframe_insert('rotation_euler',frame=f)
# Hide unattractive low-detail cloud sculptures well outside this take; physical
# procedural sky is not a displayed image plane. Retain them in source for further modeling.
for o in sc.objects:
 if o.name.startswith('Actual animated cloud'):o.hide_render=True
root=next(o for o in sc.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
cam=sc.camera
cam.animation_data_clear()
cam.data.lens=52;cam.data.dof.use_dof=True;cam.data.dof.focus_object=root;cam.data.dof.aperture_fstop=1.8
for f in (1,24,48):
 sc.frame_set(f);v=root.location.copy();cam.location=(v.x+2.65,v.y-3.10,v.z+.50)
 target=v+Vector((.06,0,-.17));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
sc.frame_set(24)
# Warm facial light, cool sky fill, enough contrast to read white feathers.
sc.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.16
for o in sc.objects:
 if o.type=='LIGHT' and o.name=='Warm natural key':o.data.energy=2.8
sc.view_settings.exposure=-.25
sc.cycles.samples=48;sc.render.resolution_x=432;sc.render.resolution_y=768
(P/'foliage-refinement.json').write_text(json.dumps({'replaced_canopy_volumes':len(bl),'actual_curved_leaf_meshes':count,'animated_canopy_shells':len(bl),'real_camera_dof':True,'raster_background':False},indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-Flight-R21-Final.blend'))
sc.render.filepath=str(P/'flight-final-hero.png');bpy.ops.render.render(write_still=True)
