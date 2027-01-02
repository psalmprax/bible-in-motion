"""Alternative fully 3D oceanic dawn, native spectral waves and 3D volumetric cloud shapes."""
import bpy,math,random,bmesh
from mathutils import Vector
from math import sin,cos,pi
from pathlib import Path
P=Path(__file__).resolve().parent;s=bpy.context.scene
R=random.Random(236)
# Remove the weak primitive clouds, left boulders and islands rather than
# compositing over them. The bird, real native rig and camera are preserved.
col=next(c for c in bpy.data.collections if c.name.startswith('DOVE_NATIVE_RIG'));rig_names={o.name for o in col.objects};root=next(o for o in col.objects if o.name.startswith('DOVE_PLACEMENT_ROOT'))
for o in list(s.objects):
 if o.name in rig_names or o.type in ('LIGHT','CAMERA'):continue
 bpy.data.objects.remove(o,do_unlink=True)
# Real ocean spectral geometry. Set an animated time (no raster wave background).
bpy.ops.mesh.primitive_plane_add(size=2,location=(0,12,0));o=bpy.context.object;o.name='Animated spectral ocean'
md=o.modifiers.new('Ocean spectrum - geometric waves','OCEAN');md.geometry_mode='GENERATE';md.resolution=14;md.viewport_resolution=10;md.spatial_size=54;md.wave_scale=.72;md.wave_scale_min=.08;md.choppiness=.75;md.wind_velocity=13;md.wave_alignment=.27;md.wave_direction=.6;md.damping=.32;md.size=1.55;md.repeat_x=2;md.repeat_y=2
for f,t in [(1,.8),(48,2.4)]:md.time=t;md.keyframe_insert('time',frame=f)
m=bpy.data.materials.new('Deep cinematic water - physical microfacet');m.use_nodes=True;nt=m.node_tree;b=nt.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(.007,.095,.15,1);b.inputs['Roughness'].default_value=.18;b.inputs['IOR'].default_value=1.333;b.inputs['Coat Weight'].default_value=.5;b.inputs['Transmission Weight'].default_value=.10
t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=12;t.inputs['Detail'].default_value=4;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.26;bu.inputs['Distance'].default_value=.09;nt.links.new(t.outputs['Fac'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);o.data.materials.append(m)
# And actual enlarged water disk beyond ocean border, no hard horizon edge.
bpy.ops.mesh.primitive_plane_add(size=800,location=(0,0,-.8));bpy.context.object.name='Far water horizon surface';bpy.context.object.data.materials.append(m)
# Layered soft atmospheric islands as triangulated height profiles, not spheres.
def terrain(name,cx,cy,scale,seed):
 n=76;m=48;vs=[];fs=[]
 for j in range(m+1):
  y=(j/m-.5)*scale[1]*2
  for i in range(n+1):
   x=(i/n-.5)*scale[0]*2
   r=((x/scale[0])**2+(y/scale[1])**2)**.5
   env=max(0,1-r)**.8
   h=scale[2]*env*(.68+.13*sin(x*.31+seed)+.16*cos(x*.21+y*.30+seed)+.12*sin(x*.7-y*.31)+.06*cos(x*1.6+y*.4))
   vs.append((cx+x,cy+y,h-.16))
 for j in range(m):
  for i in range(n):
   a=j*(n+1)+i;fs.append((a,a+1,a+n+2));fs.append((a,a+n+2,a+n+1))
 d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();ob=bpy.data.objects.new(name,d);s.collection.objects.link(ob)
 for p in d.polygons:p.use_smooth=True
 mat=bpy.data.materials.new(name+' atmospheric shore');mat.use_nodes=True;b=mat.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(.021,.067,.088,1);b.inputs['Roughness'].default_value=.90;d.materials.append(mat)
 return ob
terrain('Distant layered rugged landmass',-20,48,(18,11,7),8);terrain('Ocean archipelago',17,72,(21,12,5),18);terrain('Far distant peaks',-4,106,(28,15,7),29)
# 3D cloud density fields in bounded cubes: real procedural volume scattering.
# Cloud density follows ellipsoidal SDF envelope × multi-octave turbulence.
for i,(loc,scale) in enumerate([((-22,53,13),(13,6,5)),((-3,74,20),(14,7,5)),((20,60,13),(11,6,4)),((36,83,22),(17,9,6))]):
 bpy.ops.mesh.primitive_cube_add(size=2,location=loc);ob=bpy.context.object;ob.name='Moving volumetric cloud '+str(i);ob.scale=scale
 m=bpy.data.materials.new('Cumulus physical density '+str(i));m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;N.clear();out=N.new('ShaderNodeOutputMaterial')
 tex=N.new('ShaderNodeTexCoord');sub=N.new('ShaderNodeVectorMath');sub.operation='SUBTRACT';sub.inputs[1].default_value=(.5,.5,.5);L.new(tex.outputs['Generated'],sub.inputs[0]);ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(sub.outputs[0],ln.inputs[0])
 inv=N.new('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=.50;L.new(ln.outputs['Value'],inv.inputs[1])
 noise=N.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=4.0;noise.inputs['Detail'].default_value=5;noise.inputs['Roughness'].default_value=.70;L.new(tex.outputs['Generated'],noise.inputs[0])
 mul=N.new('ShaderNodeMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=.32;L.new(noise.outputs['Fac'],mul.inputs[0]);add=N.new('ShaderNodeMath');add.operation='ADD';L.new(inv.outputs[0],add.inputs[0]);L.new(mul.outputs[0],add.inputs[1])
 thresh=N.new('ShaderNodeMath');thresh.operation='SUBTRACT';thresh.inputs[1].default_value=.16;L.new(add.outputs[0],thresh.inputs[0]);maxn=N.new('ShaderNodeMath');maxn.operation='MAXIMUM';maxn.inputs[1].default_value=0;L.new(thresh.outputs[0],maxn.inputs[0]);d=N.new('ShaderNodeMath');d.operation='MULTIPLY';d.inputs[1].default_value=.9;L.new(maxn.outputs[0],d.inputs[0])
 vol=N.new('ShaderNodeVolumeScatter');vol.inputs['Color'].default_value=(.94,.97,1,1);vol.inputs['Anisotropy'].default_value=.25;L.new(d.outputs[0],vol.inputs['Density']);L.new(vol.outputs[0],out.inputs['Volume']);ob.data.materials.append(m)
 for fr,shift in [(1,0),(48,.8)]:ob.location.x=loc[0]+shift;ob.keyframe_insert('location',frame=fr,index=0)
# Physically rendered Nishita sky and aligned dawn sun. Real reflected horizon.
w=bpy.data.worlds.new('Physical warm sunrise');w.use_nodes=True;s.world=w;nt=w.node_tree;bg=nt.nodes.get('Background');sky=nt.nodes.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(9.5);sky.sun_rotation=math.radians(86);sky.sun_size=math.radians(1.7);sky.sun_intensity=.8;sky.altitude=.08;sky.air_density=1.2;sky.dust_density=1.2;sky.ozone_density=1;nt.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs['Strength'].default_value=.20
for lamp in s.objects:
 if lamp.type!='LIGHT':continue
 if lamp.name=='Golden dawn sun':
  lamp.location=(-3,25,6);lamp.rotation_euler=(Vector((0,0,1))-lamp.location).to_track_quat('-Z','Y').to_euler();lamp.data.color=(1,.55,.24);lamp.data.energy=2.3;lamp.data.angle=math.radians(5)
 if lamp.name=='Soft cyan sky bounce':lamp.data.energy=270;lamp.data.color=(.47,.69,1)
 if lamp.name=='Warm feather key':lamp.data.energy=260;lamp.data.color=(1,.77,.48)
 if lamp.name=='Water surface highlight':lamp.data.energy=0
# Layered wing surfaces against sky with warm rim and cold shade.
cam=s.camera;cam.animation_data_clear();cam.data.lens=48;cam.data.dof.use_dof=True;cam.data.dof.focus_object=root;cam.data.dof.aperture_fstop=5.6
for fr in (1,24,48):
 s.frame_set(fr);v=root.location.copy();cam.location=(v.x+.6,v.y-6.0,v.z-1.42);target=Vector((v.x+.25,v.y+.1,v.z+.0));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
s.frame_set(24);s.render.resolution_x=720;s.render.resolution_y=404;s.cycles.samples=48;s.cycles.volume_bounces=2;s.cycles.use_denoising=False;s.view_settings.exposure=-.25;s.render.filepath=str(P/'r23-golden-hour-hero.png')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Eden-R23-Golden-Hour.blend'),compress=True);bpy.ops.render.render(write_still=True)
