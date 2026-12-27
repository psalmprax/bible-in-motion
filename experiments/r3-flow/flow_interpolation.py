"""Experimental, silent actor frame retiming. No production admission.
Leave out real middle frames and compare interpolation against them.
Requires numpy, Pillow, opencv-python-headless. No model or source downloads.
"""
import argparse,json, pathlib, time
from PIL import Image,ImageDraw
import numpy as np, cv2
def premul(rgba):
 a=np.asarray(rgba,dtype=np.float32)/255
 a[:,:,:3]*=a[:,:,3:4]
 return a
def rgba(p):
 p=p.copy();p[:,:,:3]=np.divide(p[:,:,:3],p[:,:,3:4],out=np.zeros_like(p[:,:,:3]),where=p[:,:,3:4]>1e-5)
 return Image.fromarray(np.uint8(np.clip(p,0,1)*255+.5),'RGBA')
def estimate(a,b):
 h,w=a.shape[:2]; scale=min(1.,320/h)
 def gray(x):
  # Alpha contributes to silhouette motion instead of treating transparent
  # pixels as unrelated image content.
  g=.25*x[:,:,3]+.75*(x[:,:,:3]@np.array([.2126,.7152,.0722],dtype=np.float32))
  return cv2.resize(np.uint8(np.clip(g,0,1)*255),(max(8,int(w*scale)),max(8,int(h*scale))),interpolation=cv2.INTER_AREA)
 f=cv2.calcOpticalFlowFarneback(gray(a),gray(b),None,.5,4,17,4,7,1.5,0)
 fh,fw=f.shape[:2];f=cv2.resize(f,(w,h),interpolation=cv2.INTER_LINEAR);f[:,:,0]*=w/fw;f[:,:,1]*=h/fh
 return f
def warp_mid(a,b,t=.5):
 h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));f=estimate(a,b);r=estimate(b,a)
 def warp(im,flow,other,s):
  sx=X.copy();sy=Y.copy()
  for _ in range(3):
   v=cv2.remap(flow,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);sx=X-s*v[:,:,0];sy=Y-s*v[:,:,1]
  v=cv2.remap(flow,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  v2=cv2.remap(other,sx+v[:,:,0],sy+v[:,:,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  error=np.linalg.norm(v+v2,axis=2);confidence=np.exp(-error**2/(2*(2.+np.linalg.norm(v,axis=2)*.2)**2))
  p=cv2.remap(im,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  # Use a conservative confidence blend back to ordinary premultiplied
  # interpolation in occlusion/disagreement regions.
  return p,confidence
 x,c=warp(a,f,r,t);y,d=warp(b,r,f,1-t)
 wf=(1-t)*c;wr=t*d;mass=wf+wr
 q=(x*wf[:,:,None]+y*wr[:,:,None])/np.maximum(mass[:,:,None],1e-6)
 base=(1-t)*a+t*b
 confidence=np.minimum(c,d)
 return confidence[:,:,None]*q+(1-confidence[:,:,None])*base
def metrics(pred,truth,region):
 delta=np.abs(pred-truth)
 return {'mae':float(delta[region].mean()),'alpha_mae':float(delta[:,:,3][region].mean())}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root',required=True);ap.add_argument('--output',required=True);a=ap.parse_args();root=pathlib.Path(a.root)/'real-view';out=pathlib.Path(a.output);out.mkdir(parents=True,exist_ok=True)
 j=json.loads((root/'moments.json').read_text());actors=['adam','manger','sayisaiah','elijahpray','abembrace','noahpray','ruthvow','upperroom','davidrun','cainstrike']
 rec=[];panels=[];cv2.setNumThreads(1)
 for actor in actors:
  h=j['hd'][actor];fi=h[13];atlas=Image.open(root/'art'/f'h_{actor}.webp').convert('RGBA');w=atlas.width//fi['c'];z=h[9]
  def frame(k):
   x=k%fi['c']*w;y=k//fi['c']*z;im=atlas.crop((x,y,x+w,y+z));im.thumbnail((512,512));return premul(im)
  for mid in sorted(set(np.linspace(1,fi['n']-2,min(fi['n']-2,7),dtype=int))):
   x,truth,y=map(frame,[mid-1,mid,mid+1]);base=(x+y)/2;t=time.perf_counter();candidate=warp_mid(x,y);elapsed=time.perf_counter()-t
   mask=np.maximum.reduce([x[:,:,3],y[:,:,3],truth[:,:,3]])>.03
   m0=metrics(base,truth,mask);m1=metrics(candidate,truth,mask);rec.append({'actor':actor,'heldout_frame':int(mid),'hard_cut':bool(fi.get('x')),'base':m0,'flow':m1,'seconds':elapsed})
   if mid==int(np.linspace(1,fi['n']-2,min(fi['n']-2,7),dtype=int)[min(fi['n']-2,7)//2]):panels.append((actor,[rgba(base),rgba(candidate),rgba(truth)]))
  atlas.close()
  print(actor,len(rec),flush=True)
 total=[r for r in rec if not r['hard_cut']]
 summary={'records':rec,'eligible_cases':len(total),'flow_wins':sum(r['flow']['mae']<r['base']['mae'] for r in total),'baseline_mean_mae':float(np.mean([r['base']['mae']for r in total])),'flow_mean_mae':float(np.mean([r['flow']['mae']for r in total])),'baseline_mean_alpha_mae':float(np.mean([r['base']['alpha_mae']for r in total])),'flow_mean_alpha_mae':float(np.mean([r['flow']['alpha_mae']for r in total])),'hard_cut_controls':len(rec)-len(total)}
 (out/'results.json').write_text(json.dumps(summary,indent=2));w=140;h=200;c=Image.new('RGB',(3*w, len(panels)*(h+18)), '#332b28');d=ImageDraw.Draw(c)
 for i,(name,ims) in enumerate(panels):
  for k,im in enumerate(ims):
   im.thumbnail((w-4,h));c.paste(im,(k*w+(w-im.width)//2,i*(h+18)),im)
  d.text((4,i*(h+18)+h),f'{name}: blend / flow / actual',fill='white')
 c.save(out/'contact-sheet.jpg')
 print(json.dumps({k:v for k,v in summary.items()if k!='records'},indent=2))
if __name__=='__main__':main()
