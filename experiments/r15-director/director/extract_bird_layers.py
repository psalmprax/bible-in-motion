"""Original day-five plate: isolate six existing birds and inpaint their background.
No generative extrapolation; masks and sprite paths are explicit and reproducible.
"""
import pathlib,json,hashlib,sys
import numpy as np,cv2
from PIL import Image,ImageDraw
from render_director import source_crop
R=pathlib.Path(__file__).parent;src=R/'source';W,H=540,960
# Reviewed source-pixel bounds in the 552×935 cropped original plate.
source=Image.open(src/'waters-life.png').convert('RGB');iw,ih=source.size;scale=max(W/iw,H/ih);nw,nh=round(iw*scale),round(ih*scale);ox=(nw-W)//2;oy=(nh-H)//2;img=np.asarray(source_crop(source,W,H),np.uint8).copy();bgr=cv2.cvtColor(img,cv2.COLOR_RGB2BGR);outmask=np.zeros((H,W),np.uint8);records=[]
# Major and more distant birds, plus distinct visual trajectories that keep formation coherent.
boxes=[(369,60,459,128),(308,109,365,147),(188,129,233,165),(256,143,296,178),(154,162,190,188),(200,173,240,186)]
vel=[(.064,-.012),(.053,-.009),(.042,-.006),(.047,-.011),(.038,-.007),(.034,-.004)]
for i,(l,t,r,b) in enumerate(boxes):
 l=max(0,round(l*scale)-ox-3);r=min(W,round(r*scale)-ox+3);t=max(0,round(t*scale)-oy-3);b=min(H,round(b*scale)-oy+3);crop=bgr[t:b,l:r].copy();h,w=crop.shape[:2];m=np.zeros((h,w),np.uint8);bg,fg=np.zeros((1,65),np.float64),np.zeros((1,65),np.float64)
 cv2.grabCut(crop,m,(2,2,w-4,h-4),bg,fg,5,cv2.GC_INIT_WITH_RECT);mask=np.where((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD),255,0).astype(np.uint8)
 # Keep the largest component; masks feather only 0.6px, not wing geometry.
 n,lab,stats,_=cv2.connectedComponentsWithStats(mask);assert n>1,(i,'no bird');ix=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]));mask=(lab==ix).astype(np.uint8)*255;area=int((mask>0).sum());assert 30<area<w*h*.8,(i,area)
 # Any missing antialiased edge is retained within one pixel of the real silhouette.
 dil=cv2.dilate(mask,np.ones((3,3),np.uint8));al=cv2.GaussianBlur(dil.astype(np.float32)/255,(3,3),.56);rgba=np.dstack((img[t:b,l:r],np.uint8(al*255+.5)));name=f'bird-{i+1:02d}.png';Image.fromarray(rgba,'RGBA').save(src/name)
 outmask[t:b,l:r]=np.maximum(outmask[t:b,l:r],cv2.dilate(mask,np.ones((7,7),np.uint8)));records.append({'asset':name,'pixel_origin':[l,t],'velocity':list(vel[i]),'area_pixels':area,'bird_index':i+1})
clean=cv2.inpaint(bgr,outmask,4,cv2.INPAINT_TELEA);Image.fromarray(cv2.cvtColor(clean,cv2.COLOR_BGR2RGB)).save(src/'waters-life-clean.png');Image.fromarray(outmask,'L').save(src/'bird-inpaint-mask.png');
# Evidence: independently reconstruct original by compositing extracted sprites in original places.
recon=np.asarray(Image.open(src/'waters-life-clean.png'),np.float32).copy();
for r in records:
 p=np.asarray(Image.open(src/r['asset']).convert('RGBA'),np.float32);x,y=r['pixel_origin'];h,w=p.shape[:2];a=p[:,:,3:4]/255;recon[y:y+h,x:x+w]=recon[y:y+h,x:x+w]*(1-a)+p[:,:,:3]*a
Image.fromarray(np.uint8(recon+.5)).save(src/'bird-layer-reconstructed.png');region=outmask>0;err=np.abs(recon-img.astype(np.float32));print('BIRD LAYERS',[(r['asset'],r['area_pixels']) for r in records],'masked MAE',err[region].mean(),'global MAE',err.mean())
(src/'bird-layer-receipt.json').write_text(json.dumps({'source_sha256':hashlib.sha256((src/'waters-life.png').read_bytes()).hexdigest(),'mask_sha256':hashlib.sha256((src/'bird-inpaint-mask.png').read_bytes()).hexdigest(),'clean_sha256':hashlib.sha256((src/'waters-life-clean.png').read_bytes()).hexdigest(),'source_dimensions':[iw,ih],'extracted':records,'masked_mean_error_codes':float(err[region].mean()),'global_mean_error_codes':float(err.mean()),'scope':'Independent rigid gliding layers from original generated bird image; no articulated wing simulation'},indent=2))
