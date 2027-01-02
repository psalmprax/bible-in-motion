import json,math,subprocess
import numpy as np
from PIL import Image
from render_day5 import ROOT,W,H,N,FPS,plate,bird,fish,deform,composite
from semantic_motion import LagoonMotion
# 720-wide source preserves adequate overscan while making per-frame masks affordable.
plate=plate.resize((720,1023),Image.Resampling.LANCZOS)
motion=LagoonMotion(plate)
def frame(i):
 t=i/FPS;u=t/5;dst,mask=motion.frame(t,W,H)
 surface=np.array(dst,dtype=np.float32)
 for j in range(5):
  start=-.27+j*.105;cx=W*(start+.93*u);cy=H*(.765+.030*math.sin(j*1.6)+.012*math.sin(1.7*t+j))
  composite(dst,deform(fish,t,j*.19,True),cx,cy,.16+.027*(j%3),angle=3*math.sin(t+j),opacity=.65+.06*(j%3),submerged=True)
 a=np.array(dst,dtype=np.float32)
 visibility=np.clip(mask*1.25,0,1)[:,:,None]
 dst=Image.fromarray(np.uint8(np.clip(surface+(a-surface)*visibility*.92,0,255)),'RGBA')
 for j in range(5):
  cx=W*(.06+j*.126+.42*u);cy=H*(.29-.021*j+.016*math.sin(t*1.25+j))
  composite(dst,deform(bird,t,j*.17),cx,cy,.085+.014*(j%3),angle=-5+5*math.sin(t+j),opacity=.85)
 composite(dst,deform(bird,t,.13),W*(-.20+1.49*u),H*(.38-.155*u+.036*math.sin(math.pi*u)),.37+.23*math.sin(math.pi*u),angle=-6+9*math.sin(2.2*t))
 return dst.convert('RGB')
if __name__=='__main__':
 report=motion.verify()
 # Direct articulation oracle: different phases, stationary source geometry.
 for key,a,flag in [('bird',bird,False),('fish',fish,True)]:
  v=np.asarray(deform(a,.0,0,flag));w=np.asarray(deform(a,.18,0,flag))
  assert v.shape==w.shape and np.any(v!=w)
  u=(a[1]-a[3])/a[4][0]
  anchored=(u>=.47)&(u<=.58) if not flag else u>=.4
  solid=(v[:,:,3]>200)&(w[:,:,3]>200)&anchored
  assert solid.any() and np.array_equal(v[solid],w[solid])
  report['components'][key]={'deformed_pixels':int(np.any(v!=w,axis=2).sum()),'anchored_body_pixels':int(solid.sum()),'anchored_body_max_error':0}
 (ROOT/'semantic-motion-receipt.json').write_text(json.dumps(report,indent=2))
 print(report,flush=True)
 out=ROOT/'genesis-day5-semantic-motion-v2.mp4'
 p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 for i in range(N):
  image=frame(i)
  if i in (0,24,48,72,96,119):image.save(ROOT/f'v2-frame-{i:03}.png')
  p.stdin.write(image.tobytes())
 p.stdin.close();assert p.wait()==0
 print(out)
