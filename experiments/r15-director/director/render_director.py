"""Reusable deterministic matte-film director.
No external video, music, model inference, or arbitrary subject hallucination in render.
Per-shot normalized masks and protected subjects, bounded camera, timeline/cue generation.
A new film is authored by changing the plan and image inputs; render engine is generic.
"""
from __future__ import annotations
import argparse,hashlib,json,math,pathlib,subprocess
from dataclasses import dataclass
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,map_coordinates
try:
 import cv2
 cv2.setNumThreads(1)
except ImportError:
 cv2=None

def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def ease(x):return x*x*(3-2*x)
def smooth(a,b,x):return ease(np.clip((x-a)/(b-a),0,1))
def stamp(sec):
 ms=int(round(sec*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'

def polygon_mask(W,H,poly,feather=3):
 c=Image.new('L',(W,H));ImageDraw.Draw(c).polygon([(round(x*(W-1)),round(y*(H-1)))for x,y in poly],fill=255);return gaussian_filter(np.asarray(c,np.float32)/255,feather)

def source_crop(image,W,H):
 iw,ih=image.size;z=max(W/iw,H/ih);nw,nh=round(iw*z),round(ih*z);c=image.resize((nw,nh),Image.Resampling.LANCZOS);return c.crop(((nw-W)//2,(nh-H)//2,(nw-W)//2+W,(nh-H)//2+H))

@dataclass
class Shot:
 cfg:dict
 color:np.ndarray
 mask_water:np.ndarray
 mask_foliage:np.ndarray
 mask_cloud:np.ndarray
 protect:np.ndarray
 frames:int
 transition_frames:int
 sprites:list

class Director:
 def __init__(self,plan,root,verses):
  self.plan=plan;self.root=pathlib.Path(root);self.W=W=int(plan['width']);self.H=H=int(plan['height']);self.fps=fps=int(plan['fps']);assert W%2==0 and H%2==0 and fps>0
  self.Y,self.X=np.mgrid[0:H,0:W].astype(np.float32);self.x=self.X/W;self.y=self.Y/H;self.shots=[];ids=set();self.cues=[]
  start=0
  for cfg in plan['shots']:
   assert cfg['id'] not in ids;ids.add(cfg['id']);N=round(cfg['seconds']*fps);T=round(cfg.get('blend_seconds',0)*fps);assert N>2 and 0<=T<N//2;assert cfg['transition'] in {'cut','dissolve','luma-reveal'}
   im=source_crop(Image.open(self.root/'source'/cfg['asset']).convert('RGB'),W,H);col=np.asarray(im,np.float32)/255
   z=np.zeros((H,W),np.float32);water=polygon_mask(W,H,cfg['water']['polygon'],4) if 'water' in cfg else z.copy();foliage=polygon_mask(W,H,cfg['foliage']['polygon'],5) if 'foliage' in cfg else z.copy();cloud=smooth(0,.08,self.y)*(1-smooth(max(.01,cfg.get('cloud',{}).get('height',0)-.12),max(.02,cfg.get('cloud',{}).get('height',0)),self.y)) if 'cloud' in cfg else z.copy();protect=z.copy()
   for poly in cfg.get('protect',[]):protect=np.maximum(protect,polygon_mask(W,H,poly,2))
   # Margin suppression ensures no local deformation in protected subject interiors or edges.
   free=1-np.clip(protect,0,1);water*=free;foliage*=free;cloud*=free
   if np.any(protect>.99):assert np.max((water+foliage+cloud)[protect>.99])<.031
   sprites=[]
   for r in cfg.get('sprites',[]):
    sp=np.asarray(Image.open(self.root/'source'/r['asset']).convert('RGBA'),np.float32)/255;sp[:,:,:3]*=sp[:,:,3:4];sprites.append((r,sp))
   self.shots.append(Shot(cfg,col,water,foliage,cloud,protect,N,T,sprites));changes=[(0,cfg)]+[(round(x['seconds']*fps),x) for x in cfg.get('subcues',[])];times=[q[0] for q in changes]+[N];assert times==sorted(set(times)),cfg['id']
   for ci,(offset,cue) in enumerate(changes):
    v=verses[cue['verse']-1];caption=cue.get('caption',v);assert caption.casefold() in v.casefold(),(cfg['id'],caption,v)
    a,b=start+offset,start+times[ci+1];self.cues.append({'start_frame':a,'start_ms':round(a/fps*1000),'end_frame':b,'end_ms':round(b/fps*1000),'day':cfg['day'],'label':cue['label'],'reference':f"Genesis 1:{cue['verse']}",'verse':cue['verse'],'text':v,'caption':caption})
   start+=N
  self.total=start;self._last_cache={};self.fast_remap=cv2 is not None
 def shotframe(self,s:Shot,k:float):
  cfg=s.cfg;W,H=self.W,self.H;u=max(0,min(1,k/(s.frames-1)));t=k/self.fps;e=ease(u);fx,fy=cfg['focus'];z=cfg['dolly'][0]+(cfg['dolly'][1]-cfg['dolly'][0])*e
  px,py=cfg.get('pan',[0,0]);X=(self.X-W*fx)/z+W*fx-px*W*e;Y=(self.Y-H*fy)/z+H*fy-py*H*e
  # Bounded traveling ocean deformation. Masks keep rocks and creatures rigid.
  if 'water' in cfg:
   w=cfg['water'];dep=np.clip((self.y-w['horizon'])/max(.10,1-w['horizon']),0,1);amp=(.10+dep**1.25*w['strength'])*s.mask_water;ph=2*np.pi*(self.y*12+self.x*1.6-t*w['speed']);ph2=2*np.pi*(self.y*22-self.x*3.1-t*.72*w['speed']);X+=amp*(.58*np.sin(ph)+.25*np.sin(ph2));Y+=amp*(1.24*np.sin(ph+.8)+.31*np.cos(ph2))
  else:ph=ph2=0
  if 'cloud' in cfg:X+=s.mask_cloud*t*cfg['cloud']['speed']
  if 'foliage' in cfg:
   w=cfg['foliage'];p=2*np.pi*(.48*self.x+1.6*self.y+t*w['speed']);a=s.mask_foliage*w['strength'];X+=a*np.sin(p);Y+=a*.3*np.cos(p+.5)
  # At comfortable zooms coordinates should remain strictly inside the source.
  assert X.min()>-1.0 and X.max()<W+1 and Y.min()>-1.0 and Y.max()<H+1,(cfg['id'],X.min(),X.max(),Y.min(),Y.max())
  f=(cv2.remap(s.color,np.ascontiguousarray(X,np.float32),np.ascontiguousarray(Y,np.float32),interpolation=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if self.fast_remap else np.stack([map_coordinates(s.color[:,:,c],[Y,X],order=1,mode='nearest',prefilter=False) for c in range(3)],axis=-1))
  if 'water' in cfg:
   lum=.2126*f[:,:,0]+.7152*f[:,:,1]+.0722*f[:,:,2];spark=s.mask_water*np.maximum(lum-.38,0)*(.030*np.sin(ph+1.2)+.014*np.sin(ph2));f+=spark[:,:,None]*np.array([1.,.95,.80],np.float32)
  # Rigid moving sprite planes use the same camera transform, but distinct motion paths.
  for i,(r,sp) in enumerate(s.sprites):
   ox,oy=r['pixel_origin'];vx,vy=r['velocity'];h,w=sp.shape[:2];phase=i*1.637;rise=.75*(math.sin(2*math.pi*u+phase)-math.sin(phase));gx=ox+vx*W*u;gy=oy+vy*H*u+rise
   sx=(gx-W*fx+px*W*e)*z+W*fx;sy=(gy-H*fy+py*H*e)*z+H*fy;x0=max(0,math.floor(sx)-2);y0=max(0,math.floor(sy)-2);x1=min(W,math.ceil(sx+w*z)+2);y1=min(H,math.ceil(sy+h*z)+2)
   if x1<=x0 or y1<=y0:continue
   if self.fast_remap:
    q=cv2.warpAffine(sp,np.array([[z,0,sx-x0],[0,z,sy-y0]],np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
   else:
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);q=np.stack([map_coordinates(sp[:,:,c],[(yy-sy)/z,(xx-sx)/z],order=1,mode='constant',cval=0,prefilter=False) for c in range(4)],axis=-1)
   f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-q[:,:,3:4])+q[:,:,:3]
  a,b=cfg.get('light',[1,1]);f*=a+(b-a)*ease(min(1,u*2))
  if cfg.get('ending'):f*=1-.20*ease(max(0,(u-.82)/.18))
  return np.clip(f,0,1)
 def frame(self,si,k):
  s=self.shots[si];f=self.shotframe(s,k);T=s.transition_frames
  if si>0 and T and k<T:
   if si-1 not in self._last_cache:self._last_cache[si-1]=self.shotframe(self.shots[si-1],self.shots[si-1].frames-1)
   prev=self._last_cache[si-1];w=ease((k+1)/(T+1))
   if s.cfg['transition']=='luma-reveal':
    lum=.2126*f[:,:,0]+.7152*f[:,:,1]+.0722*f[:,:,2];a=smooth(0,.24,w-(1-lum)*.65);a=(a*(1-w)+w*w)[:,:,None];f=prev*(1-a)+f*a
   else:f=prev*(1-w)+f*w
  return np.round(np.clip(f,0,1)*255).astype(np.uint8)
 def save_cues(self,output):
  data={'id':self.plan['id'],'title':self.plan['title'],'reference':self.plan['reference'],'duration_ms':round(self.total/self.fps*1000),'fps':self.fps,'scope':self.plan['scope'],'cues':self.cues};out=pathlib.Path(output);out.mkdir(parents=True,exist_ok=True);(out/(self.plan['id']+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2));ss=[]
  for i,c in enumerate(self.cues,1):ss.extend([str(i),f"{stamp(c['start_ms']/1000)} --> {stamp(c['end_ms']/1000)}",f"Day {c['day']} · {c['label']} — {c['reference']}",c['text'],''])
  (out/(self.plan['id']+'.srt')).write_text('\n'.join(ss),encoding='utf-8');return data
 def render(self,output,evidence):
  output=pathlib.Path(output);output.mkdir(exist_ok=True,parents=True);ev=pathlib.Path(evidence);ev.mkdir(exist_ok=True,parents=True);name=self.plan['id'];dst=output/(name+'.mp4');enc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-s',f'{self.W}x{self.H}','-r',str(self.fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],stdin=subprocess.PIPE);receipt=[];previous=None;unique=set();counter=0
  for i,s in enumerate(self.shots):
   d=[];shot_hashes=[];mid=s.frames//2;first=None
   for k in range(s.frames):
    frame=self.frame(i,k);key=hashlib.sha256(frame.tobytes()).hexdigest();unique.add(key)
    if first is None:first=frame.copy()
    if k in (0,mid,s.frames-1):
     Image.fromarray(frame).save(ev/f'{i+1:02d}-{s.cfg["id"]}-{k:03d}.jpg',quality=95);shot_hashes.append({'frame':counter,'sha256_raw':key})
    if k%max(1,s.frames//4)==0:d.append(round(float(np.mean(np.abs(frame.astype(np.float32)-first.astype(np.float32)))),4))
    if i==3 and k==mid:Image.fromarray(frame).save(output/(name+'.webp'),quality=94)
    enc.stdin.write(frame.tobytes());counter+=1;previous=frame
   receipt.append({'id':s.cfg['id'],'source_sha256':sha(self.root/'source'/s.cfg['asset']),'frames':s.frames,'transition_frames':s.transition_frames,'independent_sprite_layers':len(s.sprites),'frame_mean_absolute_delta_from_first':d,'sample_raw_hashes':shot_hashes});print('RENDERED',s.cfg['id'],s.frames,'TOTAL',counter,flush=True)
  enc.stdin.close();assert enc.wait()==0;assert counter==self.total
  probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(dst)]));v=probe['streams'][0];assert len(probe['streams'])==1 and v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and int(v['nb_read_frames'])==self.total and v['width']==self.W and v['height']==self.H;subprocess.run(['ffmpeg','-v','error','-i',str(dst),'-f','null','-'],check=True)
  data=self.save_cues(output);manifest={'film':name,'frames':self.total,'distinct_raw_frames':len(unique),'fps':self.fps,'seconds':float(probe['format']['duration']),'resolution':[self.W,self.H],'audio_streams':0,'full_decode_passed':True,'video_sha256':sha(dst),'poster_sha256':sha(output/(name+'.webp')),'cues_sha256':sha(output/(name+'.json')),'shots':receipt,'scope':self.plan['scope'],'remap_backend':'OpenCV INTER_LINEAR' if self.fast_remap else 'SciPy order=1'};(ev/'motion-receipt.json').write_text(json.dumps(manifest,indent=2));print(json.dumps({k:v for k,v in manifest.items() if k!='shots'}),flush=True);return manifest

def main():
 p=argparse.ArgumentParser();p.add_argument('--plan',type=pathlib.Path,required=True);p.add_argument('--verses',type=pathlib.Path,required=True);p.add_argument('--output',type=pathlib.Path,required=True);p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();d=Director(json.loads(a.plan.read_text()),a.plan.parent,json.loads(a.verses.read_text())['gen'][0]);d.render(a.output,a.evidence)
if __name__=='__main__':main()
