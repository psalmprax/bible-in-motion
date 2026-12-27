"""Scene-linear batch EXR -> PFM and PFM -> AgX PNG for actual frame sequences."""
import bpy,sys,numpy as np,re
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:];mode=args[0];root=Path(args[1]).resolve();exposure=float(args[2]) if len(args)>2 else -.40
def index(f):return int(re.search(r'-(\d+)\.exr',f.name).group(1))
def write_pfm(path,x):
 h,w,c=x.shape
 with open(path,'wb') as f:f.write(f'PF\n{w} {h}\n-1.0\n'.encode());f.write(np.asarray(x,dtype='<f4').tobytes())
def read_pfm(path):
 with open(path,'rb') as f:
  assert f.readline().strip()==b'PF';w,h=map(int,f.readline().split());s=float(f.readline());return np.fromfile(f,dtype='<f4' if s<0 else '>f4').reshape(h,w,3)
if mode=='export':
 for ch in ('beauty','albedo','normal'):
  for f in sorted(root.glob(ch+'-*.exr')):
   i=index(f);im=bpy.data.images.load(str(f),check_existing=False);w,h=map(int,im.size);a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(h,w,4)[...,:3];assert np.isfinite(a).all();write_pfm(root/(f'{ch}-{i:04d}.pfm'),a);bpy.data.images.remove(im)
else:
 s=bpy.context.scene;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exposure;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 for j,f in enumerate(sorted(root.glob('denoised-*.pfm'))):
  d=read_pfm(f);assert np.isfinite(d).all();h,w,_=d.shape;a=np.ones((h,w,4),np.float32);a[:,:,:3]=d
  im=bpy.data.images.new('linear frame',width=w,height=h,alpha=True,float_buffer=True);im.pixels.foreach_set(a.ravel());im.update();im.save_render(str(root/f'denoised-{j:04d}.png'),scene=s);bpy.data.images.remove(im)
 print('BATCH_PNG_COMPLETE',j+1,flush=True)
