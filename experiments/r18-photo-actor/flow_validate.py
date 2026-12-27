import os
os.environ['OMP_NUM_THREADS']='2'
import cv2 as cv
import numpy as np
from PIL import Image
import json
from pathlib import Path
P=Path(__file__).parent
R=P/'apk/assets/web'
def load():
    h=json.load(open(R/'moments.json'))['hd']['sayyoung']
    fi=h[13]; source=np.asarray(Image.open(R/'art/h_sayyoung.webp').convert('RGBA')); w=source.shape[1]//fi['c']; hh=h[9]
    frames=np.stack([source[(i//fi['c'])*hh:(i//fi['c']+1)*hh,(i%fi['c'])*w:(i%fi['c']+1)*w] for i in range(fi['n'])])
    return source,frames,fi
def gray(f):
    a=f[:,:,3:4]/255.
    bg=np.array([35,55,72])
    rgb=np.round(f[:,:,:3]*a+bg*(1-a)).astype(np.uint8)
    return cv.cvtColor(rgb,cv.COLOR_RGB2GRAY)
def grid(h,w):
    return np.dstack(np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)))
def warp(f,m):return cv.remap(f,m,None,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
def flowmaps(frames):
    cv.setNumThreads(3)
    gs=[gray(f) for f in frames]
    dis=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
    ref=11; coords=grid(*gs[ref].shape)
    maps=[]; report=[]
    for i,f in enumerate(frames):
        b=dis.calc(gs[i],gs[ref],None) if i!=ref else np.zeros_like(coords)
        fac=coords+b; maps.append(fac)
        wr=warp(frames[ref],fac)
        a=f[:,:,3]>127
        ma=wr[:,:,3]>127; sa=frames[ref,:,:,3]>127
        aa=(f[:,:,3]/255.)[:,:,None]; wa=wr[:,:,3:4]/255.; ra=frames[ref,:,:,3:4]/255.
        # premultiplied RGBA error includes silhouette and color
        targ=f[:,:,:3]*aa
        e0=np.abs(targ-frames[ref,:,:,:3]*ra).sum()/max(1,a.sum()*3)
        e1=np.abs(targ-wr[:,:,:3]*wa).sum()/max(1,a.sum()*3)
        report.append({'frame':i,'static_mae':float(e0),'warped_mae':float(e1),'static_iou':float((sa&a).sum()/(sa|a).sum()),'warp_iou':float((ma&a).sum()/(ma|a).sum())})
    return np.stack(maps),report
if __name__=='__main__':
    source,frames,fi=load();maps,report=flowmaps(frames);np.savez_compressed(P/'source-flow.npz',maps=maps)
    (P/'source-flow-report.json').write_text(json.dumps(report,indent=2))
    t=[r for r in report if r['frame']!=11];print('wins',sum(r['warped_mae']<r['static_mae'] for r in t),'means',np.mean([r['static_mae'] for r in t]), np.mean([r['warped_mae'] for r in t]), 'min iou',min(r['warp_iou'] for r in t))
