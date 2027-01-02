"""Original R18 Day 5 shot, five seconds at 24 fps.
Raster plates with continuous root-weighted wing/tail deformation and water advection.
This is a 2.5D motion-design candidate, not an actual 3D rig or studio endorsement.
"""
import math,subprocess
from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import map_coordinates,gaussian_filter
ROOT=Path(__file__).resolve().parent
W,H,FPS,N=540,960,24,120
def smooth(x):
 x=np.clip(x,0,1); return x*x*(3-2*x)
def asset_path(name):
 path=ROOT/name
 return path if path.exists() else path.with_suffix('.webp')
def prepare(name,maxw):
 im=Image.open(asset_path(name)).convert('RGBA')
 im.thumbnail((maxw,maxw),Image.Resampling.LANCZOS)
 a=np.array(im,dtype=np.float32)/255
 # Premultiplied IRGBA, so filtered edge RGB cannot leak on motion.
 a[:,:,:3]*=a[:,:,3:4]
 p=round(a.shape[0]*.30)
 a=np.pad(a,((p,p),(p,p),(0,0)))
 yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype(np.float32)
 return a,xx,yy,p,im.size
def deform(asset,t,phase,fish=False):
 a,x,y,p,(w,h)=asset
 u=(x-p)/w
 if fish:
  # Narrow tail pivot near 32% of body; sinusoidal lag along tail.
  f=smooth((.39-u)/.39)
  sy=y-.145*h*f*np.sin(2*math.pi*(2.45*t+phase-.32*f))
  sx=x+.032*w*f*(1-np.cos(2*math.pi*(2.45*t+phase)))
 else:
  l=smooth((.465-u)/.465); r=smooth((u-.59)/.41)
  # Body/head are fixed; each wing flaps around its root, with tip flex.
  wave=np.sin(2*math.pi*(1.55*t+phase))
  sy=y-.30*h*(l+r)*wave-.047*h*(l*l-r*r)*np.cos(2*math.pi*(1.55*t+phase))
  sx=x-(r-l)*.035*w*(1-np.cos(2*math.pi*(1.55*t+phase)))
 c=np.stack([map_coordinates(a[:,:,k],[sy,sx],order=1,mode='constant',cval=0,prefilter=False) for k in range(4)],axis=2)
 rgb=np.divide(c[:,:,:3],c[:,:,3:4],out=np.zeros_like(c[:,:,:3]),where=c[:,:,3:4]>1e-5)
 return Image.fromarray(np.uint8(np.clip(np.concatenate([rgb,c[:,:,3:4]],2),0,1)*255),'RGBA')
def composite(dst,im,cx,cy,span,angle=0,opacity=1,submerged=False):
 w=max(1,int(im.width*span));h=max(1,int(im.height*span));im=im.resize((w,h),Image.Resampling.LANCZOS)
 if angle:im=im.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 a=np.array(im,dtype=np.float32)
 if submerged:
  yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
  ripple=1+.09*np.sin(.16*xx+.24*yy+cx*.14)
  a[:,:,:3]=a[:,:,:3]*np.array([.70,1.00,1.06])[None,None,:]*ripple[:,:,None]
 a[:,:,3]*=opacity
 layer=Image.new('RGBA',(W,H))
 layer.alpha_composite(Image.fromarray(np.uint8(np.clip(a,0,255)),'RGBA'),(round(cx-im.width/2),round(cy-im.height/2)))
 dst.alpha_composite(layer)
plate=Image.open(asset_path('lagoon-plate.png')).convert('RGB')
bird=prepare('seabird.png',440);fish=prepare('lagoon-fish.png',340)
Y,X=np.mgrid[:H,:W].astype(np.float32)
def bg(t):
 # Slow parallax-like dolly with horizontal drift and a gentle crane toward water.
 k=smooth(t/5);z=1.09-.075*k
 h=plate.height/z;w=h*W/H
 cx=plate.width*(.485+.025*k);cy=plate.height*(.485+.025*k)
 cx=np.clip(cx,w/2,plate.width-w/2);cy=np.clip(cy,h/2,plate.height-h/2)
 b=np.asarray(plate.transform((W,H),Image.Transform.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.Resampling.BICUBIC),dtype=np.float32)
 # Blue/turquoise areas below horizon, excluding rocks and foreground foliage.
 color=smooth((b[:,:,2]-b[:,:,0]-7)/42)*smooth((b[:,:,1]-b[:,:,0]-5)/30)
 mask=gaussian_filter(color*smooth((Y/H-.555)/.055)*smooth((.94-Y/H)/.06),1.6)
 ax=(.55+2.3*smooth((Y/H-.58)/.30))*mask
 sx=X+ax*np.sin(Y*.14+X*.017-2.8*t)+.55*mask*np.sin(Y*.32+3.1*t)
 sy=Y+.70*mask*np.sin(X*.06-Y*.12+2.1*t)
 c=np.stack([map_coordinates(b[:,:,j],[sy,sx],order=1,mode='nearest',prefilter=False) for j in range(3)],axis=2)
 gleam=mask*(.012*np.sin(X*.042+Y*.19-3*t)+.008*np.sin(Y*.41-X*.027+2.2*t))
 c*=1+gleam[:,:,None]
 return Image.fromarray(np.uint8(np.clip(c,0,255)),'RGB').convert('RGBA'),mask
def frame(i):
 t=i/FPS;u=t/5;dst,mask=bg(t)
 # A small school crossing the clear foreground lagoon. Separate timing and paths.
 for j in range(5):
  start=-.27+j*.105;cx=W*(start+.93*u);cy=H*(.765+.030*math.sin(j*1.6)+.012*math.sin(1.7*t+j))
  im=deform(fish,t,j*.19,True);span=(.16+.027*(j%3))
  composite(dst,im,cx,cy,span,angle=3*math.sin(t+j),opacity=.57+.07*(j%3),submerged=True)
 # Blend water surface highlights over the submerged school and restrict it to actual water.
 before=np.array(dst,dtype=np.float32);surface=np.array(bg(t)[0],dtype=np.float32)
 visibility=np.clip(mask*1.2,0,1)[:,:,None]
 dst=Image.fromarray(np.uint8(np.clip(surface+(before-surface)*visibility*.88,0,255)),'RGBA')
 # Distant flock, independently phased, naturally converging on the horizon.
 for j in range(5):
  cx=W*(.06+j*.126+.42*u);cy=H*(.29-.021*j+.016*math.sin(t*1.25+j))
  composite(dst,deform(bird,t,j*.17),cx,cy,.085+.014*(j%3),angle=-5+5*math.sin(t+j),opacity=.85)
 # Hero seabird flies nearer the viewer then banks toward the distant flock.
 bx=W*(-.20+1.49*u);by=H*(.38-.155*u+.036*math.sin(math.pi*u))
 span=.37+.23*math.sin(math.pi*u)
 composite(dst,deform(bird,t,.13),bx,by,span,angle=-6+9*math.sin(2.2*t),opacity=1.)
 return dst.convert('RGB')
if __name__=='__main__':
 out=ROOT/'genesis-day5-r18-animated-proof.mp4'
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(N):
  im=frame(i)
  if i in (0,24,48,72,96,119):im.save(ROOT/f'frame-{i:03}.png')
  p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
 print(out)
