"""Converts Blender linear EXR passes to/from OIDN's float PFM interface."""
import sys,bpy,numpy as np
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
mode=args[0];root=Path(args[1]).resolve();out=Path(args[2]).resolve() if len(args)>2 else root/'denoised.png'
def write_pfm(path,x):
 h,w,c=x.shape
 with open(path,'wb') as f:f.write(f'PF\n{w} {h}\n-1.0\n'.encode());f.write(np.asarray(x,dtype='<f4').tobytes())
def read_pfm(path):
 with open(path,'rb') as f:
  assert f.readline().strip()==b'PF';w,h=map(int,f.readline().split());scale=float(f.readline());d=np.fromfile(f,dtype='<f4' if scale<0 else '>f4').reshape(h,w,3);return d
if mode=='export':
 for ch in ('beauty','albedo','normal'):
  files=sorted(root.glob(ch+'-*.exr'));assert len(files)==1,files
  im=bpy.data.images.load(str(files[0]),check_existing=False);w,h=map(int,im.size);a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3];assert np.isfinite(a).all();write_pfm(root/(ch+'.pfm'),a);print(ch,w,h,float(a.min()),float(a.max()),flush=True)
else:
 d=read_pfm(root/'denoised.pfm');assert np.isfinite(d).all();h,w,_=d.shape;a=np.ones((h,w,4),np.float32);a[:,:,:3]=d
 im=bpy.data.images.new('Denoised scene-linear RGB',width=w,height=h,alpha=True,float_buffer=True);im.pixels.foreach_set(a.ravel());im.update()
 s=bpy.context.scene;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.12;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';im.save_render(str(out),scene=s);print('SAVED',out,w,h,flush=True)
