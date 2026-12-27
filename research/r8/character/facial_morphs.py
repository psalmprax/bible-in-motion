"""Experimental localized expression transfer to a distinct CC0 head.
Transfers only licensed shape deltas using the rest-space barycentric mapping.
This is not a full production facial rig or lip sync.
"""
import numpy as np
import bpy

def build_morphs(head,old_mesh,tri,weights,distance,eye_mid,load_delta):
    old_ids=np.array([v.value for v in old_mesh.attributes['bi'].data],np.int32);lookup={int(x):i for i,x in enumerate(old_ids)};P=np.array([v.co[:] for v in head.data.vertices],np.float64);rel=P-np.asarray(eye_mid);edges=np.array([e.vertices[:] for e in head.data.edges]);den=np.linalg.norm(P[edges[:,0]]-P[edges[:,1]],axis=1);valid=den>1e-5
    basis=head.shape_key_add(name='Basis',from_mix=False);basis.interpolation='KEY_LINEAR';receipts={}
    specs={
      'BrowRaise':(['eyebrows-left-up','eyebrows-right-up','eyebrows-left-inner-up','eyebrows-right-inner-up'],lambda p:(p[:,2]>.003)&(p[:,2]<.055)&(p[:,1]<0)&(np.abs(p[:,0])<.075)),
      'SoftLidSlit':(['eye-left-slit','eye-right-slit'],lambda p:(np.abs(p[:,2])<.021)&(p[:,1]<.005)&(np.abs(np.abs(p[:,0])-.03)<.022)),
      'GentleSmile':(['mouth-corner-puller'],lambda p:(p[:,2]<-.037)&(p[:,2]>-.09)&(p[:,1]<0)&(np.abs(p[:,0])<.040)),
      'SmallMouthOpen':(['mouth-open'],lambda p:(p[:,2]<-.043)&(p[:,2]>-.105)&(p[:,1]<.008)&(np.abs(p[:,0])<.043)),
    }
    for key,(names,mask) in specs.items():
        delta=np.zeros((len(old_ids),3),np.float64)
        for name in names:
            ids,X=load_delta(name)
            for i,v in zip(ids,X):
                j=lookup.get(int(i))
                if j is not None:delta[j]+=v
        d=np.einsum('ij,ijk->ik',weights,delta[tri]);local=mask(rel);gate=np.clip((.012-distance)/.008,0,1)*local;d*=gate[:,None];length=np.linalg.norm(d,axis=1);d*=np.minimum(1,.004/np.maximum(length,1e-9))[:,None];
        # Reject or attenuate excessively concentrated changes in the target mesh, rather than tearing surface geometry.
        ratio=lambda q:np.linalg.norm(q[edges[:,0]]-q[edges[:,1]],axis=1)[valid]/den[valid]
        amplitude=1.
        for _ in range(8):
         q=P+d*amplitude;r=ratio(q)
         if float(np.quantile(r,.99))<=1.10 and float(r.max())<=1.50 and float(r.min())>=.55:break
         amplitude*=.65
        q=P+d*amplitude;r=ratio(q);change=np.linalg.norm(q-P,axis=1);status='PASS' if change.max()>.0001 and amplitude>=.08 and np.quantile(r,.99)<=1.10 and r.max()<=1.50 and r.min()>=.55 else 'REJECT'
        if status=='PASS':
         shape=head.shape_key_add(name=key,from_mix=False);shape.data.foreach_set('co',q.astype(np.float32).ravel());shape.slider_min=0;shape.slider_max=1;shape.value=0
        receipts[key]={'status':status,'source_targets':names,'affected_vertices':int(np.sum(change>1e-5)),'nonlocal_vertices_changed':int(np.sum((change>1e-8)&~local)),'max_displacement_m':float(change.max()),'applied_amplitude':amplitude,'max_edge_ratio':float(r.max()),'min_edge_ratio':float(r.min()),'p99_edge_ratio':float(np.quantile(r,.99))}
    return receipts
