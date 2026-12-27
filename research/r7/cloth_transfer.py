"""Transfer measured proxy secondary motion to the authored high-res garment.
Rest-space nearest-triangle interpolation transfers only simulation-minus-control
motion on top of the original armature deformation, not a second skeletal pose.
"""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def bind(high, low, triangles, max_distance=.05):
    high=np.asarray(high,dtype=np.float64);low=np.asarray(low,dtype=np.float64);triangles=np.asarray(triangles,dtype=np.int32)
    tree=BVHTree.FromPolygons([Vector(x) for x in low],[tuple(t) for t in triangles],all_triangles=True);indices=[];weights=[];dist=[]
    for p in high:
        q,n,i,d=tree.find_nearest(Vector(p))
        if q is None or d>max_distance:raise ValueError(f'proxy is too far from garment: {d}')
        tri=triangles[i];a,b,c=low[tri];v0=b-a;v1=c-a;v2=np.array(q)-a;x=v0@v0;y=v0@v1;z=v1@v1;den=x*z-y*y
        if den<1e-20:raise ValueError('degenerate transfer triangle')
        v=(z*(v2@v0)-y*(v2@v1))/den;w=(x*(v2@v1)-y*(v2@v0))/den;W=np.clip([1-v-w,v,w],0,1);W/=W.sum();indices.append(tri);weights.append(W);dist.append(d)
    return np.array(indices,np.int32),np.array(weights,np.float32),np.array(dist,np.float32)

def secondary_motion(high_fk,proxy_sim,proxy_fk,indices,weights):
    delta=(proxy_sim-proxy_fk)[indices];return np.asarray(high_fk)+np.einsum('ij,ijk->ik',weights,delta)

def clearance_repair(positions, tree, free, adjacency, trigger=-.004, clearance=.001, max_step=.015, iterations=3):
    """Repair small high-res transfer penetrations against current body BVH.
    Enforce a local displacement cap and spread each correction to free neighbors;
    reject the render later if independent penetration/strain checks still fail.
    """
    a=np.asarray(positions,dtype=np.float64).copy();allowed=set(int(i) for i in free);corrected=set();peak=0.
    for _ in range(iterations):
        updates={}
        for i in free:
            q,n,_,d=tree.find_nearest(Vector(a[i]));signed=(Vector(a[i])-q).dot(n) if q is not None else 0.
            if signed>=trigger or sum(interior_votes(a[i],tree))<2:continue
            v=np.array(q+n*clearance)-a[i];length=np.linalg.norm(v)
            if length>max_step:continue
            corrected.add(int(i));peak=max(peak,float(length));updates.setdefault(int(i),[]).append(v)
            for k in adjacency[i]:
                if k in allowed:updates.setdefault(k,[]).append(.4*v)
        if not updates:break
        for i,values in updates.items():
            v=max(values,key=lambda x:np.linalg.norm(x));a[i]+=v
    return a,{'directly_repaired_vertices':len(corrected),'max_previous_iteration_correction_m':peak,'max_total_displacement_m':float(np.linalg.norm(a-positions,axis=1).max())}

def interior_votes(point, tree):
    """Independent ray-parity check of a suspicious nearest-surface sign.
    Oblique rays avoid axis-aligned edge degeneracy. Three votes are retained;
    not a proof for non-watertight meshes or grazing intersections.
    """
    directions=[Vector((1,.317,.113)).normalized(),Vector((-.211,1,.173)).normalized(),Vector((.183,-.277,-1)).normalized()]
    result=[]
    for direction in directions:
        start=Vector(point);hits=0
        for _ in range(128):
            q,n,_,d=tree.ray_cast(start,direction,10.)
            if q is None:break
            hits+=1;start=q+direction*1e-5
        else:raise ValueError('ray parity did not converge')
        result.append(bool(hits%2))
    return result
