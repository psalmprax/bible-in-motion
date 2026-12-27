import json,pathlib,sys,numpy as np,hashlib
from PIL import Image
from render_director import Director
R=pathlib.Path(__file__).parent;plan=json.load(open(R/'creation-plan.json'));verses=json.load(open(R/'genesis1-kjv-source.json'))['gen'][0];d=Director(plan,R,verses);checks=0
def check(x,m):
 global checks;checks+=1;assert x,m
check(d.total==936,'936 frame exact timing');check(len(d.shots)==8,'8 shots');check(len(d.cues)==10,'10 cues');check(d.cues[0]['start_frame']==0 and d.cues[-1]['end_frame']==936,'cue coverage');
for i,c in enumerate(d.cues):
 check(c['text']==verses[c['verse']-1] and c['caption'].casefold() in c['text'].casefold(),'exact authorized KJV cue');
 if i:check(d.cues[i-1]['end_frame']==c['start_frame'],'adjacent cues')
for i,s in enumerate(d.shots):
 for k in [0,s.frames//2,s.frames-1]:
  f=d.frame(i,k);check(f.shape==(960,540,3) and np.isfinite(f).all(),'bounded finite RGB');
 if np.any(s.protect>.99):check(np.max((s.mask_water+s.mask_cloud+s.mask_foliage)[s.protect>.99])<.031,'protected subject warp exclusion')
 if i:check(not np.array_equal(d.frame(i-1,d.shots[i-1].frames-1),d.frame(i,0)),'scene boundary changes')
check(len(d.shots[6].sprites)==6,'6 independent gliding layers');check(all(r['velocity'][0]>0 for r,_ in d.shots[6].sprites),'formation trajectory');
# Rigid layer original-pose reconstruction is a separate verification, not a fictional wing simulation.
b=json.load(open(R/'source/bird-layer-receipt.json'));check(b['global_mean_error_codes']<.1,'sprite extraction global pixel reconstruction');check(b['masked_mean_error_codes']<3,'masked reconstruction');
print('PASS',checks,'shot/cue/coordinate/protection/rigid-layer checks')
