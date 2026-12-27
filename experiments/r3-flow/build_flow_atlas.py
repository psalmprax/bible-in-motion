"""Generate opt-in 2x frame-density atlases from admitted motion pilot.
Original frame pixels and dye masks are preserved losslessly; only midpoints
are synthesized. No mouth-enabled or intentional hard-cut clips are modified.
"""
import argparse,json,math,pathlib,shutil,time
import cv2,numpy as np
from PIL import Image
from flow_interpolation import estimate,premul,rgba
import hashlib

def mid(a,b,ma,mb):
 h,w=a.shape[:2];X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));f=estimate(a,b);r=estimate(b,a)
 def warp(im,mask,field,other):
  sx=X.copy();sy=Y.copy()
  for _ in range(3):
   v=cv2.remap(field,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);sx=X-.5*v[:,:,0];sy=Y-.5*v[:,:,1]
  v=cv2.remap(field,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);v2=cv2.remap(other,sx+v[:,:,0],sy+v[:,:,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  error=np.linalg.norm(v+v2,axis=2);c=np.exp(-error**2/(2*(2.+np.linalg.norm(v,axis=2)*.2)**2))
  p=cv2.remap(im,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  m=cv2.remap(mask,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  return p,m,c
 x,m,c=warp(a,ma,f,r);y,n,d=warp(b,mb,r,f);confidence=np.minimum(c,d)[:,:,None];mass=np.maximum((c+d)[:,:,None],1e-6)
 p=confidence*(x*c[:,:,None]+y*d[:,:,None])/mass+(1-confidence)*(a+b)/2
 # Warp dye coefficients using exactly the same motion and confidence.
 q=confidence*(m*c[:,:,None]+n*d[:,:,None])/mass+(1-confidence)*(ma+mb)/2
 return p,np.uint8(np.clip(q,0,255)+.5)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root',required=True);ap.add_argument('--output',required=True);a=ap.parse_args();root=pathlib.Path(a.root)/'real-view';out=pathlib.Path(a.output)/'real-view';(out/'art').mkdir(parents=True,exist_ok=True)
 j=json.loads((root/'moments.json').read_text());receipt=[];cv2.setNumThreads(1)
 for actor in ['adam','noahpray','manger']:
  h=j['hd'][actor];fi=h[13];N=fi['n'];C=fi['c'];z=h[9];asset=root/'art'/f'h_{actor}.webp';atlas=Image.open(asset).convert('RGBA');w=atlas.width//C
  if fi.get('x') or fi.get('mo') or h[2]=='L' or w%2 or z%2:raise ValueError('unsupported pilot clip')
  frames=[];masks=[]
  for k in range(N):
   x=k%C*w;y=k//C*z;frames.append(atlas.crop((x,y,x+w,y+z)))
   x=k%(2*C)*w//2;y=fi['my']+k//(2*C)*z//2;masks.append(atlas.crop((x,y,x+w//2,y+z//2)).convert('RGB'))
  total=N*2-1;rows=math.ceil(total/C);my=rows*z;maskrows=math.ceil(total/(2*C));H=my+maskrows*(z//2)
  if H>16383 or atlas.width>16383:raise ValueError('webp dimension cap')
  result=Image.new('RGBA',(atlas.width,H),(0,0,0,0))
  def put(k,im,m):
   result.paste(im,(k%C*w,k//C*z))
   result.paste(m,(k%(2*C)*w//2,my+k//(2*C)*z//2))
  for k in range(N):
   put(2*k,frames[k],masks[k])
   if k+1==N:continue
   pa,pb=premul(frames[k]),premul(frames[k+1]);ma,mb=[cv2.resize(np.asarray(m,dtype=np.float32),(w,z),interpolation=cv2.INTER_LINEAR)for m in masks[k:k+2]]
   im,m=mid(pa,pb,ma,mb);put(2*k+1,rgba(im),Image.fromarray(cv2.resize(m,(w//2,z//2),interpolation=cv2.INTER_AREA),'RGB'))
  dst=out/'art'/asset.name;result.save(dst,'WEBP',lossless=True,method=4,exact=True);check=Image.open(dst).convert('RGBA')
  for k in range(N):
   K=2*k;x=K%C*w;y=K//C*z;im=check.crop((x,y,x+w,y+z));orig=np.asarray(frames[k]);new=np.asarray(im)
   # Fully transparent RGB values are not visual data; all visible pixels and alpha must be exact.
   if not np.array_equal(orig[:,:,3],new[:,:,3]) or not np.array_equal(orig[orig[:,:,3]>0],new[orig[:,:,3]>0]):raise ValueError('source frame pixel changed')
   x=K%(2*C)*w//2;y=my+K//(2*C)*z//2
   if not np.array_equal(np.asarray(masks[k]),np.asarray(check.crop((x,y,x+w//2,y+z//2)).convert('RGB'))):raise ValueError('source dye mask changed')
  oldfps=fi['fps'];fi.update(n=total,r=rows,fps=oldfps*2,my=my);receipt.append({'actor':actor,'original_frames':N,'candidate_frames':total,'original_fps':oldfps,'candidate_fps':fi['fps'],'original_bytes':asset.stat().st_size,'candidate_bytes':dst.stat().st_size,'original_visible_pixels_and_dye_masks':'exact','sha256':hashlib.sha256(dst.read_bytes()).hexdigest()});print(receipt[-1],flush=True)
 (out/'moments.json').write_text(json.dumps(j,separators=(',',':'),ensure_ascii=False))
 (out.parent/'flow-atlas-receipt.json').write_text(json.dumps(receipt,indent=2))
if __name__=='__main__':main()
