"""Summarize manifest-complete screenshots from render audit, no rating inference."""
import argparse,glob,json,pathlib,statistics,collections
from PIL import Image,ImageDraw
def load(path):
 rows=[json.loads(l)for f in pathlib.Path(path).glob('worker*.jsonl')for l in open(f)];return sorted(rows,key=lambda x:x['i'])
def summarize(rows):
 good=[r for r in rows if 'motion_mae'in r];bad=[r for r in rows if r.get('error') or r.get('errors')]
 return {'attempted':len(rows),'unique':len({r['i']for r in rows}),'rendered_two_frames':len(good),'with_errors':len(bad),'bespoke':sum(not r['shot']for r in good),'composite':sum(r['shot']for r in good),'median_frame_delta_mae':statistics.median(r['motion_mae']for r in good),'min_frame_delta_mae':min(r['motion_mae']for r in good),'median_scene_render_probe_seconds':statistics.median(r['seconds']for r in good),'dark_fraction_over_35_percent':[r['id']for r in good if r['dark_fraction']>.35],'errors':bad}
def sheets(rows,folder,out,prefix):
 w,h=100,178;num=96;out.mkdir(exist_ok=True,parents=True)
 for ix in range(0,len(rows),num):
  part=rows[ix:ix+num];c=Image.new('RGB',(12*w,((len(part)+11)//12)*(h+18)), '#202020');d=ImageDraw.Draw(c)
  for n,r in enumerate(part):
   p=pathlib.Path(folder)/f'{r["i"]:03d}-0.jpg';x=n%12*w;y=n//12*(h+18)
   if p.exists():
    im=Image.open(p);im.thumbnail((w,h));c.paste(im,(x+(w-im.width)//2,y))
   d.text((x+2,y+h),r['id'],fill='white')
  c.save(out/f'{prefix}-{ix//num+1:02d}.jpg',quality=84)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--baseline',required=True);p.add_argument('--candidate');p.add_argument('--output',required=True);a=p.parse_args();out=pathlib.Path(a.output);out.mkdir(exist_ok=True)
 b=load(a.baseline);result={'baseline':summarize(b),'method':'Two deterministic frames, manual clock t=.4/2.2s, 270x480 viewport, 135x240 thumbnails. CPU software renderer; probe time not playback FPS.'};sheets(b,a.baseline,out/'baseline-sheets','baseline')
 (out/'baseline-rows.json').write_text(json.dumps(b,indent=2))
 if a.candidate:
  q=load(a.candidate);result['candidate']=summarize(q);sheets(q,a.candidate,out/'candidate-sheets','candidate');(out/'candidate-rows.json').write_text(json.dumps(q,indent=2))
 (out/'render_audit_summary.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
