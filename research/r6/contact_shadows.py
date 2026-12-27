"""Derive conservative ground-support intervals from original film atlas alpha.
Not pose estimation: the ground-plane crossing is known from authored actor bounds.
A null row means insufficient evidence; runtime retains the old shadow in that case.
"""
import argparse, collections, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image

def intervals(alpha, b, t):
    H,W=alpha.shape
    if not b<=0<=t or t-b<.1: return None
    lo=max(0,int((t-.028)/(t-b)*H)); hi=min(H,int((t+.025)/(t-b)*H)+1)
    if hi-lo<3:return None
    band=(alpha[lo:hi,:]>=100).mean(axis=0)
    valid=band>=.17
    edges=np.flatnonzero(np.diff(np.r_[False,valid,False]))
    runs=[]
    for a,z in zip(edges[::2],edges[1::2]):
        if z-a<max(2,W*.007):continue
        if runs and a-runs[-1][1]<W*.009: runs[-1][1]=int(z)
        else:runs.append([int(a),int(z)])
    if not runs or len(runs)>8 or sum(z-a for a,z in runs)>W*.8:return None
    return [[round((a+z)/2/W,5),round((z-a)/W,5)] for a,z in runs]

def generate(root):
    mp=root/'real-view/moments.json'; m=json.loads(mp.read_text());out={};hashes={};counts=collections.Counter();
    for name,h in m['hd'].items():
        fi=h[13] if len(h)>13 else None
        if h[4] or h[6]>0 or not fi or not fi.get('b'):continue
        p=root/'real-view/art'/f'h_{name}.webp'; im=Image.open(p).convert('RGBA'); a=np.asarray(im.getchannel('A')); w=im.width//fi['c']; H=h[9]
        if im.width%fi['c']:raise ValueError(name)
        frames=[intervals(a[(i//fi['c'])*H:(i//fi['c']+1)*H,(i%fi['c'])*w:(i%fi['c']+1)*w],h[6],h[8]) for i in range(fi['n'])]
        if not any(frames):continue
        out[name]=frames; hashes[name]=hashlib.sha256(p.read_bytes()).hexdigest();counts['frames']+=len(frames);counts['supported_frames']+=sum(x is not None for x in frames)
    counts['actors']=len(out); counts['eligible_scenes']=sum(x[4] in out for x in m['shots']);return out,dict(counts),hashes

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--install-metadata',action='store_true');a=p.parse_args();d,c,h=generate(a.root);a.out.write_text(json.dumps({'schema':1,'contacts':d,'counts':c,'atlas_sha256':h},indent=2)+'\n');print(c)
    if a.install_metadata:
        pth=a.root/'real-view/moments.json';m=json.loads(pth.read_text());m['groundSupport']=d;pth.write_text(json.dumps(m,separators=(',',':'),ensure_ascii=False))
