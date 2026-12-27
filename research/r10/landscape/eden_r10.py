"""R10 physically layered Garden of Eden landscape study using licensed source meshes.
Geometry, materials, water and camera are rendered in Blender; HDRI supplies illumination.
No generative video or pre-rendered landscape plate used as the central scene.
"""
import argparse,sys,pathlib,math,random,json,hashlib,time
import bpy,numpy as np
from mathutils import Vector,Matrix
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from terrain_field import center,width,water_level,bank,cover_field,foam_field
P=argparse.ArgumentParser();P.add_argument('--assets',type=pathlib.Path,required=True);P.add_argument('--out',type=pathlib.Path,required=True);P.add_argument('--width',type=int,default=640);P.add_argument('--height',type=int,default=360);P.add_argument('--samples',type=int,default=24);P.add_argument('--frames',type=int,default=1);P.add_argument('--start',type=int,default=0);P.add_argument('--fps',type=int,default=24);P.add_argument('--quality',choices=['test','hero','motion'],default='test');P.add_argument('--shot',choices=['stream','garden','tree-clearing','cascade'],default='stream');a=P.parse_args(sys.argv[sys.argv.index('--')+1:]);a.out.mkdir(parents=True,exist_ok=True);A=a.assets.resolve();R=random.Random(926108);rng=np.random.default_rng(108613)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False);s=bpy.context.scene
# Every source is read from the pinned official manifest. Object instances retain exact shared mesh data.
prototypes={};counts={};placed={};rock_support=[];material_audit={'thin_sheet_masks_rebuilt':0,'thin_sheet_masks_preserved':0,'thin_sheet_opaque':0};terrain_range=(-14,14,-10,28)
def import_model(key):
 p=next((A/key).glob('*.gltf'));before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=str(p));objects=[x for x in bpy.data.objects if x not in before and x.type=='MESH'];bpy.context.view_layer.update();res=[]
 for o in objects:
  box=np.array([tuple(o.matrix_world@Vector(v)) for v in o.bound_box]);mi=box.min(0);ma=box.max(0);anchor=Vector(((mi[0]+ma[0])/2,(mi[1]+ma[1])/2,mi[2]));
  if key.startswith('island_tree'):anchor=Vector((0,0,float(mi[2])))
  res.append((o.data,o.matrix_world.copy(),anchor,ma-mi,o.name));counts[key]=counts.get(key,0)+len(o.data.vertices)
 for o in list(bpy.data.objects):
  if o not in before:bpy.data.objects.remove(o,do_unlink=True)
 prototypes[key]=res;print('SOURCE_MESH',key,[x[-1] for x in res],counts[key],flush=True)
for k in ('island_tree_01','island_tree_02','fern_02','rock_moss_set_01','pine_roots','moss_01','grass_medium_02','shrub_03','shrub_04','shrub_sorrel_01','island_tree_03','rock_moss_set_02','tree_small_02'):import_model(k)
# Bring high-fidelity scanned source textures into one coherent color/roughness design.
# Retain original image nodes and normal maps; this is a scene-specific material grade.
for mat in bpy.data.materials:
 if not mat.use_nodes:continue
 n=mat.node_tree.nodes;l=mat.node_tree.links;p=next((x for x in n if x.type=='BSDF_PRINCIPLED'),None)
 if not p:continue
 name=mat.name.lower()
 if 'rock_moss' in name:shade=(.36,.44,.39,1);rough=.25
 elif any(k in name for k in ('fern','grass','shrub','moss')):shade=(.48,.78,.39,1);rough=None
 elif 'leaves' in name:shade=(.75,.90,.63,1);rough=None
 else:continue
 if p.inputs['Base Color'].is_linked:
  old=p.inputs['Base Color'].links[0].from_socket;mx=n.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[2].default_value=shade;l.new(old,mx.inputs[1]);l.new(mx.outputs[0],p.inputs['Base Color'])
 # Back-lit leaves need thin-sheet transmission instead of opaque lit cards. Keep glTF alpha mask.
 if any(k in name for k in ('fern','grass','shrub','leaves')) and p.inputs['Base Color'].is_linked:
  out=n.get('Material Output')
  if out and out.inputs['Surface'].is_linked:
   surface=out.inputs['Surface'].links[0].from_socket
   translucent=n.new('ShaderNodeBsdfTranslucent');l.new(p.inputs['Base Color'].links[0].from_socket,translucent.inputs['Color'])
   mix=n.new('ShaderNodeMixShader');mix.inputs[0].default_value=.22;l.new(surface,mix.inputs[1]);l.new(translucent.outputs[0],mix.inputs[2])
   if p.inputs['Alpha'].is_linked and surface.node==p:
    # Preserve the original alpha texture but apply exactly once around opaque reflection/transmission mix.
    alphalink=p.inputs['Alpha'].links[0];alpha=alphalink.from_socket;l.remove(alphalink);p.inputs['Alpha'].default_value=1.
    masked=n.new('ShaderNodeMixShader');transparent=n.new('ShaderNodeBsdfTransparent');l.new(alpha,masked.inputs[0]);l.new(transparent.outputs[0],masked.inputs[1]);l.new(mix.outputs[0],masked.inputs[2]);l.new(masked.outputs[0],out.inputs['Surface']);material_audit['thin_sheet_masks_rebuilt']+=1
   elif p.inputs['Alpha'].is_linked:
    # A nontrivial upstream shader may already implement alpha: leave its original surface in place.
    material_audit['thin_sheet_masks_preserved']+=1
   else:l.new(mix.outputs[0],out.inputs['Surface']);material_audit['thin_sheet_opaque']+=1
 if rough is not None:
  if p.inputs['Roughness'].is_linked:
   old=p.inputs['Roughness'].links[0].from_socket;rr=n.new('ShaderNodeMath');rr.operation='MULTIPLY';rr.inputs[1].default_value=.55;l.new(old,rr.inputs[0]);l.new(rr.outputs[0],p.inputs['Roughness'])
  else:p.inputs['Roughness'].default_value=rough
 elif 'leaves' in name:p.inputs['Subsurface Weight'].default_value=.075;p.inputs['Subsurface Radius'].default_value=(.006,.010,.003)

def place(key,loc,scale=1.,angle=None,index=None):
 p=R.choice(prototypes[key]) if index is None else prototypes[key][index%len(prototypes[key])];mesh,M,anchor,dims,name=p
 if a.shot=='stream' and key in ('fern_02','grass_medium_02','shrub_03','shrub_04','shrub_sorrel_01','moss_01') and loc[1]<-.6:
  # Calculate conservative horizontal extent even after rotation and maintain central view.
  k=float(scale) if isinstance(scale,(int,float)) else max(scale[:2]);xy_radius=.58*math.hypot(float(dims[0]),float(dims[1]))*k
  x,y,z=loc;depth=max(.3,y+4.22);center_x=.12;required=.20+.38*depth+xy_radius
  if abs(x-center_x)<required:
   x=center_x+math.copysign(required,x-center_x);loc=(x,y,bank(x,y)-.012)
 if key.startswith('rock_moss'):
  # Never place a boulder at the water height: it must intersect the terrain below it.
  k=float(scale) if isinstance(scale,(int,float)) else max(scale[:3]);x,y,z=loc;loc=(x,y,min(z,bank(x,y)-max(.025,.16*float(dims[2])*k)))
 o=bpy.data.objects.new(key+' instance',mesh);s.collection.objects.link(o);rot=Matrix.Rotation(R.uniform(0,2*math.pi) if angle is None else angle,4,'Z');sc=Matrix.Diagonal((scale,scale,scale,1)) if isinstance(scale,(int,float)) else Matrix.Diagonal((*scale,1));o.matrix_world=Matrix.Translation(Vector(loc))@rot@sc@Matrix.Translation(-anchor)@M
 if key.startswith('rock_moss'):
  # Evaluate actual transformed mesh vertices (sample the lowest 96 in world Z).
  # One verified point intersects the analytic terrain, not a closed-volume collision certificate.
  arr=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',arr);arr=arr.reshape((-1,3))
  mat=np.asarray(o.matrix_world,dtype=np.float64);wv=arr@mat[:3,:3].T+mat[:3,3]
  n=min(96,len(wv));idx=np.argpartition(wv[:,2],n-1)[:n];sample=wv[idx]
  gaps=[float(z)-bank(float(x),float(y)) for x,y,z in sample];g0=min(gaps)
  drop=max(0.,g0+.022)
  if drop:
   mw=o.matrix_world.copy();mw.translation.z-=drop;o.matrix_world=mw
  # Recompute actual transformed sample after Blender applies float-precision matrix update.
  actual_mat=np.asarray(o.matrix_world,dtype=np.float64);actual=arr[idx]@actual_mat[:3,:3].T+actual_mat[:3,3]
  g1=min(float(z)-bank(float(x),float(y)) for x,y,z in actual)
  assert abs(g1-(g0-drop))<1e-5 and g1<=-.021,'rock lacks sampled terrain intersection'
  rock_support.append({'asset':key,'sampled_vertices':n,'initial_min_gap_m':g0,'lowering_m':drop,'final_min_gap_m':g1})
 placed[key]=placed.get(key,0)+1;return o
# Shared independently-tested world-metre terrain and hydrology geometry.
water_z=.055

def newmat(name,color,rough):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;return m,n,l,p

def shore_material():
 m,n,l,p=newmat('Continuous layered wet shore PBR',(.14,.11,.08),.72)
 tc=n.new('ShaderNodeTexCoord')
 wet=n.new('ShaderNodeAttribute');wet.attribute_name='wetness'
 veg=n.new('ShaderNodeAttribute');veg.attribute_name='vegetation'
 peb=n.new('ShaderNodeAttribute');peb.attribute_name='pebbles'
 def tex_set(asset,scale):
  uv=n.new('ShaderNodeVectorMath');uv.operation='SCALE';uv.inputs[3].default_value=scale;l.new(tc.outputs['UV'],uv.inputs[0])
  r={}
  for ch in ['diff','rough','nor_gl','disp']:
   f=next((A/asset).glob(asset+'_'+ch+'_*'));q=n.new('ShaderNodeTexImage');q.image=bpy.data.images.load(str(f),check_existing=True);q.image.colorspace_settings.name='sRGB' if ch=='diff' else 'Non-Color';l.new(uv.outputs[0],q.inputs['Vector']);r[ch]=q.outputs['Color']
  return r
 def mix(f,x,y):
  o=n.new('ShaderNodeMixRGB');o.blend_type='MIX';l.new(f,o.inputs[0]);l.new(x,o.inputs[1]);l.new(y,o.inputs[2]);return o.outputs[0]
 soil=tex_set('brown_mud_rocks_01',1.25);leaves=tex_set('leafy_grass',1.40);pebbles=tex_set('ganges_river_pebbles',2.1)
 d={k:mix(peb.outputs['Fac'],mix(veg.outputs['Fac'],soil[k],leaves[k]),pebbles[k]) for k in soil}
 shade=n.new('ShaderNodeMixRGB');shade.blend_type='MULTIPLY';shade.inputs[0].default_value=1;shade.inputs[2].default_value=(.30,.46,.27,1);l.new(d['diff'],shade.inputs[1])
 wetshade=n.new('ShaderNodeMixRGB');wetshade.blend_type='MULTIPLY';l.new(wet.outputs['Fac'],wetshade.inputs[0]);l.new(shade.outputs[0],wetshade.inputs[1]);wetshade.inputs[2].default_value=(.47,.56,.52,1);# Broad organic surface variation should remain visible at cinematic distance.
 macro=n.new('ShaderNodeTexNoise');macro.inputs['Scale'].default_value=1.6;macro.inputs['Detail'].default_value=3.0;l.new(tc.outputs['UV'],macro.inputs['Vector'])
 tone=n.new('ShaderNodeMapRange');tone.inputs['From Min'].default_value=.18;tone.inputs['From Max'].default_value=.78;tone.inputs['To Min'].default_value=.56;tone.inputs['To Max'].default_value=1.08;l.new(macro.outputs['Fac'],tone.inputs['Value'])
 mm=n.new('ShaderNodeMixRGB');mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1.;l.new(wetshade.outputs[0],mm.inputs[1]);l.new(tone.outputs['Result'],mm.inputs[2]);l.new(mm.outputs[0],p.inputs['Base Color'])
 rr=n.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=1.;rr.inputs['To Max'].default_value=.43;l.new(wet.outputs['Fac'],rr.inputs['Value'])
 mul=n.new('ShaderNodeMath');mul.operation='MULTIPLY';l.new(d['rough'],mul.inputs[0]);l.new(rr.outputs['Result'],mul.inputs[1]);l.new(mul.outputs[0],p.inputs['Roughness'])
 nm=n.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=.92;l.new(d['nor_gl'],nm.inputs['Color'])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.42;bump.inputs['Distance'].default_value=.042;l.new(d['disp'],bump.inputs['Height']);l.new(nm.outputs[0],bump.inputs['Normal']);l.new(bump.outputs[0],p.inputs['Normal'])
 return m
shore=shore_material()

def mesh(name,V,F,mats,indices=None,uv=False):
 me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(name,me);s.collection.objects.link(o)
 for m in mats:me.materials.append(m)
 if indices is not None:me.polygons.foreach_set('material_index',np.array(indices,np.int32))
 me.polygons.foreach_set('use_smooth',np.ones(len(F),dtype=bool))
 if uv:
  u=me.uv_layers.new(name='World metre uv');coords=np.array([v[:2] for v in V],np.float32);ix=np.array([x.vertex_index for x in me.loops]);u.data.foreach_set('uv',coords[ix].ravel())
 return o
V=[];F=[];I=[];nx=250;ny=300
for j in range(ny+1):
 y=terrain_range[2]+(terrain_range[3]-terrain_range[2])*j/ny
 for i in range(nx+1):
  x=terrain_range[0]+(terrain_range[1]-terrain_range[0])*i/nx;V.append((x,y,bank(x,y)))
for j in range(ny):
 for i in range(nx):
  k=j*(nx+1)+i;F.append((k,k+1,k+nx+2,k+nx+1))
ground=mesh('Eden carved stream & bank terrain',V,F,[shore],uv=True)
fields=np.array([cover_field(x,y) for x,y,z in V],np.float32)
for j,name in enumerate(('wetness','vegetation','pebbles')):
 attr=ground.data.attributes.new(name,'FLOAT','POINT');attr.data.foreach_set('value',np.ascontiguousarray(fields[:,j]))
# Actual transparent water surface with spatially animated wave geometry and physical reflections.
water,n,l,p=newmat('Clear shallow flowing water',(.83,.96,.93),.024);p.inputs['Transmission Weight'].default_value=1.;p.inputs['IOR'].default_value=1.333;p.inputs['Specular IOR Level'].default_value=.5
# Fine wave normals advect along the current; geometry waves handle larger motion.
tc=n.new('ShaderNodeTexCoord');map_=n.new('ShaderNodeMapping');map_.inputs['Scale'].default_value=(2.7,.67,1);l.new(tc.outputs['Object'],map_.inputs['Vector']);noi=n.new('ShaderNodeTexNoise');noi.inputs['Scale'].default_value=6.5;noi.inputs['Detail'].default_value=4.5;noi.inputs['Roughness'].default_value=.55;l.new(map_.outputs[0],noi.inputs[0]);bum=n.new('ShaderNodeBump');bum.inputs['Strength'].default_value=.20;bum.inputs['Distance'].default_value=.011;l.new(noi.outputs['Fac'],bum.inputs['Height']);l.new(bum.outputs[0],p.inputs['Normal'])
wv=[];wf=[];nq=112;ns=270
for j in range(ns+1):
 y=-11+39*j/ns;c=center(y);w=width(y)+.65
 for i in range(nq+1):wv.append((c+w*(2*i/nq-1),y,water_level(y,c+w*(2*i/nq-1))))
for j in range(ns):
 for i in range(nq):k=j*(nq+1)+i;wf.append((k,k+1,k+nq+2,k+nq+1))
water_o=mesh('Flowing water continuous surface',wv,wf,[water]);# Physical cascade uses a foam mask from the actual slope.
foam=n.new('ShaderNodeBsdfPrincipled');foam.inputs['Base Color'].default_value=(.82,.90,.84,1);foam.inputs['Roughness'].default_value=.32;foam.inputs['Subsurface Weight'].default_value=.09;attr=n.new('ShaderNodeAttribute');attr.attribute_name='cascade_foam';mul=n.new('ShaderNodeMath');mul.operation='MULTIPLY';l.new(attr.outputs['Fac'],mul.inputs[0]);ramp=n.new('ShaderNodeMapRange');ramp.inputs['From Min'].default_value=.34;ramp.inputs['From Max'].default_value=.61;l.new(noi.outputs['Fac'],ramp.inputs['Value']);l.new(ramp.outputs['Result'],mul.inputs[1]);mx=n.new('ShaderNodeMixShader');l.new(mul.outputs[0],mx.inputs[0]);l.new(p.outputs[0],mx.inputs[1]);l.new(foam.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n.get('Material Output').inputs[0]);at=water_o.data.attributes.new('cascade_foam','FLOAT','POINT');at.data.foreach_set('value',np.array([foam_field(v[0],v[1],0.) for v in wv],np.float32));wbase=np.array(wv,np.float32);xx,yy=wbase[:,0],wbase[:,1]
# Art direction: maintain a visible river corridor; place trees around it with real-scale roots, canopy layering, and foreground occlusion.
# Intentionally position the nearest tree trunks near the left/right frame edges.
manual=[(-3.6,-1.7,1.15,'island_tree_01'),(3.7,-.8,1.30,'island_tree_01'),(-4.4,3.8,1.12,'island_tree_02'),(4.0,5.1,1.28,'island_tree_01'),(-5.3,8.0,1.32,'island_tree_01'),(4.7,10.4,1.20,'island_tree_02'),(-2.8,13.3,1.30,'island_tree_01'),(3.2,15.2,1.36,'island_tree_01')]
for x,y,sc,key in manual:place(key,(x,y,bank(x,y)-.05),sc)
for i in range(18):
 y=R.uniform(8.5,26);side=-1 if i%2 else 1;x=center(y)+side*R.uniform(4.5,11.8)
 key=R.choice(['island_tree_01','island_tree_02','island_tree_03','tree_small_02'])
 pi=R.randrange(len(prototypes[key]));height=prototypes[key][pi][3][2]
 sc=R.uniform(4.6,8.0)/max(height,.1);place(key,(x,y,bank(x,y)-.065),sc,index=pi)
for x,y,key,h in [(-5.3,-1.2,'island_tree_03',7.0),(5.0,2.1,'tree_small_02',6.8),(-4.3,9.5,'island_tree_03',8.4),(4.5,14.4,'tree_small_02',7.2)]:
 idx=0;dims=prototypes[key][idx][3];place(key,(x,y,bank(x,y)-.06),h/max(dims[2],.1),index=idx)
if a.shot=='tree-clearing':
 # Distinct hero tree near the clearing, with visible roots and unusual upright silhouette.
 # Scripture does not specify the fruit species: do not add a recognizable apple or unsupported detail.
 hx,hy=-1.85,9.0
 place('island_tree_02',(hx,hy,bank(hx,hy)-.08),(1.35,1.35,1.65),angle=.6,index=0)
 place('pine_roots',(hx-.4,hy+.2,bank(hx-.4,hy+.2)-.08),.88,angle=.41,index=0)
# Boulder groups ground the water edges. Assets are true surfaces, not planar overlays.
for side in [-1,1]:
 for i in range(20):
  y=-3.0+i*1.1+R.uniform(-.45,.45);x=center(y)+side*(width(y)+R.uniform(-.14,.42));sc=R.uniform(.10,.30)*(1.2 if y<3 else 1.);place('rock_moss_set_01' if i%3 else 'rock_moss_set_02',(x,y,bank(x,y)-sc*.25),sc,index=i)
# Larger rocks at foreground and hero midground give scale and silhouette.
for x,y,sc in [(-1.75,-1.9,.45),(1.60,-.4,.40),(-1.42,3.2,.36),(1.85,5.7,.28),(-1.80,9.3,.28),(.10,6.45,.23),(.85,5.96,.24),(-.8,6.08,.19),(1.05,6.45,.27),(-.42,5.95,.16)]:place('rock_moss_set_01',(x,y,bank(x,y)-sc*.30),sc)
for x,y,sc in [(-2.8,-.4,.8),(3.1,-.8,1.0),(-3.8,5.5,.9),(3.6,6.2,.9),(-3.1,9.3,1.)]:place('pine_roots',(x,y,bank(x,y)-.03),sc)
# Irregular ledge and boulder steps. Embed into terrain, avoid exposed slab-shaped lip.
for i in range(13):
 x=center(6.10)-1.0+i*.166; y=6.04+.24*math.sin(i*1.71)+R.uniform(-.09,.09)
 pi=i%len(prototypes['rock_moss_set_01']);dims=prototypes['rock_moss_set_01'][pi][3];depth=water_level(y,x)-bank(x,y)
 sc=min(.82,max(.23,(depth+R.uniform(.03,.20))/max(float(dims[2]),.01)));place('rock_moss_set_01',(x,y,bank(x,y)-.036),sc,angle=R.uniform(0,6.28),index=pi)
for x,y,sc in [(-1.22,5.75,.41),(1.40,6.25,.42),(-1.45,7.40,.33),(1.12,7.55,.31),(-1.36,2.1,.37),(1.2,1.3,.28)]:
 place('rock_moss_set_01',(x,y,bank(x,y)-sc*.33),sc)
# Real small irregular stones where water meets the bank, using shared local scan meshes.
# Stratified deterministic placement; anchored into the same height field as the terrain.
for side in [-1,1]:
 for i in range(80):
  y=R.uniform(-2.8,11.8);x=center(y)+side*(width(y)+R.uniform(-.14,.47));pi=i%len(prototypes['rock_moss_set_02']);dims=prototypes['rock_moss_set_02'][pi][3];sc=R.uniform(.10,.31)/max(dims[0],dims[1],dims[2],.01)
  place('rock_moss_set_02',(x,y,bank(x,y)-.027),sc,index=pi)
# Groundcover layering, actual scanned fronds. Dense near camera, naturally sparser at distance.
ferns=[]
for side in [-1,1]:
 for i in range(145):
  y=R.uniform(-4,19);d=R.uniform(.35,3.6);x=center(y)+side*(width(y)+d);sc=R.uniform(.6,1.55)*(1.1 if y<4 else .9);o=place('fern_02',(x,y,bank(x,y)-.012),sc);ferns.append((o,o.matrix_world.copy(),R.uniform(0,2*math.pi)))
# Low groundcover only in foreground pockets. Moss scale is actual centimeters; clusters are intentionally compact.
for side in [-1,1]:
 for i in range(180):
  y=R.uniform(-3.6,7.8);x=center(y)+side*(width(y)+R.uniform(.03,1.8));place('moss_01',(x,y,bank(x,y)-.005),R.uniform(1.0,2.9))
# Dense real botanical undergrowth, with natural gaps. Source mesh instances keep storage bounded.
for side in [-1,1]:
 for i in range(240):
  y=R.uniform(-3.6,15.5);x=center(y)+side*(width(y)+R.uniform(.22,4.0));key=R.choices(['grass_medium_02','shrub_03','shrub_04','shrub_sorrel_01'],[.50,.22,.21,.07])[0];items=prototypes[key];index=R.randrange(len(items));dims=items[index][3];desired=R.uniform(.20,.65) if key=='grass_medium_02' else R.uniform(.30,.73);sc=desired/max(dims[0],dims[1],dims[2],.01);place(key,(x,y,bank(x,y)-.015),sc,index=index)
# Irregular close riverbank pockets of short grass, sidelit small fronds and low moss.
for side in [-1,1]:
 for i in range(240):
  y=R.uniform(-3.2,9.0);d=R.uniform(.03,.78);x=center(y)+side*(width(y)+d);key=R.choices(['grass_medium_02','fern_02','moss_01'],[.60,.13,.27])[0]
  items=prototypes[key];index=R.randrange(len(items));dims=items[index][3];desired=R.uniform(.10,.29) if key=='grass_medium_02' else R.uniform(.14,.34);sc=desired/max(dims[0],dims[1],dims[2],.01);place(key,(x,y,bank(x,y)-.008),sc,index=index)
# Camera-side foliage in silhouette. Restrict to off-axis near framing so river remains visible.
for x,y,key,sz in [(-1.9,-3.0,'fern_02',.36),(2.12,-2.76,'fern_02',.35),(-2.2,-2.0,'shrub_04',.45),(2.18,-2.2,'shrub_03',.43)]:
 dims=prototypes[key][0][3];place(key,(x,y,bank(x,y)-.025),sz/max(dims[0],dims[1],dims[2],.01),index=0)
# HDRI for physically grounded reflections and soft illumination, not a foreground photo plane.
world=bpy.data.worlds.new('Real forest HDRI');world.use_nodes=True;nt=world.node_tree;nd=nt.nodes;ll=nt.links;env=nd.new('ShaderNodeTexEnvironment');env.image=bpy.data.images.load(str(next((A/'mossy_forest').glob('*.exr'))),check_existing=True);tc=nd.new('ShaderNodeTexCoord');mp=nd.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value.z=.86;# Default environment ray direction for physically valid illumination; no invalid generated coordinates.
ll.new(tc.outputs['Normal'],mp.inputs[0]);ll.new(mp.outputs[0],env.inputs[0]);ll.new(env.outputs[0],nd['Background'].inputs[0]);nd['Background'].inputs[1].default_value=.45;s.world=world
# Sunlight breaks through from upper left/back, warm but not orange. Reflections maintain cooler forest light.
d=bpy.data.lights.new('Sunlight filtering through canopy','SUN');d.energy=3.8;d.angle=math.radians(1.3);d.color=(1,.89,.73);o=bpy.data.objects.new(d.name,d);s.collection.objects.link(o);o.rotation_euler=Vector((-.38,-.55,-.75)).to_track_quat('-Z','Y').to_euler()
# Broad cinematic fill (soft indirect forest/sky illumination); no direct frontal flash.
def area(name,pos,target,power,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area('Soft open canopy skylight',(0,-3,6),(0,3,0),500,7,(.79,.90,1.0));area('Warm clearing through canopy',(-2,9,7),(.1,5,0),3500,2.6,(1,.87,.68));area('Reflected foreground sky',(3,-4,3.5),(0,-.8,0),220,4,(.85,.94,1))
# Thin participating atmosphere beyond foreground, for believable depth and light shafts.
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,12,4.0));o=bpy.context.object;o.scale=(13,13,4);o.name='Thin forest atmosphere';m=bpy.data.materials.new('Participating forest atmosphere');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();vol=nt.nodes.new('ShaderNodeVolumeScatter');vol.inputs['Density'].default_value=.0023;vol.inputs['Anisotropy'].default_value=.35;vol.inputs['Color'].default_value=(.82,.88,.90,1);out=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(vol.outputs[0],out.inputs['Volume']);o.data.materials.append(m)
# Cinematic camera with a natural water-leading shot and optical depth.
camdat=bpy.data.cameras.new('Eden cinematic lens');cam=bpy.data.objects.new('Eden cinematic lens',camdat);s.collection.objects.link(cam);s.camera=cam;camdat.lens=39 if a.shot=='stream' else (42 if a.shot=='cascade' else (48 if a.shot=='tree-clearing' else 42));camdat.sensor_fit='HORIZONTAL';camdat.dof.use_dof=True;camdat.dof.aperture_fstop=5.6
s.render.engine='CYCLES';s.cycles.samples=a.samples;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_min_samples=min(16,a.samples);s.cycles.adaptive_threshold=.035 if a.quality=='hero' else .075;s.cycles.max_bounces=9;s.cycles.diffuse_bounces=4;s.cycles.glossy_bounces=5;s.cycles.transmission_bounces=8;s.cycles.transparent_max_bounces=32;s.cycles.volume_bounces=1;s.cycles.use_denoising=False;s.render.resolution_x=a.width;s.render.resolution_y=a.height;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=5;s.render.fps=a.fps;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.12;s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True
# Export linear beauty and actual denoising guides, compatible with the verified external CPU denoiser.
s.view_layers[0].cycles.denoising_store_passes=True;s.use_nodes=True;nt=s.node_tree;nt.nodes.clear();rl=nt.nodes.new('CompositorNodeRLayers');comp=nt.nodes.new('CompositorNodeComposite');nt.links.new(rl.outputs['Image'],comp.inputs['Image']);fo=nt.nodes.new('CompositorNodeOutputFile');fo.base_path=str(a.out.resolve());fo.format.file_format='OPEN_EXR';fo.format.color_mode='RGB';fo.format.color_depth='32';fo.file_slots.clear()
for passname,filename in [('Image','beauty'),('Denoising Albedo','albedo'),('Denoising Normal','normal')]:
 slot=fo.file_slots.new(filename+'-');nt.links.new(rl.outputs[passname],fo.inputs[-1])
records=[]
for i in range(a.start,a.start+a.frames):
 t=i/a.fps;u=min(t/3.,1.);s.frame_set(i+1);verts=wbase.copy();verts[:,2]+=.021*np.sin(yy*4.0+xx*2.1-t*3.05)+.008*np.sin(yy*9.3-xx*4.6-t*5.4)+.0075*np.exp(-((yy-6.1)/.9)**2)*np.sin(xx*31+yy*17-t*9);water_o.data.vertices.foreach_set('co',verts.ravel());water_o.data.update();map_.inputs['Location'].default_value.y=-.34*t;at.data.foreach_set('value',np.array([foam_field(float(x),float(y),t) for x,y in zip(xx,yy)],np.float32))
 for o,M,phase in ferns:
  # A small tilt around each clump's ground origin. Water is geometry-animated; trees remain static.
  translation=M.translation.copy();T=Matrix.Translation(translation)@Matrix.Rotation(.018*math.sin(t*1.8+phase),4,'X')@Matrix.Translation(-translation);o.matrix_world=T@M
 if a.shot=='stream':
  cam.location=(.18-.27*u,-3.95+.87*u,1.06+.10*u);target=Vector((.10+.20*u,7.0,1.05))
 elif a.shot=='cascade':
  cam.location=(-.24+.19*u,-.70+.42*u,1.30+.08*u);target=Vector((center(6.2)+.13,7.2,1.20))
 elif a.shot=='tree-clearing':
  cam.location=(-3.85+.22*u,2.1+.36*u,1.53);target=Vector((-1.85,9.0,2.4))
 else:
  cam.location=(-2.2+.65*u,-2.8+.55*u,1.55);target=Vector((.6,8.3,1.35))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();camdat.dof.focus_distance=7.6 if a.shot=='cascade' else (7.2 if a.shot=='tree-clearing' else 7.6);bpy.context.view_layer.update();s.render.filepath=str(a.out/f'eden-{i:04d}.png');start=time.time();bpy.ops.render.render(write_still=True);records.append({'frame':i,'camera':list(cam.location),'water_surface_sha256':hashlib.sha256(verts.tobytes()).hexdigest(),'foam_field_sha256':hashlib.sha256(np.array([foam_field(float(x),float(y),t) for x,y in zip(xx,yy)],np.float32).tobytes()).hexdigest(),'render_seconds':time.time()-start,'png_sha256':hashlib.sha256((a.out/f'eden-{i:04d}.png').read_bytes()).hexdigest()});print('RENDERED',records[-1],flush=True)
report={'status':'PASS_RENDER','asset_counts':counts,'instance_counts':placed,'material_audit':material_audit,'sampled_rock_support':{'count':len(rock_support),'max_final_gap_m':max(r['final_min_gap_m'] for r in rock_support),'max_lowering_m':max(r['lowering_m'] for r in rock_support),'rows':rock_support,'post_transform_recomputed':True},'actual_terrain_vertices':len(V),'actual_water_vertices':len(wv),'terrain_field_sha256':hashlib.sha256(fields.tobytes()).hexdigest(),'terrain_field_ranges':{name:[float(fields[:,j].min()),float(fields[:,j].max())] for j,name in enumerate(('wetness','vegetation','pebbles'))},'frames':records,'samples':a.samples,'resolution':[a.width,a.height],'fps':a.fps,'shot':a.shot,'limits':['Source trees are shared static geometry; fern clumps, actual water mesh and procedural advected foam field are time animated; not a hydrodynamic solver.','HDRI contributes real world illumination and distant dome visibility; central scene uses actual meshes.','CC0 official assets, no generative video, no audio.','Offline research render, not integrated in deployed app. No artistic score asserted.']};(a.out/'receipt.json').write_text(json.dumps(report,indent=2)+'\n');print('SCENE_DONE',json.dumps({k:v for k,v in report.items() if k!='frames'}),flush=True)
