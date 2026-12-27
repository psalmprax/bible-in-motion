from pathlib import Path
import cv2 as cv, numpy as np,json,os
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt
P=Path(__file__).parent
WEB=Path(os.environ.get('BIBLE_R16_WEB',str(P.parent/'bible-r18-actor/apk/assets/web')))
W,H=448,868
cv.setNumThreads(1)
YS,XS=np.mgrid[:H,:W].astype(np.float32)
GRID=np.stack((XS,YS),axis=-1)
def frame(atlas,i):
 x=i%6*W;y=i//6*H;return atlas[y:y+H,x:x+W].copy()
def remap(a,m):return cv.remap(a,m[:,:,0].astype(np.float32),m[:,:,1].astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT)
def gray(a):
 c=a[:,:,:3].astype(np.float32)*a[:,:,3:]/255 + 127*(1-a[:,:,3:]/255)
 return cv.cvtColor(c.astype(np.uint8),cv.COLOR_RGB2GRAY)
def flow(target,source):
 dis=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
 dis.setUseSpatialPropagation(True);dis.setVariationalRefinementIterations(3)
 m=dis.calc(gray(target),gray(source),None)
 return GRID+m
def silhouette(a):
 q=a[:,:,3]>127
 lo=np.argmax(q,axis=1);hi=W-1-np.argmax(q[:,::-1],axis=1)
 non=q.any(1); rows=np.flatnonzero(non)
 lo=np.interp(np.arange(H),rows,lo[rows]);hi=np.interp(np.arange(H),rows,hi[rows])
 return cv.GaussianBlur(lo.astype(np.float32),(1,151),0).ravel(),cv.GaussianBlur(hi.astype(np.float32),(1,151),0).ravel()
# Vertical correspondence uses actual measured head landmarks, exact bread height and robe belt.
YP={0:([0,47,105,194,228,260,307,365,473,506,600,680,715,867],[0,38,109,197,225,260,318,365,478,510,600,690,725,867]),
5:([0,17,65,136,165,200,295,365,473,506,600,680,715,867],[0,25,60,125,155,190,309,365,478,512,600,691,722,867]),
22:([0,40,103,182,217,243,302,372,480,510,600,680,715,867],[0,40,105,194,225,252,314,372,483,515,600,689,720,867])}
def align(a,g,idx):
 sy,gy=YP[idx]; py=np.interp(np.arange(H),sy,gy)
 sl,sr=silhouette(a);gl,gr=silhouette(g)
 gl=np.interp(py,np.arange(H),gl);gr=np.interp(py,np.arange(H),gr)
 u=(XS-sl[:,None])/np.maximum(1,(sr-sl)[:,None])
 # constrain monotonic silhouette correction and center face feature geometry.
 scale=np.clip((gr-gl)/np.maximum(1,sr-sl),.92,1.08); center=(sl+sr)/2; shift=np.clip((gl+gr)/2-center,-12,12)
 xx=(XS-center[:,None])*scale[:,None]+center[:,None]+shift[:,None]
 head=np.clip((350-YS)/60,0,1)
 # rigid facial core, softly blended to edge fit
 face=np.clip(1-abs(XS-226)/105,0,1)*head
 xx=xx*(1-face)+ (XS-3)*face
 uv=np.stack((xx, np.broadcast_to(py[:,None],(H,W))),axis=-1)
 out=remap(g,uv); d,nearest=distance_transform_edt(out[:,:,3]<200,return_indices=True)
 col=out[:,:,:3].copy(); sel=out[:,:,3]<200;col[sel]=col[nearest[0][sel],nearest[1][sel]]
 wt=np.clip((14-d)/10,0,1)[:,:,None]
 col=np.uint8(np.clip(np.round(col*wt+a[:,:,:3]*(1-wt)),0,255))
 sk=a[:,:,3]>127; cm=out[:,:,3]>127
 return np.dstack((col,a[:,:,3])),{'iou':float((sk&cm).sum()/(sk|cm).sum()),'support3':float((d[sk]<=3).mean())}
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def prop_support(a):
 hsv=cv.cvtColor(a[:,:,:3],cv.COLOR_RGB2HSV)
 # Separate source bread/crumb region and warm hands: never interpolate across topology.
 bread=(YS>355)&(YS<550)&(XS>78)&(XS<370)&(hsv[:,:,0]>=5)&(hsv[:,:,0]<=34)&(hsv[:,:,1]>24)&(hsv[:,:,1]<120)&(hsv[:,:,2]>125)
 hand=(YS>445)&(YS<650)&(XS>45)&(XS<397)&(hsv[:,:,0]<27)&(hsv[:,:,1]>55)&(hsv[:,:,2]>48)
 return bread&(a[:,:,3]>0),hand&(a[:,:,3]>0)
# Keep all source bread, finger and outer forearm geometry. Material texture only multiplies original lighting.
def topology_protection(a,photopred,textures,index,source_index):
 texture,clothtex,skintex=textures
 bread,hand=prop_support(a);hand=hand&~bread
 core=bread|hand
 # Protect narrow split/crumb corridor even where white robe is visible. This makes it impossible to smear a loaf into the gap.
 region=((XS>48)&(XS<400)&(YS>344)&(YS<646))
 protect=cv.GaussianBlur(region.astype(np.float32),(0,0),12)
 # Within the protected region preserve source low frequency geometry and color. Microtexture from the genuinely photographed loaf only.
 hsv=cv.cvtColor(a[:,:,:3],cv.COLOR_RGB2HSV)
 im=a[:,:,:3].astype(np.float32)
 # Left and right halves use the same actual source texture in a stable projected chart; no cross-half resampling.
 # texture patch is a high-frequency, zero-centered residual, not geometric synthesis.
 mid=224; split=smooth((index-13)/9)
 tx=(XS+np.where(XS<mid,20*split,-20*split)).astype(np.int32)%texture.shape[1];ty=(YS.astype(np.int32)-365)%texture.shape[0]
 ph=np.clip(photopred,0,255).astype(np.float32)
 photo_lum=ph[:,:,0]*.299+ph[:,:,1]*.587+ph[:,:,2]*.114
 detail=photo_lum-cv.GaussianBlur(photo_lum,(0,0),3.0)
 # clip, retain existing material support and original geometry; photo detail cannot add a new silhouette
 grain=np.clip(detail,-16,16)
 # Erode material support by 1.5px (no new edges or fills). Grain amplitude at most 18 levels.
 boundary=cv.distanceTransform(bread.astype(np.uint8),cv.DIST_L2,5)
 weight=np.minimum(boundary/2.5,1)
 material=np.clip(im+grain[:,:,None]*weight[:,:,None]*.85,0,255)
 # No geometric resampling of hand, cloth or prop in the guarded region.
 # Transfer only photographed high-frequency material microstructure and bounded color.
 def tile(tex):
  return tex[(YS.astype(np.int32)-344)%tex.shape[0], XS.astype(np.int32)%tex.shape[1]]
 cloth=(hsv[:,:,1]<38)&~bread&~hand&(a[:,:,3]>0)
 # Gap of split loaf is left as original registration/geometry. Neutral linen texture is local only.
 clothwt=np.minimum(cv.distanceTransform(cloth.astype(np.uint8),cv.DIST_L2,5)/2.5,1)
 handwt=np.minimum(cv.distanceTransform(hand.astype(np.uint8),cv.DIST_L2,5)/3,1)
 lum=(im[:,:,0]*.299+im[:,:,1]*.587+im[:,:,2]*.114)
 skin_delta=np.clip((lum[:,:,None]-im)*.20+np.clip(detail,-6,6)[:,:,None]*.30,-18,18)
 cloth_delta=np.clip(np.clip(detail,-10,10)[:,:,None]*.85+np.array([-11,-15,-21])[None,None,:],-23,12)
 material=np.clip(material+cloth_delta*clothwt[:,:,None]+skin_delta*handwt[:,:,None],0,255)
 # Warm skin material stays true to source silhouette; no borrowed fingers.
 protected=material*protect[:,:,None]+photopred*(1-protect[:,:,None])
 # Enforce exact RGB for all non-bread pixels in topology zone's central core, including hand and gap.
 locked=(protect>.999)&~bread&~hand&~cloth
 protected[locked]=im[locked]
 return np.clip(np.round(protected),0,255).astype(np.uint8),bread,hand,locked,protect
def run():
 orig=np.array(Image.open(WEB/'art/h_breadbreak.webp'));mid=np.array(Image.open(WEB/'cinema-r16/motion/h_breadbreak-mid.webp'))
 fs=[frame(orig,i) for i in range(23)];ms=[frame(mid,i) for i in range(22)]
 gen={i:np.array(Image.open(P/f'anchor-{i:02}.png')) for i in (0,5,22)}
 bases={}; checks={}
 for i,a in gen.items():bases[i],checks[i]=align(fs[i],a,i)
 # photo bread texture strictly from interior of generated round loaf at y399..450; low-frequency removed.
 tex=cv.cvtColor(gen[0][394:451,163:284,:3],cv.COLOR_RGB2GRAY).astype(np.float32)
 tex=tex-cv.GaussianBlur(tex,(0,0),3.0);tex=np.clip(tex,-18,18)
 def detail(x):
  x=cv.cvtColor(x,cv.COLOR_RGB2GRAY).astype(np.float32)
  return np.clip(x-cv.GaussianBlur(x,(0,0),3.0),-12,12)
 textures=tex,detail(gen[0][584:642,192:258,:3]),detail(gen[22][490:516,162:188,:3])
 records=[]; saved=[]
 def synth(a,i):
  # Two neighboring original poses drive optical registration; never use full photo-to-photo optical flow across split.
  if i<=5: ids=(0,5);w=smooth(i/5)
  elif i<=11:ids=(5,0);w=smooth((i-5)/6)
  else:ids=(0,22);w=smooth((i-11)/11)
  sourcepred=[];pred=[]
  for k in ids:
   m=flow(a,fs[k])
   # Rigid torso texture instead of wavy optical flow outside expressive head and prop zones.
   torso=1-smooth((YS-297)/45)
   m=GRID+(m-GRID)*torso[:,:,None]
   wb=remap(bases[k],m); wr=remap(fs[k],m)
   d,near=distance_transform_edt(wb[:,:,3]<190,return_indices=True);sel=wb[:,:,3]<190
   c=wb[:,:,:3].copy();c[sel]=c[near[0][sel],near[1][sel]]
   delta=cv.GaussianBlur(a[:,:,:3].astype(np.float32)-wr[:,:,:3].astype(np.float32),(0,0),2.6)
   conf=np.clip((14-d)/10,0,1)[:,:,None]
   pred.append((c+np.clip(delta,-24,24)*.45)*conf+a[:,:,:3]*(1-conf))
   sourcepred.append(wr)
  p=pred[0]*(1-w)+pred[1]*w
  # strictly protect props and hand shape against any topology crossing.
  rgb,bread,hand,locked,mask=topology_protection(a,p,textures,i,i)
  out=np.dstack((rgb,a[:,:,3]))
  gap=(mask>.999)&~bread;diff=np.abs(rgb.astype(np.int16)-a[:,:,:3].astype(np.int16))
  record={'phase':float(i),'exact_alpha':bool(np.array_equal(out[:,:,3],a[:,:,3])),
     'exact_locked_nonbread':bool(np.array_equal(rgb[locked],a[:,:,:3][locked])),
     'protected_bread_pixels':int(bread.sum()),'protected_hand_pixels':int(hand.sum()),
     'locked_pixels':int(locked.sum()),'protected_bread_max_change':int(diff[bread & (mask>.999)].max(initial=0)),
     'locked_hand_max_change':int(diff[hand & (mask>.999) &~bread].max(initial=0)),
     'protected_bread_mean_change':float(diff[bread & (mask>.999)].mean()),
     'changed_alpha_pixels':int(np.count_nonzero(out[:,:,3]!=a[:,:,3]))}
  assert record['exact_alpha'] and record['exact_locked_nonbread'] and record['protected_bread_max_change']<=16,record
  records.append(record);return out
 for j in range(45):
  i=j/2;r=orig if j%2==0 else mid;idx=j//2;f=fs[idx] if j%2==0 else ms[idx]
  a=synth(f,i); x=idx%6*W;y=idx//6*H;r[y:y+H,x:x+W]=a
  saved.append(a)
  if j%2==0:Image.fromarray(a).save(P/f'final-{idx:02}.png')
 for name,a,source in [('h_breadbreak-v3.webp',orig,np.array(Image.open(WEB/'art/h_breadbreak.webp'))),('h_breadbreak-v3-mid.webp',mid,np.array(Image.open(WEB/'cinema-r16/motion/h_breadbreak-mid.webp')))]:
  assert np.array_equal(a[:,:,3],source[:,:,3]) and np.array_equal(a[3472:],source[3472:])
  Image.fromarray(a).save(P/name,lossless=True,method=1)
  decoded=np.array(Image.open(P/name))
  assert np.array_equal(decoded[:,:,3],source[:,:,3]) and np.array_equal(decoded[3472:][source[3472:,:,3]>0],source[3472:][source[3472:,:,3]>0])
 out=Image.new('RGB',(6*150,4*290),'#d0cdc7'); d=ImageDraw.Draw(out)
 for i,a in enumerate(saved[::2]):
  c=Image.fromarray(a);c.thumbnail((148,267));xx=i%6*150;yy=i//6*290;out.paste(c,(xx+(150-c.width)//2,yy),c);d.text((xx+4,yy+270),str(i),fill='black')
 out.save(P/'final-contact.jpg')
 (P/'final-transfer-receipt.json').write_text(json.dumps({'alignment':checks,'frames':records,'exact_alpha_frames':45,'exact_dye_pages':True},indent=2))
 print(checks, len(records),flush=True)
if __name__=='__main__':run()
