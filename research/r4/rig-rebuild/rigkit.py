from hum import *
import numpy as np
from mathutils.kdtree import KDTree
def cls(n,m):
    """what each part of a figure hangs on: one bone, or the body under it"""
    b=n.split('.')[0];mm=m.split('.')[0] if m else ''
    if b in('hair','crown','crest','helm','beard','cap','gb','band','p','cr') or b.startswith('tur'):return 'head'
    if b in('rod','tip','sl','st','gp','cg','bl','staff','crook','orb'):return 'wrist.R'
    if b in('shield','boss','rim'):return 'wrist.L'
    if b in('belt','pouch'):return 'spine05'
    if b in('wool','leg','ear','ear2') or mm in('face','fleece'):return 'spine01'
    return None
def short(g):
    s='.L' if g.endswith('.L') else '.R' if g.endswith('.R') else ''
    if any(k in g for k in('finger','metacarpal','wrist')):return 'wrist'+s
    if any(k in g for k in('toe','foot')):return 'foot'+s
    if any(k in g for k in('jaw','eye','oris','tongue','levator','risorius','temporalis','orbicularis','special','head')):return 'head'
    return g
def rig(X,o,r,name,yaw):
    apply(o)
    for q in X:
        if q is not o:apply(q)
    sel(r);bpy.ops.object.mode_set(mode='POSE');bpy.ops.pose.select_all(action='SELECT');bpy.ops.pose.armature_apply(selected=False);bpy.ops.object.mode_set(mode='OBJECT')
    names=[g.name for g in o.vertex_groups];S=sorted({short(n) for n in names});ix={s:i for i,s in enumerate(S)};W=np.zeros((len(o.data.vertices),len(S)))
    for v in o.data.vertices:
        for g in v.groups:W[v.index,ix[short(names[g.group])]]+=g.weight
    W/=np.maximum(W.sum(1,keepdims=True),1e-6);kd=KDTree(len(o.data.vertices))
    for v in o.data.vertices:kd.insert(o.matrix_world@v.co,v.index)
    kd.balance()
    for q in X:
        if q.type!='MESH' or q is o:continue
        q.vertex_groups.clear();one=cls(q.name,q.data.materials[0].name if q.data.materials else '');n=len(q.data.vertices)
        if one:q.vertex_groups.new(name=one).add(range(n),1,'REPLACE')
        else:
            A=np.zeros((n,len(S)))
            for v in q.data.vertices:
                for _,i,d in kd.find_n(q.matrix_world@v.co,6):A[v.index]+=W[i]/(d+.004)
            A/=A.sum(1,keepdims=True)
            # below the hips cloth hangs from both legs, so its weights are spread wide; above, they stay close to the body
            E=np.array([e.vertices[:] for e in q.data.edges]);z=np.array([(q.matrix_world@v.co).z for v in q.data.vertices]);cloth=q.name.split('.')[0] in('robe','sheet','eph');deg=np.bincount(E.ravel(),minlength=n)[:,None].clip(1)
            hip=(r.matrix_world@r.data.bones['upperleg01.L'].head_local).z;lo=np.clip((hip+.02-z)/.15,0,1)[:,None]
            import scipy.sparse as sp
            use=np.where(A.max(0)>1e-4)[0];Z=A[:,use].astype(np.float32);D_=sp.coo_matrix((np.ones(2*len(E),np.float32),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr();D_=sp.diags(1/deg[:,0].astype(np.float32))@D_;lo=lo.astype(np.float32)
            for k in range(140 if cloth else 6):
                w=.9*lo+(.6*(1-lo) if k<14 else 0) if cloth else .5;Z=Z*(1-w)+(D_@Z)*w
            A[:]=0;A[:,use]=Z
            A/=A.sum(1,keepdims=True)
            for s in S:
                c=A[:,ix[s]];J=np.where(c>.004)[0]
                if len(J):
                    vg=q.vertex_groups.new(name=s)
                    cc=np.round(c[J],2)
                    for u in np.unique(cc):
                        if u>0:vg.add(J[cc==u].tolist(),float(u),'REPLACE')
    for q in list(bpy.data.objects):
        if q not in X and q is not r:bpy.data.objects.remove(q)
    for q in X:
        if q.type=='MESH':m=q.modifiers.new('a','ARMATURE');m.object=r;m.show_viewport=False
    bpy.context.scene['yaw']=yaw;bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b3d/rigs/%s.blend'%name);import os;os._exit(0)
