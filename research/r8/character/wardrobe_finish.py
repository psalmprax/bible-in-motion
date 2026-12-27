"""Physically small woven canvas height detail and a rigged collar hem.
Source material: Einar CC-BY generic canvas tile, not Einar's clothing design.
"""
import math,pathlib
import bpy,numpy as np,bmesh
from mathutils import Vector

def add_canvas_detail(material,path,scale=55.,height=.00024,strength=.38):
 n=material.node_tree.nodes;l=material.node_tree.links;p=next(c for c in n if c.type=='BSDF_PRINCIPLED');attr=n.new('ShaderNodeAttribute');attr.attribute_name='flat';mul=n.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(scale,scale,scale);l.new(attr.outputs['Vector'],mul.inputs[0]);tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(path),check_existing=True);tex.image.colorspace_settings.name='Non-Color';tex.extension='REPEAT';l.new(mul.outputs[0],tex.inputs[0]);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=height;l.new(tex.outputs['Color'],b.inputs['Height']);prev=p.inputs['Normal'].links[0].from_socket if p.inputs['Normal'].is_linked else None
 if prev:l.new(prev,b.inputs['Normal'])
 l.new(b.outputs[0],p.inputs['Normal']);return b

def collar_hem(robe,rig,material,radius=.0014):
    bm=bmesh.new();bm.from_mesh(robe.data);bm.verts.ensure_lookup_table();adj={}
    for e in bm.edges:
     if e.is_boundary:
      a,b=[v.index for v in e.verts];adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
    comps=[];seen=set()
    for i in adj:
     if i in seen:continue
     stack=[i];group=[];seen.add(i)
     while stack:
      j=stack.pop();group.append(j)
      for k in adj[j]:
       if k not in seen:seen.add(k);stack.append(k)
     comps.append(group)
    bm.free();P=np.array([v.co[:] for v in robe.data.vertices]);eligible=[x for x in comps if len(x)>10 and abs(P[x,0].mean())<.12 and P[x,2].mean()>1.35 and all(len(adj[i])==2 for i in x)]
    if not eligible:return None,{'status':'NO_CLOSED_NECKLINE','components':[(len(x),P[x].mean(0).tolist()) for x in comps]}
    part=max(eligible,key=lambda v:P[v,2].mean());i=min(part);order=[i];prev=None
    while True:
     k=next(x for x in adj[i] if x!=prev)
     if k==order[0]:break
     if k in order:raise ValueError('self-crossing neckline graph')
     order.append(k);prev,i=i,k
    if len(order)!=len(part):raise ValueError('incomplete collar loop')
    verts=[];faces=[];rings=8
    for n,i in enumerate(order):
     center=Vector(P[i]);tangent=Vector(P[order[(n+1)%len(order)]]-P[order[n-1]]).normalized();normal=Vector(robe.data.vertices[i].normal);u=normal-tangent*normal.dot(tangent)
     if u.length<1e-5:u=tangent.cross(Vector((0,0,1)))
     u.normalize();v=tangent.cross(u).normalized()
     for j in range(rings):theta=j*2*math.pi/rings;verts.append(tuple(center+radius*(u*math.cos(theta)+v*math.sin(theta))))
    for n in range(len(order)):
     for j in range(rings):faces.append((n*rings+j,n*rings+(j+1)%rings,((n+1)%len(order))*rings+(j+1)%rings,((n+1)%len(order))*rings+j))
    mesh=bpy.data.meshes.new('Stitched collar edge');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(material);mesh.polygons.foreach_set('use_smooth',[True]*len(faces));o=bpy.data.objects.new('R8 neckline hem',mesh);bpy.context.scene.collection.objects.link(o);o.parent=robe.parent;o.matrix_world=robe.matrix_world.copy()
    groups={}
    for n,i in enumerate(order):
     for g in robe.data.vertices[i].groups:
      name=robe.vertex_groups[g.group].name
      if name not in rig.pose.bones:continue
      if name not in groups:groups[name]=o.vertex_groups.new(name=name)
      groups[name].add(list(range(n*rings,(n+1)*rings)),g.weight,'REPLACE')
    arm=o.modifiers.new('R8 hem follows original robe','ARMATURE');arm.object=rig;arm.use_deform_preserve_volume=True
    return o,{'status':'PASS','source_boundary_vertices':len(order),'tube_vertices':len(verts),'tube_faces':len(faces),'radius_m':radius,'mean_neckline_z_m':float(P[order,2].mean()),'groups':len(groups)}
