import argparse,json,pathlib,hashlib,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();r=json.loads((a.root/'receipt.json').read_text());frames=r['frames'];assert len({x['frame'] for x in frames})==len(frames);rows=[]
for f in frames:
 path=a.root/f"eden-{f['frame']:04d}.png";assert hashlib.sha256(path.read_bytes()).hexdigest()==f['png_sha256'];im=Image.open(path).convert('RGB');im.load();assert list(im.size)==r['resolution'];rgb=np.asarray(im,np.float32)/255.;lum=rgb@np.array([.2126,.7152,.0722]);rows.append({'frame':f['frame'],'mean_luma':float(lum.mean()),'p05_luma':float(np.quantile(lum,.05)),'p95_luma':float(np.quantile(lum,.95)),'dark_pixel_fraction':float(np.mean(lum<.03)),'bright_pixel_fraction':float(np.mean(lum>.97))})
if len(frames)>1:assert len({f['water_surface_sha256'] for f in frames})==len(frames);assert len({f['png_sha256'] for f in frames})==len(frames);assert len({tuple(f['camera']) for f in frames})==len(frames)
report={'status':'PASS_ENGINEERING_ONLY','rendered_frames':len(frames),'frame_size':r['resolution'],'camera_poses_unique':len({tuple(f['camera']) for f in frames}),'water_geometries_unique':len({f['water_surface_sha256'] for f in frames}),'image_sha256_unique':len({f['png_sha256'] for f in frames}),'rows':rows,'limitations':'Pixel statistics and actual geometry changes do not certify artistic quality or lack of visible temporal artifacts.'}
if (a.root/'denoised.png').exists():
 q=Image.open(a.root/'denoised.png');q.load();assert list(q.size)==r['resolution'];report['denoised_sha256']=hashlib.sha256((a.root/'denoised.png').read_bytes()).hexdigest()
a.out.write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='rows'})
