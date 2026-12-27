"""Encode actual sampled comparisons; no generated in-between frames or music."""
import argparse,hashlib,json,pathlib,subprocess,tempfile
from PIL import Image,ImageDraw,ImageFont
p=argparse.ArgumentParser();p.add_argument('root',type=pathlib.Path);a=p.parse_args();root=a.root;images=sorted((root/'comparison-frames').glob('frame-*.png'));assert len(images)==13 and len({hashlib.sha256(x.read_bytes()).hexdigest() for x in images})==13
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
with tempfile.TemporaryDirectory() as d:
 d=pathlib.Path(d)
 for i,f in enumerate(images):
  raw=Image.open(f).convert('RGB');assert raw.size==(720,480);picture=Image.new('RGB',(720,540),(18,20,23));picture.paste(raw,(0,32));draw=ImageDraw.Draw(picture);draw.text((180,8),'Rigged fabric',font=font,fill='white',anchor='mt');draw.text((540,8),'Simulated fabric',font=font,fill='white',anchor='mt');draw.text((360,517),'R7 cloth-motion study · actual 3D geometry · same pose',font=small,fill=(220,220,220),anchor='mt');picture.save(d/f'{i:03d}.png')
  if i==10:picture.save(root/'Cloth-R7-comparison.png')
 video=root/'Cloth-R7-motion-study.mp4';subprocess.run(['ffmpeg','-v','error','-y','-framerate','8','-i',str(d/'%03d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart','-an',str(video)],check=True)
subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],check=True);probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]));assert len(probe['streams'])==1 and int(probe['streams'][0]['nb_frames'])==13;r={'status':'PASS','frames':13,'sampled_solver_frames':36,'fps':8,'duration_seconds':float(probe['format']['duration']),'resolution':[720,540],'audio':False,'video_sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'source_frames_sha256':[hashlib.sha256(x.read_bytes()).hexdigest() for x in images]};(root/'video-receipt.json').write_text(json.dumps(r,indent=2)+'\n');print(r['status'],r['duration_seconds'])
