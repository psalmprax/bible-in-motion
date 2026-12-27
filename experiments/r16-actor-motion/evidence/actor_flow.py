"""R16 batch extension of R13 original actor midpose gate. No source pixels overwritten."""
import json,sys,hashlib,math,pathlib,concurrent.futures,os,time
import cv2,numpy as np
from PIL import Image
BASE=pathlib.Path(__file__).resolve().parents[1]
ROOT=BASE/'repo'/'real-view'
sys.path.insert(0,str(BASE/'repo'/'experiments'/'r3-flow'))
from flow_interpolation import premul,rgba,warp_mid,metrics
from build_flow_atlas import mid
OUT=ROOT/'cinema-r16'/'motion';OUT.mkdir(parents=True,exist_ok=True)
j=json.loads((ROOT/'moments.json').read_text());HD=j['hd']
def actor_test(actor):
 cv2.setNumThreads(1)
 h=HD[actor];fi=h[13];N=fi['n'];C=fi['c'];z=h[9];asset=ROOT/'art'/f'h_{actor}.webp'
 a=Image.open(asset).convert('RGBA');w=a.width//C
 if w%2 or z%2:return {'actor':actor,'admitted':False,'reason':'odd frame geometry'}
 frames=[];masks=[]
 for k in range(N):
  x=k%C*w;y=k//C*z;frames.append(a.crop((x,y,x+w,y+z)))
  x=k%(2*C)*w//2;y=fi['my']+k//(2*C)*z//2;masks.append(a.crop((x,y,x+w//2,y+z//2)).convert('RGB'))
 held=[]
 for k in np.unique(np.linspace(1,N-2,7,dtype=int)):
  sm=[]
  for im in [frames[k-1],frames[k],frames[k+1]]:
   q=im.copy();q.thumbnail((512,512));sm.append(premul(q))
  x,t,y=sm;region=np.maximum.reduce([x[:,:,3],y[:,:,3],t[:,:,3]])>.03
  if not np.any(region):continue
  m0=metrics((x+y)/2,t,region);m1=metrics(warp_mid(x,y),t,region);held.append({'k':int(k),'base':m0,'flow':m1})
 old=np.mean([r['base']['mae'] for r in held]);new=np.mean([r['flow']['mae'] for r in held]);wins=sum(r['flow']['mae']<r['base']['mae'] for r in held)
 # Same R13 >=5 held-out wins/10% mean improvement, plus meaningful holdout alpha.
 olda=np.mean([r['base']['alpha_mae'] for r in held]);newa=np.mean([r['flow']['alpha_mae'] for r in held]);admit=wins>=5 and new<old*.9 and newa<=olda*1.05
 row={'actor':actor,'admitted':bool(admit),'old_frames':N,'heldout':held,'base_mae':float(old),'flow_mae':float(new),'base_alpha_mae':float(olda),'flow_alpha_mae':float(newa),'wins':int(wins),'original_sha256':hashlib.sha256(asset.read_bytes()).hexdigest()}
 if admit:
  n=N-1;my=math.ceil(n/C)*z;H=my+math.ceil(n/(2*C))*z//2
  if H>=16384 or a.width>=16384:row.update(admitted=False,reason='WebP dimension cap');return row
  result=Image.new('RGBA',(a.width,H),(0,0,0,0))
  for k in range(n):
   pa,pb=premul(frames[k]),premul(frames[k+1]);ma,mb=[cv2.resize(np.asarray(m,dtype=np.float32),(w,z),interpolation=cv2.INTER_LINEAR)for m in masks[k:k+2]]
   im,m=mid(pa,pb,ma,mb);result.paste(rgba(im),(k%C*w,k//C*z));result.paste(Image.fromarray(cv2.resize(m,(w//2,z//2),interpolation=cv2.INTER_AREA),'RGB'),(k%(2*C)*w//2,my+k//(2*C)*z//2))
  dst=OUT/f'h_{actor}-mid.webp';result.save(dst,'WEBP',quality=89,method=3,exact=True)
  chk=Image.open(dst).convert('RGBA');assert np.array_equal(np.array(chk)[:,:,3],np.array(result)[:,:,3])
  row.update(midpoint_bytes=dst.stat().st_size,sidecar_sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),new_frames=2*N-1,original_bytes=asset.stat().st_size,metadata={'my':my,'file':f'cinema-r16/motion/h_{actor}-mid.webp'})
 return row
def main():
 valid=[a for a,h in HD.items() if not h[13].get('x') and not h[13].get('mo') and h[2]!='L' and h[13]['n']>=9 and not h[13].get('r13')]
 receipts=[]
 with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
  pending={pool.submit(actor_test,a):a for a in valid}
  for fut in concurrent.futures.as_completed(pending):
   a=pending[fut]
   try:r=fut.result()
   except Exception as e:r={'actor':a,'admitted':False,'reason':repr(e)}
   receipts.append(r);print({k:v for k,v in r.items() if k!='heldout'},flush=True)
   (BASE/'audit'/'actor-flow-receipt.json').write_text(json.dumps(receipts,indent=2))
   (ROOT/'cinema-r16'/'actor-flow-overlay.json').write_text(json.dumps({r['actor']:r['metadata'] for r in receipts if r.get('admitted')},indent=2))
 print('eligible',len(valid),'admitted',sum(r.get('admitted',False) for r in receipts))
if __name__=='__main__':main()
