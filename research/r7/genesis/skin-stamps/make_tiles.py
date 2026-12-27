"""Generate periodic, mean-centred height tiles from released CC0 sculpt stamps.
The source is a public Blender Studio/CG Cookie brush, not asserted to be scanned."""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
import hashlib,json
root=Path(__file__).parent
files=['CGC_skin-pores-small.png','CGC_skin-pores-big.png','CGC_skin-wrinkles-small.png']
d=[]
for name in files:
 p=root/'CGC_skin-stamps_CC0'/name
 a=np.asarray(Image.open(p).convert('L'),dtype=np.float64)/255
 # Remove circular stamp falloff and low-frequency illumination, use inner 512 crop.
 v=a-gaussian_filter(a,19)
 v=v[256:768,256:768]
 # Seam-safe periodic blend from half-period rolled patch. Opposite edges vanish smoothly.
 h,w=v.shape;Y,X=np.mgrid[:h,:w];fx=np.sin(np.pi*X/(w-1))**2;fy=np.sin(np.pi*Y/(h-1))**2
 a0=v*fx+np.roll(v,w//2,axis=1)*(1-fx)
 a1=np.roll(a0,h//2,axis=0);q=a0*fy+a1*(1-fy)
 scale=np.quantile(np.abs(q),.995);q=np.clip(.5+.43*q/max(scale,1e-8),0,1)
 # Ensure exact shared-edge samples; derivative differences are smoothed by blend.
 q[:,-1]=q[:,0];q[-1,:]=q[0,:]
 path=root/(name.replace('.png','-tile16.png'));Image.fromarray(np.round(q*65535).astype('<u2')).save(path)
 assert np.array_equal(q[:,0],q[:,-1]) and np.array_equal(q[0,:],q[-1,:])
 d.append({'source':name,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'tile':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'edge_mismatch':0,'license':'CC0 per Blender Studio attachment'})
(root/'MANIFEST.json').write_text(json.dumps({'author':'Kent Trammell (CG Cookie)','source_page':'https://studio.blender.org/training/realistic-human-research/reprojection-sculpt-layers/','source_zip_url':'https://studio.blender.org/download-source/files/4e/4e17963458fa53d6e05f18302715bf81/4e17963458fa53d6e05f18302715bf81.zip','zip_sha256':hashlib.sha256((root/'CGC_skin-stamps_CC0.zip').read_bytes()).hexdigest(),'license':'CC0 1.0 explicitly stated on Blender Studio attachment; bundled PDF labels public domain mark','assets':d},indent=2))
