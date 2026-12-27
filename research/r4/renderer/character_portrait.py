"""Portable R4 character-look pilot from pinned MakeHuman CC0 mesh and supplied skin.
A clothed, fictional ancient Levantine adult, not a confirmed biblical likeness.
Run Blender --python ... -- MAKEHUMAN_DATA SKIN_PNG OUTPUT_PNG.
"""
import bpy, math, sys, pathlib, numpy as np
from mathutils import Vector
from math import sin,cos,pi
a=sys.argv[sys.argv.index('--')+1:];D=pathlib.Path(a[0]);skinpath=a[1];out=a[2]
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=88;s.cycles.use_denoising=False;s.cycles.max_bounces=5;s.render.threads_mode='FIXED';s.render.threads=6;s.render.resolution_x=540;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.08
V=[];UV=[];faces={};g=''
for l in (D/'3dobjs/base.obj').open():
 if l.startswith('v '):V.append([float(x)for x in l.split()[1:4]])
 elif l.startswith('vt '):UV.append([float(x)for x in l.split()[1:3]])
 elif l.startswith('g '):g=l.split()[1]
 elif l.startswith('f '):faces.setdefault(g,[]).append([tuple(int(z)-1 for z in x.split('/')[:2])for x in l.split()[1:]])
V=np.array(V)
for target,w in {'caucasian-male-young':.57,'african-male-young':.19,'asian-male-young':.24,'universal-male-young-averagemuscle-averageweight':1.}.items():
 for l in (D/'targets/macrodetails'/f'{target}.target').open():
  if l.startswith('#')or not l.strip():continue
  i,x,y,z=l.split();V[int(i)]+=w*np.array([float(x),float(y),float(z)])
V=V[:,[0,2,1]]*.1;V[:,1]*=-1;V[:,2]-=min(V[i,2]for f in faces['body']for i,_ in f)
eye_centres={g:V[sorted({i for f in faces[g]for i,_ in f})].mean(0) for g in ('helper-l-eye','helper-r-eye')}
E=np.mean(list(eye_centres.values()),axis=0);head=E+np.array([0,.034,.027])
def part(n,F):
 ids=sorted({i for f in F for i,_ in f});mp={k:i for i,k in enumerate(ids)}
 me=bpy.data.meshes.new(n);me.from_pydata(V[ids].tolist(),[],[[mp[i] for i,u in f]for f in F]);me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(n,me);s.collection.objects.link(o);uv=me.uv_layers.new(name='Source UV');k=0
 for f in F:
  for i,u in f:uv.data[k].uv=UV[u];k+=1
 return o,np.array(ids)
# Only upper chest, shoulders and head are used. Lower body is outside this pilot.
F=[f for f in faces['body'] if min(V[i,2]for i,_ in f)>E[2]-.57]
body,ids=part('CC0 human bust',F);sub=body.modifiers.new('Subdivided anatomy','SUBSURF');sub.levels=1;sub.render_levels=2
def mat(n,col,r=.5):
 m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=r;return m,p
m,p=mat('Photographic skin with pore detail',(.42,.24,.14),.48);body.data.materials.append(m);n=m.node_tree.nodes;l=m.node_tree.links;tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(skinpath);tex.interpolation='Cubic';uvn=n.new('ShaderNodeUVMap');uvn.uv_map='Source UV';l.new(uvn.outputs[0],tex.inputs[0]);mix=n.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.76;mix.inputs[2].default_value=(.75,.50,.33,1);l.new(tex.outputs['Color'],mix.inputs[1]);l.new(mix.outputs[0],p.inputs['Base Color']);p.inputs['Subsurface Weight'].default_value=.23;p.inputs['Subsurface Radius'].default_value=(.012,.004,.002);p.inputs['Subsurface Scale'].default_value=.35;p.inputs['Specular IOR Level'].default_value=.35;nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=390;nz.inputs['Detail'].default_value=3;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],nz.inputs['Vector']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.21;b.inputs['Distance'].default_value=.0007;l.new(nz.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
# MakeHuman eye helpers, with a physically reflective limbal ring and pupil.
em,ep=mat('Iris, limbal ring and sclera',(.55,.45,.37),.14);ep.inputs['Coat Weight'].default_value=.25;ep.inputs['Coat Roughness'].default_value=.08;n=em.node_tree.nodes;l=em.node_tree.links;a_=n.new('ShaderNodeAttribute');a_.attribute_name='iris';rr=n.new('ShaderNodeValToRGB');r=rr.color_ramp;r.elements[0].position=0;r.elements[0].color=(.002,.0016,.0012,1);r.elements[1].position=1;r.elements[1].color=(.57,.51,.45,1)
for z,c in [(.15,(.003,.002,.001)),(.23,(.095,.043,.014)),(.44,(.16,.077,.022)),(.50,(.012,.007,.004)),(.56,(.48,.41,.35))]:r.elements.new(z).color=(*c,1)
l.new(a_.outputs['Fac'],rr.inputs[0]);l.new(rr.outputs['Color'],ep.inputs['Base Color'])
for g,c in eye_centres.items():
 o,ix=part(g,faces[g]);o.data.materials.append(em);vec=V[ix]-c;cosv=-vec[:,1]/np.maximum(np.linalg.norm(vec,axis=1),1e-8);r=np.arccos(np.clip(cosv,-1,1));at=o.data.attributes.new('iris','FLOAT','POINT');at.data.foreach_set('value',np.clip(r/1.05,0,1).astype(np.float32));sub=o.modifiers.new('Smooth eye','SUBSURF');sub.levels=sub.render_levels=2
# Cloth, geometric folds and woven texture.
cloth,cp=mat('Woven undyed flax',(.28,.18,.095),.83);cp.inputs['Sheen Weight'].default_value=.25;n=cloth.node_tree.nodes;l=cloth.node_tree.links;tex=n.new('ShaderNodeTexCoord');m=n.new('ShaderNodeVectorMath');m.operation='MULTIPLY';m.inputs[1].default_value=(290,200,100);l.new(tex.outputs['Object'],m.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=2;l.new(m.outputs[0],no.inputs['Vector']);bn=n.new('ShaderNodeBump');bn.inputs['Strength'].default_value=.35;bn.inputs['Distance'].default_value=.0012;l.new(no.outputs['Fac'],bn.inputs['Height']);l.new(bn.outputs['Normal'],cp.inputs['Normal'])
def mesh(n,v,f,mat):
 me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(n,me);s.collection.objects.link(o);o.data.materials.append(mat);return o
rings=45;steps=65;v=[];f=[]
# Wide shoulder robe neck opening, all geometry, not a picture overlay.
for j in range(rings):
 t=j/(rings-1);z=E[2]-.15-t*.57
 rx=.078+(.34-.078)*min(1,t*3);ry=.070+(.205-.070)*min(1,t*2.7)
 for k in range(steps):
  q=k/steps*2*pi;fold=.017*sin(7*q+1.5*t)*min(1,t*5)+.008*sin(13*q-2*t)*t;v.append((rx*cos(q)+fold*cos(q),.025+(ry+fold)*sin(q),z-.04*min(1,t*2)*cos(q)**2))
for j in range(rings-1):
 for k in range(steps):f.append((j*steps+k,j*steps+(k+1)%steps,(j+1)*steps+(k+1)%steps,(j+1)*steps+k))
# The first geometric robe intersected the body. Keep it as a hidden study;
# use a watertight visible shoulder shell based on the actual mesh surface.
o=mesh('Drape study (hidden)',v,f,cloth);o.hide_render=True
body.data.update();skinverts=np.array([v.co[:]for v in body.data.vertices]);skinN=np.array([v.normal[:]for v in body.data.vertices])
faces2=[list(q.vertices)for q in body.data.polygons if max(skinverts[i,2]for i in q.vertices)<E[2]-.137]
use=sorted({i for q in faces2 for i in q});mp={k:i for i,k in enumerate(use)}
P=skinverts[use];N=skinN[use];fold=.0045+(0.005+.004*np.sin(P[:,0]*105+P[:,2]*7))*(np.clip((E[2]-.14-P[:,2])*4,0,1));Q=P+N*fold[:,None]
o=mesh('Anatomically-fitted linen mantle',Q.tolist(),[[mp[x]for x in q]for q in faces2],cloth);o.modifiers.new('Mantle thickness','SOLIDIFY').thickness=.003;sub=o.modifiers.new('Mantle softness','SUBSURF');sub.levels=sub.render_levels=2
# Period-appropriate head wrap: sculpted elliptical fabric and folds cover
# the exposed scalp without hiding the face.
wrap,wp_=mat('Woven head wrap',(.245,.188,.107),.88);wp_.inputs['Sheen Weight'].default_value=.3
v=[];f=[];nr,ns=34,80
for j in range(nr):
 t=j/(nr-1)
 for k in range(ns):
  q=k/ns*2*pi;front=max(0,-sin(q));edge=2.92-1.94*front**6;theta=.015+t*edge
  rx=.112+.012*t;ry=.130+.010*t;rz=.136
  pleat=.0038*sin(9*q+1.6*t)*sin(pi*t)+.0023*sin(24*q+3*t)*t
  x=head[0]+(rx+pleat)*sin(theta)*cos(q);y=head[1]+(ry+pleat)*sin(theta)*sin(q);z=head[2]+rz*cos(theta)-.12*max(0,t-.65)*(1-front)
  v.append((x,y,z))
for j in range(nr-1):
 for k in range(ns):f.append((j*ns+k,j*ns+(k+1)%ns,(j+1)*ns+(k+1)%ns,(j+1)*ns+k))
o=mesh('Physically lit woven head wrap',v,f,wrap);o.modifiers.new('Woven edge','SOLIDIFY').thickness=.004;sub=o.modifiers.new('Head wrap smoothness','SUBSURF');sub.levels=sub.render_levels=1

# Strands sampled on actual triangles so hair and beard follow the face.
hairmat,hp=mat('Hair strands',(.017,.010,.006),.53);rg=np.random.default_rng(42);body.data.calc_loop_triangles();P=V[ids];T=np.array([t.vertices[:]for t in body.data.loop_triangles]);normal=np.array([v.normal[:]for v in body.data.vertices]);Q=P-head;rel=P-E;ax=abs(rel[:,0]);front=rel[:,1]<0
def strands(name,mask,number,length,rad,beard=False):
 tt=T[mask[T].all(1)]
 if len(tt)==0:return
 A,B,C=P[tt[:,0]],P[tt[:,1]],P[tt[:,2]];area=np.linalg.norm(np.cross(B-A,C-A),axis=1);sel=rg.choice(len(tt),number,p=area/area.sum());k=rg.random((number,3));k/=k.sum(1,keepdims=True);pos=A[sel]*k[:,:1]+B[sel]*k[:,1:2]+C[sel]*k[:,2:];nn=normal[tt[sel,0]]
 cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.resolution_u=1;cu.bevel_depth=rad;cu.bevel_resolution=0
 for i,(p_,n_) in enumerate(zip(pos,nn)):
  d=n_*.45+np.array([.22*np.sign(p_[0]),.21 if not beard else -.08,-.85]);d/=max(np.linalg.norm(d),1e-5);L=length*rg.uniform(.65,1.3);spline=cu.splines.new('POLY');spline.points.add(4);q=p_+n_*.001
  for k,pt in enumerate(spline.points):
   z=k/4;xyz=q+d*L*z+n_*.007*sin(pi*z)+np.array([.002*sin(i+z*4),.002*cos(i+z*3),0]);pt.co=(*xyz,1);pt.radius=1-z*.64
 ob=bpy.data.objects.new(name,cu);s.collection.objects.link(ob);cu.materials.append(hairmat)
scalp=((rel[:,2]>.065)&(rel[:,1]<.04))|((rel[:,1]>.02)&(rel[:,2]>-.035)&(ax<.11));strands('Short visible hair',scalp&(rel[:,1]>.015),1200,.018,.00013)
beard=(rel[:,2]<-.059)&(rel[:,2]>-.145)&(rel[:,1]<.025)&(ax>.025)|( (rel[:,2]<-.085)&(rel[:,2]>-.145)&front&(ax<.060));strands('Short facial hair',beard,1900,.008,.00011,True)
brow=((rel[:,2]>.006)&(rel[:,2]<.027)&(ax>.018)&(ax<.061)&(rel[:,1]<.006));strands('Brow hair',brow,180,.004,.00009,True)
# Character on a common real 3D set with directional light and shallow depth of field.
wall,wp=mat('Earth plaster',(.145,.102,.069),.92);bg,bb=mat('Dark neutral world',(.11,.14,.17),1)
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,1.2,E[2]-.1));o=bpy.context.object;o.scale=(2,.08,2);o.data.materials.append(wall)
w=bpy.data.worlds.new('Faint ambient');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.14,.20,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
def light(name,offset,power,size,col):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.size=size;d.color=col;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);p=Vector(E);o.location=p+Vector(offset);o.rotation_euler=(p-o.location).to_track_quat('-Z','Y').to_euler()
light('Golden window key',(-.75,-.90,.6),30,.65,(1,.79,.60));light('Cool soft fill',(.67,-.50,.08),11,.9,(.64,.78,1));light('Hair and cloth rim',(.38,.60,.45),24,.55,(1,.65,.38))
cam=bpy.data.cameras.new('Portrait lens');o=bpy.data.objects.new('Portrait lens',cam);s.collection.objects.link(o);s.camera=o;cam.lens=85;cam.sensor_fit='HORIZONTAL';o.location=Vector(E)+Vector((.245,-.95,.015));target=Vector(E)+Vector((0,0,-.078));o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(E)-o.location).length;cam.dof.aperture_fstop=5.6
s.render.filepath=out;bpy.ops.render.render(write_still=True)
print('PORTRAIT DONE',out,flush=True)
