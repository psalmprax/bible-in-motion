"""Verify actual native-render frames and end-to-end video decode; no animation interpolation."""
import argparse,pathlib,json,hashlib,subprocess
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
r=json.loads((a.root/'receipt.json').read_text());vr=json.loads((a.root/'verification.json').read_text());n=len(r['frames']);assert n>1 and vr['rendered_frames']==n and vr['water_geometries_unique']==n and vr['camera_poses_unique']==n
frames=sorted(a.root.glob('denoised-*.png'));assert len(frames)==n
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
hashes={}
for i,f in enumerate(frames):
 assert f.name==f'denoised-{i:04d}.png'
 im=Image.open(f);im.load();assert list(im.size)==r['resolution'];hashes[f.name]=sha(f)
assert len(set(hashes.values()))==n
video=a.root/'Eden-R9-motion.mp4'
metadata=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-count_frames','-of','json',str(video)]))['streams'];assert len(metadata)==1 and metadata[0]['codec_type']=='video'
v=metadata[0];assert int(v['nb_read_frames'])==n and [int(v['width']),int(v['height'])]==r['resolution']
num,den=map(int,v['avg_frame_rate'].split('/'));assert num==r['fps']*den
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
d={'status':'PASS_DECODE','path':video.name,'sha256':sha(video),'rendered_frames':n,'decoded_frames':int(v['nb_read_frames']),'resolution':r['resolution'],'fps':r['fps'],'duration_seconds':n/r['fps'],'audio_streams':0,'guide_denoised_frame_hashes':hashes,'camera_poses_unique':vr['camera_poses_unique'],'water_geometries_unique':vr['water_geometries_unique'],'limitations':'Actual native sampled frames, independently denoised, silent; not temporally interpolated. No artistic or temporal flicker guarantee.'};a.out.write_text(json.dumps(d,indent=2)+'\n');print({k:v for k,v in d.items() if k!='guide_denoised_frame_hashes'})
