"""Use the project's original reconstructed dressed rig and facial pipeline."""
import sys,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'research/r4/rig-rebuild'))
sys.path.insert(0,str(ROOT/'research/r7/genesis'))
import bpy,math,json,numpy as np
from mathutils import Vector
import actor,face3,hq
actor.HS=(1.00,1.00,1.00);actor.NW=(1.,1.)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
a=actor.Actor('man',{'head/head-oval':.50,'nose/nose-hump-incr':.33,'C:inner-decr':.17,'E:height2-incr':0.},hair=None,beard=None,brow=None,skin='olive',cols={'robe':'linen'},age=.30,seed=17)
# CC0 expression targets from pinned MakeHuman tree; verify upstream Git blob hashes separately.
import gzip
_original_delta=actor.delta
def local_delta(name):
 p=ROOT/'research/r7/genesis/expression'/(name+'.target')
 if not p.exists():return _original_delta(name)
 I=[];X=[]
 for line in p.read_text().splitlines():
  if not line.strip() or line.startswith('#'):continue
  i,x,y,z=line.split();I.append(int(i));X.append((float(x)*.1,-float(z)*.1,float(y)*.1))
 return np.array(I),np.array(X,np.float32)
actor.delta=local_delta
a.face('calm',mouth=.015,more={'B:up':.13,'L:slit':.15,'B:inner-up':.07,'mouth-corner-puller':.13})
# Freeze the shape before constructing strands and facial detail so they follow the new expression.
a.O['body'].data.vertices.foreach_get('co',a.V.ravel())
B=a.O['body'];me=B.data;a.NN=np.empty(a.n*3,np.float32);me.vertices.foreach_get('normal',a.NN);a.NN=a.NN.reshape(-1,3);T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);a.T=T.reshape(-1,3);a.at_=lambda n,v:me.attributes[n].data.foreach_set('value',v.astype(np.float32))
me.materials.clear();me.materials.append(hq.skin2(actor.SKIN['olive'],.37,0))
face3.photo(a,actor.SKIN['olive'],'olive',.37,False)
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from eyes import build_eyes,aim_eyes
eye_geometry=build_eyes(a)
print('EYE_GEOMETRY',eye_geometry,flush=True)
# SSS restrained to avoid waxy appearance, facial microtexture retained.
skin=me.materials[0];pr=actor._pr2(skin);pr.inputs['Subsurface Weight'].default_value=.16;pr.inputs['Subsurface Radius'].default_value=(.006,.0025,.0014);pr.inputs['Specular IOR Level'].default_value=.32
for md in B.modifiers:
 if md.type=='SUBSURF':md.render_levels=2

# Groom is created after the new anatomical graft, not on the old scalp.
beard_attr=me.attributes.get('beardsh')
if beard_attr:
 bs=np.empty(len(beard_attr.data),np.float32);beard_attr.data.foreach_get('value',bs);beard_attr.data.foreach_set('value',np.zeros_like(bs))
for node in skin.node_tree.nodes:
 if node.type=='MAP_RANGE' and abs(node.inputs[2].default_value-.45)<1e-4 and abs(node.inputs[4].default_value-.30)<1e-4:
  node.inputs[4].default_value=.78
nt=skin.node_tree;old=pr.inputs['Base Color'].links[0].from_socket;tc=nt.nodes.new('ShaderNodeTexCoord');nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=370;nz.inputs['Detail'].default_value=3.0;nt.links.new(tc.outputs['Object'],nz.inputs[0]);r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.88,.84,.83,1);r.color_ramp.elements[1].color=(1.07,1.04,1.03,1);nt.links.new(nz.outputs['Fac'],r.inputs[0]);mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;nt.links.new(old,mix.inputs[1]);nt.links.new(r.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],pr.inputs['Base Color'])

from skin_microdetail import add_skin_microdetail
add_skin_microdetail(skin,scale=90,height=.000075,strength=.40)
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/'materials'))
from professional_head import graft,aim_native
kind='sculpting' if '--sculpt' in sys.argv else 'animation'
new_head,head_receipt=graft(a,pathlib.Path(__file__).resolve().parent/('male-head-source.blend' if '--male' in sys.argv else 'selected-head-source.blend'),kind)
print('HEAD_GRAFT',head_receipt,flush=True)
if '--morphs' in sys.argv:
 from facial_morphs import build_morphs
 head_receipt['expression_morphs']=build_morphs(new_head,a.r8_original_mesh,*a.r8_surface_map,a.head,actor.delta);print('MORPHS',head_receipt['expression_morphs'],flush=True)
 if '--verify-only' in sys.argv:
  outdir=pathlib.Path(sys.argv[sys.argv.index('--')+1]);outdir.mkdir(parents=True,exist_ok=True);(outdir/'morph-receipt.json').write_text(json.dumps(head_receipt,indent=2));sys.exit(0)
# Shorter, swept-back groom with fine 60-micron strands; adjust using actual scalp surface.
hq.hairs(a,.065,43000,(.014,.008,.003),part=.15,wave=.32,rad=.000035,seed=17,clump=1100,back=.85)
hq.brows(a,(.034,.018,.009),n=480,seed=19,thick=.65)
for k,o_ in a.O.items():
 if k not in ('robe','tunic','sheet'):continue
 me_=o_.data;P=np.empty(len(me_.vertices)*3,np.float32);me_.vertices.foreach_get('co',P);P=P.reshape(-1,3);Q=np.stack([P[:,0]+.7*P[:,1],P[:,2],0*P[:,0]],1);at=me_.attributes.get('flat') or me_.attributes.new('flat','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',Q.astype(np.float32).ravel());me_.materials.clear();me_.materials.append(hq.linen('Worn linen',(.30,.23,.15),dirt=.39))

from wardrobe_finish import add_canvas_detail,collar_hem
import bpy
robe=a.O['robe'];tile=pathlib.Path(__file__).resolve().parent/'materials/canvas_01.disp.tif';add_canvas_detail(robe.data.materials[0],tile)
trim=bpy.data.materials.new('Woven neckline hem');trim.use_nodes=True;trim.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.24,.17,.10,1);trim.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.85
_,wardrobe_receipt=collar_hem(robe,a.r,trim);print('WARDROBE',wardrobe_receipt,flush=True)

import os,random,time
from math import sin,cos,pi
from mathutils import Matrix
from mathutils import noise as mn
from act3 import arm,look,lean,st,rest,kneel
argv=sys.argv[sys.argv.index('--')+1:]
out=pathlib.Path(argv[0]);out.mkdir(parents=True,exist_ok=True)
W=int(argv[1]);H=int(argv[2]);S=int(argv[3]);N=int(argv[4]);fps=int(argv[5]);start=int(argv[6]) if len(argv)>6 else 0;scans=True
R=random.Random(32791);rng=np.random.default_rng(26)
bpy.context.view_layer.update()
# More convincing material variation in the existing cloth, less evenly illuminated.
def mat(name,color,rough=.7):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;return m,n,l,p
def organic(name,a0,a1,rough=.85,scale=5,stretch=(1,1,1),bump=.12):
 m,n,l,p=mat(name,a1,rough);tc=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=stretch;l.new(tc.outputs['Object'],v.inputs[0]);t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=6;t.inputs['Roughness'].default_value=.77;l.new(v.outputs[0],t.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.2;r.color_ramp.elements[0].color=(*a0,1);r.color_ramp.elements[1].position=.78;r.color_ramp.elements[1].color=(*a1,1);l.new(t.outputs['Fac'],r.inputs[0]);l.new(r.outputs['Color'],p.inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.65;b.inputs['Distance'].default_value=bump;l.new(t.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal']);return m
bark=organic('Oak fissured bark',(.021,.017,.013),(.17,.115,.066),.91,8,(4.5,4.5,.20),.13)
soil=organic('Loam and moss',(.015,.021,.009),(.14,.12,.050),.95,6,(1,1,1),.065)
moss=organic('Moss covered roots',(.015,.035,.008),(.09,.15,.025),.92,16,(1,1,1),.04)
stone=organic('Weathered stream rock',(.035,.045,.032),(.19,.21,.17),.82,5,(1,1,1),.075)
if scans:
 sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
 from scanned_materials import scanned_material
 bark=scanned_material('CC0 scanned oak bark','jolcham_oak_bark_01',(2.2,2.2,1.5),.05,(.72,.69,.65,1))
 soil=scanned_material('CC0 scanned organic forest floor','forest_floor',(.65,.65,.65),.027,(.72,.79,.60,1))

leafm=[]
for i,c in enumerate([(.028,.073,.012),(.055,.122,.021),(.095,.17,.036),(.13,.21,.047),(.026,.10,.045),(.18,.22,.068)]):
 m,n,l,p=mat('Canopy and understorey %d'%i,c,.52);p.inputs['Specular IOR Level'].default_value=.27
 tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=15;t.inputs['Detail'].default_value=3;l.new(tc.outputs['Generated'],t.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*[z*.5 for z in c],1);r.color_ramp.elements[1].color=(*[z*1.35 for z in c],1);l.new(t.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.21;b.inputs['Distance'].default_value=.006;l.new(t.outputs['Fac'],b.inputs['Height']);l.new(b.outputs[0],p.inputs['Normal']);tr=n.new('ShaderNodeBsdfTranslucent');tr.inputs['Color'].default_value=(*[z*1.65 for z in c],1);mix=n.new('ShaderNodeMixShader');mix.inputs[0].default_value=.3;l.new(p.outputs[0],mix.inputs[1]);l.new(tr.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],n.get('Material Output').inputs[0]);leafm.append(m)
def mesh(name,v,f,materials,idx=None,smooth=True):
 me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);s.collection.objects.link(o)
 for m in materials:me.materials.append(m)
 if idx is not None:me.polygons.foreach_set('material_index',idx)
 if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
 return o
# Original project's recursive oak architecture (places.py::tree), reimplemented
# locally with pronounced root transitions, narrower oak clusters, anisotropic PBR bark.
def trees(kind,seed,height):
 rg=np.random.default_rng(seed);v=[];f=[];idx=[];tips=[]
 def tb(pts,rs,seg):
  b0=len(v)
  for i,p in enumerate(pts):
   d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d)+1e-8;u=np.cross(d,[0,1.,.11]);u/=np.linalg.norm(u)+1e-8;w=np.cross(d,u)
   for k in range(seg):
    t=2*pi*k/seg;rr=rs[i]*(1+.12*sin(5*t+i*.2)+.09*sin(9*t+i*.7));v.append(p+(u*cos(t)+w*sin(t))*rr)
  for i in range(len(pts)-1):
   for j in range(seg):f.append((b0+i*seg+j,b0+i*seg+(j+1)%seg,b0+(i+1)*seg+(j+1)%seg,b0+(i+1)*seg+j));idx.append(0)
 def br(p,d,L,r,depth):
  pts=[p]
  for i in range(7):
   d=d+rg.normal(0,.15 if depth>1 else .27,3)+np.array([0,0,.03]);d/=np.linalg.norm(d)+1e-8;p=p+d*L/7;pts.append(p)
  tb(pts,np.linspace(r,r*(.42 if depth>1 else .2),8),18 if depth==4 else (10 if depth>1 else 5))
  if depth:
   for q in range(4):br(pts[rg.integers(4,8)],d*.65+rg.normal(0,.66,3)*[1.1,1.1,.60],L*rg.uniform(.53,.79),r*.48,depth-1)
  else:tips.extend(pts[3:])
 # trunk, then branch groups
 for i in range(7):
  ang=i*2*pi/7;rr=rg.uniform(.6,1.2);p=np.array([0.,0.,.20]);p2=np.array([cos(ang)*rr*.47,sin(ang)*rr*.47,.05]);p3=np.array([cos(ang)*rr,sin(ang)*rr,-.03]);tb([p,p2,p3],[.20,.12,.025],10)
 br(np.array([0.,0.,-.1]),np.array([.045,.055,1.]),3.0,.38,4)
 T=np.array(tips);n=36000;c=T[rg.integers(len(T),size=n)]+np.clip(rg.normal(0,1,(n,3)),-1.7,1.7)*[.19,.19,.16];d=rg.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);q=np.cross(d,rg.normal(0,1,(n,3)));q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-8
 L=rg.uniform(.05,.13,(n,1));ww=L*.33
 Q=np.stack([c,c+d*L*.42+q*ww,c+d*L,c+d*L*.42-q*ww],1).reshape(-1,3)
 b=len(v);v.extend(Q);ii=np.arange(n)*4+b;f.extend(np.stack([ii,ii+1,ii+2,ii+3],1).tolist());idx.extend(rg.integers(1,7,n).tolist())
 ob=mesh('Oak specimen %d'%seed,v,f,[bark]+leafm,idx);ob.scale=(height/5,)*3;return ob
# Graded clearing rises behind Adam. Dense trees physically occlude sky.
def ground(x,y):
 return -.03 + .055*sin(x*1.4)*cos(y*1.5)+.028*sin(x*5.7+y*2.7)+.018*cos(x*9-y*6)+.025*max(0,y)
spec=[trees('oak',51,5.6),trees('oak',81,6.6),trees('oak',39,6.0)]
for j,(x,y,sc) in enumerate([(-3.35,4.6,.9),(3.8,5.2,.9),(-5.1,7.3,1.1),(5.8,8.2,1.1),(-.7,9.0,1.2),(2.4,10.3,1.2),(-5,12,1.3),(5.8,14,1.2),(-2.5,14,1.4),(1.2,16,1.3),(-5.4,16,1.5),(4.2,18,1.4)]):
 template=spec[j%3];o=template.copy();o.data=template.data;s.collection.objects.link(o);o.location=(x,y,ground(x,y));o.rotation_euler.z=R.uniform(0,6.28);o.scale=tuple(z*sc for z in template.scale)
for o in spec:bpy.data.objects.remove(o,do_unlink=True)
# 3D grass blades, wild flowers, and fern understorey. Fine scale instead of flat geometric blobs.
v=[];f=[]
for j in range(121):
 for i in range(121):x=-6+i*.1;y=-3+j*.15;v.append((x,y,ground(x,y)))
for j in range(120):
 for i in range(120):q=j*121+i;f.append((q,q+1,q+122,q+121))
mesh('Terrain with irregular relief',v,f,[soil])
def grass():
 V=[];F=[];I=[]
 for k in range(43000):
  x=R.uniform(-5.4,5.4);y=R.uniform(-2.5,9)
  if (x+.18)**2+(y+.02)**2<.34 or (sin(x*2.1)+cos(y*2.2))<-1.2:continue
  z=ground(x,y);h=R.uniform(.07,.22)*(1+.75*max(0,sin(x*3+y*2)));width=R.uniform(.008,.015);theta=R.random()*2*pi;u=Vector((cos(theta),sin(theta),0));w=Vector((-sin(theta),cos(theta),0));b=Vector((x,y,z));q=len(V)
  for t in (0,.4,.75,1.):
   c=b+u*h*t*t*.45+Vector((0,0,h*t));ww=width*(1-.92*t);V.extend([c+w*ww*.5,c-w*ww*.5])
  for j in range(3):F.append((q+2*j,q+2*j+1,q+2*j+3,q+2*j+2));I.append(R.randrange(6))
 mesh('Fine meadow blade geometry',V,F,leafm,I)
grass()
class Plant:
 def __init__(self):self.v=[];self.f=[];self.i=[]
 def leaf(self,base,tip,width,material):
  b,t=Vector(base),Vector(tip);d=t-b;side=d.cross(Vector((0,0,1)));side.normalize();normal=side.cross(d).normalized();i=len(self.v);self.v.extend([b,b+d*.28+side*width*.70,b+d*.64+side*width,b+d*.85+side*width*.54,t,b+d*.85-side*width*.54,b+d*.64-side*width,b+d*.28-side*width*.7,b+d*.48+normal*width*.2])
  for k in range(8):self.f.append((i+k,i+(k+1)%8,i+8));self.i.append(material)
 def build(self,name):return mesh(name,self.v,self.f,leafm,self.i)
P=Plant();F=Plant()
for j in range(170):
 x=R.uniform(-4.9,4.9);y=R.uniform(-2.7,8)
 if abs(x)<.67 and y<.7:continue
 b=Vector((x,y,ground(x,y)));batch=F if y<-.7 else P
 for k in range(R.randint(5,9)):
  angle=R.random()*2*pi;L=R.uniform(.21,.62);dr=Vector((cos(angle),sin(angle),0));side=Vector((-sin(angle),cos(angle),0))
  for j in range(1,12):
   t=j/12;p=b+dr*L*t+Vector((0,0,L*(sin(t*pi*.89)*.57+.09*t)));w=L*.22*sin(pi*t)**.65
   for flip in [-1,1]:batch.leaf(p,p+side*w*flip+dr*.043+Vector((0,0,-.021)),w*.13,R.randrange(6))
P.build('Fine articulated fern fronds');fore=F.build('Foreground ferns')
for j in range(48):
 x=R.uniform(-3.2,3.2);y=R.uniform(-1.6,5.8)
 if abs(x)<.6 and y<.7:continue
 rad=R.uniform(.07,.24);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=rad,location=(x,y,ground(x,y)+.03));o=bpy.context.object;o.scale=(R.uniform(.7,1.5),R.uniform(.7,1.5),R.uniform(.5,.8));o.rotation_euler=(R.random(),R.random(),R.random())
 for vv in o.data.vertices:vv.co*=.85+.22*mn.fractal(vv.co/rad*1.7,1.1,2.1,4)
 o.data.materials.append(stone if j%4 else moss);o.data.shade_smooth()
# Golden atmospheric dawn. A bounded participating medium physically scatters backlight.
world=bpy.data.worlds.new('Eden dawn');s.world=world;world.use_nodes=True;n=world.node_tree.nodes;l=world.node_tree.links
sky=n.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=.19;sky.sun_rotation=2.1;sky.sun_disc=False;sky.altitude=.16;l.new(sky.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=.18
def area(name,loc,at,power,size,col):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=col;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
# warm directional sun, broad gentle fill, and intentional shadows rather than frontal wash.
d=bpy.data.lights.new('Sun at dawn','SUN');d.energy=2.4;d.angle=.035;d.color=(1,.66,.29);o=bpy.data.objects.new(d.name,d);s.collection.objects.link(o);o.rotation_euler=Vector((-.38,-.88,-.48)).to_track_quat('-Z','Y').to_euler()
area('Warm edge through branches',(1.0,2.55,3.3),(0,0,1.4),320,1.3,(1,.68,.33))
area('Muted skylight',(-1.35,-1.7,2.7),(0,0,1.58),105,1.2,(.82,.91,1.))
area('Soft amber reflected earth',(1.4,-1.0,.7),(0,0,1.3),17,2,(1,.76,.53))
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,5,3.0));vol=bpy.context.object;vol.scale=(8,8,4);vol.name='Morning mist volume';vmat=bpy.data.materials.new('Morning mist scattering');vmat.use_nodes=True;nt=vmat.node_tree;nt.nodes.clear();v=nt.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=.001;v.inputs['Anisotropy'].default_value=.45;v.inputs['Color'].default_value=(.82,.88,.86,1);o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(v.outputs[0],o.inputs['Volume']);vol.data.materials.append(vmat)
# An intentional awakening pose: arms closer to body, asymmetric relaxed weight,
# head turned toward dawn with uplifted gaze. Use original rig pose helpers.
def pose(t):
 u=.5-.5*cos(min(t/2.5,1)*pi);st(a,.08,0,-14+4*u,.01);lean(a,-2,-1);look(a,-3-4*u,4+4*u,-3)
 # one palm near chest, other hanging low, no T-pose.
 arm(a,'L',12+4*u,3,44+5*u,20);arm(a,'R',7,0,23,3);hq.curl(a,'L',12);hq.curl(a,'R',10)
 rest(a,t*.18,.1,.45)
 bpy.context.view_layer.update()
 E=(a.r.matrix_world@a.r.pose.bones['eye.L'].head+a.r.matrix_world@a.r.pose.bones['eye.R'].head)/2
 cam.location=E+Vector((.34-.08*u,-.94+.08*u,.012+.025*u));target=E+Vector((-.032,0,-.055));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();camdat.dof.focus_distance=(E-cam.location).length
 if new_head.data.shape_keys:
  ranges={'BrowRaise':.15+.65*u,'SoftLidSlit':.1+.2*(1-u),'GentleSmile':.12+.55*u,'SmallMouthOpen':.09+.18*u}
  for key,val in ranges.items():
   if key in new_head.data.shape_keys.key_blocks:new_head.data.shape_keys.key_blocks[key].value=val
  bpy.context.view_layer.update()
 gaze=cam.location+Vector((-.075,.03,.065));errors=aim_native(a,gaze);print('GAZE',errors,flush=True)
 global gaze_errors
 gaze_errors=errors
 fore.rotation_euler.y=.004*sin(t*1.8)
 bpy.context.view_layer.update()
camdat=bpy.data.cameras.new('Genesis cinematography');cam=bpy.data.objects.new('Genesis cinematography',camdat);s.collection.objects.link(cam);s.camera=cam;camdat.lens=83;camdat.sensor_fit='HORIZONTAL';camdat.dof.use_dof=True;camdat.dof.aperture_fstop=4.8
s.render.engine='CYCLES';s.cycles.samples=S;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.055;s.cycles.adaptive_min_samples=16;s.cycles.max_bounces=4;s.cycles.volume_bounces=0;s.cycles.use_denoising=False;s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=8;s.render.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.12;s.render.image_settings.file_format='PNG';s.render.fps=fps
s.view_layers[0].cycles.denoising_store_passes=True
s.use_nodes=True;nt=s.node_tree;nt.nodes.clear();rl=nt.nodes.new('CompositorNodeRLayers');comp=nt.nodes.new('CompositorNodeComposite');nt.links.new(rl.outputs['Image'],comp.inputs['Image'])
fo=nt.nodes.new('CompositorNodeOutputFile');fo.base_path=str(out.resolve());fo.format.file_format='OPEN_EXR';fo.format.color_mode='RGB';fo.format.color_depth='32';fo.file_slots.clear()
for passname,filename in [('Image','beauty'),('Denoising Albedo','albedo'),('Denoising Normal','normal')]:
 if passname not in rl.outputs:raise RuntimeError('missing render output '+passname)
 slot=fo.file_slots.new(filename+'-');nt.links.new(rl.outputs[passname],fo.inputs[-1])
for i in range(start,start+N):
 s.frame_set(i+1);pose(i/fps);s.render.filepath=str(out/f'genesis-{i:04d}.png');bpy.ops.render.render(write_still=True)
 (out/'gaze_geometry.json').write_text(json.dumps({'eyes':eye_geometry,'gaze':gaze_errors,'head_graft':head_receipt,'wardrobe':wardrobe_receipt},indent=2))

print('COMPLETE',N,flush=True)
