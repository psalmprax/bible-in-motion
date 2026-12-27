"""Experimental CC0 Blender Studio head graft, preserving the source topology.
Barycentric retarget of rig weights/skin UVs; exact-eye alignment, not face reconstruction.
"""
import sys,math,pathlib,json
import bpy,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree

def similarity_eye_alignment(src_l,src_r,dst_l,dst_r):
 sa=np.asarray(src_l,np.float64);sb=np.asarray(src_r,np.float64);da=np.asarray(dst_l,np.float64);db=np.asarray(dst_r,np.float64);ds=da-db;ss=sa-sb
 scale=np.linalg.norm(ds)/np.linalg.norm(ss);rot=Vector(ss).rotation_difference(Vector(ds)).to_matrix();A=np.asarray(rot)*scale;t=(da+db)/2-A@((sa+sb)/2);return A,t

def map_surface(source_mesh,query):
 source_mesh.calc_loop_triangles();V=np.array([v.co[:] for v in source_mesh.vertices],np.float64);tri=np.array([tuple(t.vertices) for t in source_mesh.loop_triangles]);loops=np.array([tuple(t.loops) for t in source_mesh.loop_triangles]);tree=BVHTree.FromPolygons([Vector(x) for x in V],[tuple(x) for x in tri],all_triangles=True);weights=[];indices=[];dist=[]
 for pt in query:
  q,n,i,d=tree.find_nearest(Vector(pt));a,b,c=V[tri[i]];v0=b-a;v1=c-a;v2=np.array(q)-a;x=v0@v0;y=v0@v1;z=v1@v1;den=x*z-y*y
  if den<1e-22:raise ValueError('degenerate source surface')
  u=(z*(v2@v0)-y*(v2@v1))/den;v=(x*(v2@v1)-y*(v2@v0))/den;w=np.clip([1-u-v,u,v],0,1);w/=w.sum();weights.append(w);indices.append(i);dist.append(d)
 indices=np.array(indices);return tri[indices],loops[indices],np.array(weights,np.float32),np.array(dist,np.float32)

def graft(a,source,kind='animation'):
    import actor,hq
    B=a.O['body'];old=B.data;oldmat=old.materials[0]
    base=f'GEO-head_{kind}_realistic'+('.001' if pathlib.Path(source).name=='male-head-source.blend' else '');names=[base,base+'.sclera.L',base+'.sclera.R',base+'.iris.L',base+'.iris.R']
    with bpy.data.libraries.load(str(source),link=False) as(src,dst):assert all(x in src.objects for x in names);dst.objects=names
    head,left,right,iris_l,iris_r=dst.objects
    for o in dst.objects:bpy.context.scene.collection.objects.link(o);o.hide_viewport=False;o.hide_render=False
    bpy.context.view_layer.update();A,t=similarity_eye_alignment(left.matrix_world.translation,right.matrix_world.translation,a.eyes['L'],a.eyes['R'])
    src_eyes=[np.array(left.matrix_world.translation),np.array(right.matrix_world.translation)];dst_eyes=[np.array(a.eyes['L']),np.array(a.eyes['R'])];eye_error=max(float(np.linalg.norm(A@x+t-y)) for x,y in zip(src_eyes,dst_eyes));DG=bpy.context.evaluated_depsgraph_get();ev=head.evaluated_get(DG);mesh=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=DG);M=np.array(ev.matrix_world);V=np.array([v.co[:] for v in mesh.vertices]);world=V@M[:3,:3].T+M[:3,3];Q=world@A.T+t
    # Original adult identity study, restrained anatomy adjustments kept away from eyelids.
    P=Q-np.asarray(a.head);x,y,z=P.T;front=np.clip((-y+.006)/.035,0,1);protect=1-np.exp(-((np.abs(x)-.029)/.017)**2-(z/.016)**2);jaw=.075*np.exp(-((z+.091)/.032)**2)*protect;Q[:,0]+=x*jaw;Q[:,1]-=.0020*np.exp(-((z-.024)/.014)**2)*np.exp(-((np.abs(x)-.026)/.021)**2)*front*protect;Q[:,1]-=.0016*np.exp(-((z+.096)/.016)**2)*np.exp(-(x/.022)**2)*front;Q[:,0]+=.0006*np.exp(-((z+.063)/.016)**2)*front
    # Preserve source topology and evaluated anatomical detail. No shrinkwrap back to MakeHuman.
    mesh.vertices.foreach_set('co',Q.astype(np.float32).ravel());mesh.update();mesh.calc_loop_triangles();o=bpy.data.objects.new('R8 professional anatomical head',mesh);bpy.context.scene.collection.objects.link(o)
    tri,loops,w,dist=map_surface(old,Q)
    # Transfer original photo UVs, per-vertex facial masks, and deform weights using a consistent nearest triangle.
    oldph=np.array([u.uv[:] for u in old.uv_layers['ph'].data]);uv=np.einsum('ij,ijk->ik',w,oldph[loops]);uvlayer=mesh.uv_layers.new(name='ph');uvlayer.data.foreach_set('uv',uv[np.array([l.vertex_index for l in mesh.loops])].astype(np.float32).ravel())
    for name in ['blush','lips','lid','beardsh']:
     at=old.attributes.get(name)
     if at:
      v=np.array([x.value for x in at.data]);val=np.einsum('ij,ij->i',w,v[tri]);dest=mesh.attributes.get(name) or mesh.attributes.new(name,'FLOAT','POINT');dest.data.foreach_set('value',val.astype(np.float32))
    baseweights=np.zeros((len(old.vertices),len(B.vertex_groups)),np.float32)
    for v in old.vertices:
     for g in v.groups:baseweights[v.index,g.group]=g.weight
    rw=np.einsum('ij,ijk->ik',w,baseweights[tri]);total=rw.sum(1);names=[x.name for x in B.vertex_groups]
    # Only rig deform groups are admitted; fall back to head for unmapped vertices.
    for j,name in enumerate(names):
     if name not in a.r.pose.bones:rw[:,j]=0
    total=rw.sum(1);rw[total<1e-6,names.index('head')]=1.;rw/=rw.sum(1,keepdims=True)
    # Preserve head shape, with existing neck and facial weights as first-order binding only.
    for j,name in enumerate(names):
     valid=np.flatnonzero(rw[:,j]>.0001)
     if len(valid):
      group=o.vertex_groups.new(name=name)
      for i in valid:group.add([int(i)],float(rw[i,j]),'REPLACE')
    arm=o.modifiers.new('R8 retargeted body armature','ARMATURE');arm.object=a.r;arm.use_deform_preserve_volume=True;o.parent=a.root;o.matrix_world=Matrix.Identity(4)
    # Reject transferred face-paint masks: the source anatomy is deliberately different.
    P=Q-np.asarray(a.head);ax=np.abs(P[:,0]);front=P[:,1]<-.006
    # Restrained geometry-aligned regional skin variation; no reusing the wrong UV texture.
    masks={'lips': .42*np.exp(-(ax/.023)**4-((P[:,2]+.061)/.0075)**2)*front,'blush':.31*np.exp(-((ax-.040)/.021)**2-((P[:,2]+.027)/.027)**2)*front,'lid':.16*np.exp(-((ax-.029)/.020)**2-((P[:,2]-.002)/.012)**2)*front,'beardsh':np.zeros(len(Q))}
    for key,val in masks.items():
     attr=mesh.attributes.get(key) or mesh.attributes.new(key,'FLOAT','POINT');attr.data.foreach_set('value',val.astype(np.float32))
    skin=hq.skin2((.32,.19,.12),.30,0);p=actor._pr2(skin);p.inputs['Subsurface Weight'].default_value=.18;p.inputs['Subsurface Radius'].default_value=(.006,.0028,.0015);p.inputs['Specular IOR Level'].default_value=.28
    # Generic stochastic microtexture derived from source statistics, not recognizable face samples.
    from stat_skin_material import add_statistical_skin
    add_statistical_skin(skin,scale=45.,height=.000055,albedo_range=(.94,1.05),roughness_range=(.44,.58),strength=.32)
    mesh.materials.clear();mesh.materials.append(skin);mesh.polygons.foreach_set('use_smooth',[True]*len(mesh.polygons));mesh.update();B.hide_render=True
    # Original professionally fitted separate irises and sclerae; maintain measured interocular alignment.
    eye_native={}
    for side,src_s,src_i,center in [('L',left,iris_l,dst_eyes[0]),('R',right,iris_r,dst_eyes[1])]:
     a.O['eye'+side].hide_render=True
     eye_native[side]=[]
     for source_o,is_iris in [(src_s,False),(src_i,True)]:
      v=source_o.data.copy();coords=np.array([x.co[:] for x in v.vertices]);W=np.array(source_o.matrix_world);world=coords@W[:3,:3].T+W[:3,3];mapped=world@A.T+t;v.vertices.foreach_set('co',mapped.astype(np.float32).ravel());v.update();g=bpy.data.objects.new('R8 native '+('iris' if is_iris else 'sclera')+'.'+side,v);bpy.context.scene.collection.objects.link(g);g.parent=a.root;g.matrix_world=Matrix.Identity(4);vg=g.vertex_groups.new(name='eye.'+side);vg.add(list(range(len(v.vertices))),1.,'REPLACE');md=g.modifiers.new('R8 native eye motion','ARMATURE');md.object=a.r
      em=bpy.data.materials.new('Native '+('iris' if is_iris else 'sclera'));em.use_nodes=True;nt=em.node_tree;n=nt.nodes;l=nt.links;p=n.get('Principled BSDF');p.inputs['Roughness'].default_value=.30;p.inputs['Specular IOR Level'].default_value=.26;p.inputs['Coat Weight'].default_value=.20;p.inputs['Coat Roughness'].default_value=.095
      if is_iris:
       rho=np.linalg.norm(coords[:,[0,2]],axis=1);rho/=max(rho.max(),1e-8);attr=v.attributes.new('iris_radius_R8','FLOAT','POINT');attr.data.foreach_set('value',rho.astype(np.float32));at=n.new('ShaderNodeAttribute');at.attribute_name='iris_radius_R8';r=n.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=0;E[0].color=(.002,.0015,.001,1);E[1].position=1;E[1].color=(.007,.004,.002,1)
       for u,c in [(.37,(.002,.0015,.001)),(.43,(.035,.011,.003)),(.57,(.075,.029,.008)),(.76,(.045,.017,.005)),(.89,(.025,.009,.003))]:E.new(u).color=(*c,1)
       l.new(at.outputs['Fac'],r.inputs[0]);l.new(r.outputs['Color'],p.inputs['Base Color'])
      else:
       # The native inner iris sits behind the opaque scleral surface. Approximate the optical layer with a radial field on the actual outer eye surface, rather than a bulging prosthetic eye. Retain the source inner iris mesh for later cornea work.
       iris_coords=np.array([v.co[:] for v in src_i.data.vertices]);I=np.array(src_i.matrix_world);axis=(iris_coords@I[:3,:3].T+I[:3,3]).mean(0)@A.T+t-center;axis/=np.linalg.norm(axis);rel=mapped-center;axial=rel@axis;rho=np.linalg.norm(rel-axial[:,None]*axis,axis=1);rho/=max(.50*rho.max(),1e-8);rho=np.where(axial>0,np.minimum(rho,1.3),1.3);attr=v.attributes.new('outer_iris_radius_R8','FLOAT','POINT');attr.data.foreach_set('value',rho.astype(np.float32));at=n.new('ShaderNodeAttribute');at.attribute_name='outer_iris_radius_R8';r=n.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=0;E[0].color=(.0015,.001,.0008,1);E[1].position=1;E[1].color=(.36,.31,.27,1)
       for u,c in [(.31,(.002,.001,.0008)),(.38,(.035,.010,.003)),(.50,(.072,.026,.008)),(.76,(.041,.014,.004)),(.90,(.011,.006,.003)),(.97,(.011,.006,.003)),(.985,(.32,.27,.25))]:E.new(u).color=(*c,1)
       l.new(at.outputs['Fac'],r.inputs[0]);l.new(r.outputs['Color'],p.inputs['Base Color']);p.inputs['Subsurface Weight'].default_value=.055
       md=g.modifiers.new('Smooth native eye surface','SUBSURF');md.levels=2;md.render_levels=2
      v.materials.clear();v.materials.append(em);v.polygons.foreach_set('use_smooth',[True]*len(v.polygons));eye_native[side].append(g)
     mean=np.mean([v.co[:] for v in eye_native[side][1].data.vertices],0);bone=a.r.data.bones['eye.'+side];inv=bone.matrix_local.inverted();eye_native[side]+=[inv@Vector(center),inv@Vector(mean)]
    a.eye_native=eye_native;a.er=.012
    for src in dst.objects:bpy.data.objects.remove(src,do_unlink=True)
    # Use actual new scalp geometry for all newly generated strands.
    a.O['head_r8']=o;a.V=Q.astype(np.float32);a.n=len(Q);a.NN=np.array([v.normal[:] for v in mesh.vertices],np.float32);a.T=np.array([t.vertices[:] for t in mesh.loop_triangles],np.int32)
    a.r8_surface_map=(tri,w,dist);a.r8_original_mesh=old
    return o,{'source_kind':kind,'vertices':len(Q),'faces':len(mesh.polygons),'eye_scale':float(np.linalg.norm(A[:,0])),'eye_alignment_error_m':eye_error,'surface_map_p50_m':float(np.quantile(dist,.5)),'surface_map_p95_m':float(np.quantile(dist,.95)),'surface_map_max_m':float(dist.max()),'normalized_weight_sum_max_error':float(np.max(np.abs(rw.sum(1)-1))), 'native_sclera_vertices_each':546,'native_iris_vertices_each':400,'outer_eye_optics':'Radial iris approximation on source outer sclera; independent inner iris retained, not full cornea refraction','identity_morph':'Restrained original jaw, chin and brow shape adjustments; near eyelids protected','skin':'geometry-aligned procedural zones + CC-BY statistical microtexture; original UV mapping retained for diagnostics, not used as color','note':'Barycentric rig weight projection; graft tested as bust, not a fully validated facial rig.'}

def aim_native(a,target):
 target=Vector(target);R=a.r.matrix_world.to_quaternion();out={}
 for q in 'LR':
  pb=a.r.pose.bones['eye.'+q];_,_,c0,p0=a.eye_native[q]
  def current():
   W=a.r.matrix_world@pb.matrix;c=W@c0;return c,(W@p0-c).normalized()
  c,f=current();turn=math.degrees(f.angle((target-c).normalized()))
  for _ in range(3):
   c,f=current();d=(target-c).normalized();rot=(R.inverted()@f).rotation_difference(R.inverted()@d);h=pb.head.copy();pb.matrix=Matrix.Translation(h)@rot.to_matrix().to_4x4()@Matrix.Translation(-h)@pb.matrix;bpy.context.view_layer.update()
  c,f=current();out[q]={'error_deg':math.degrees(f.angle((target-c).normalized())),'turn_deg':turn}
 return out
