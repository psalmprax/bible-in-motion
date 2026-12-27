"""Recreate reviewed crop assets from preserved original AI-generated triptychs."""
import json,pathlib,hashlib,shutil
from PIL import Image
R=pathlib.Path(__file__).parent/'source';manifest=json.load(open(R/'provenance.json'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for row in manifest:
 dst=R/(row['id']+'.png')
 if row['id']=='land':assert sha(dst)==row['asset_sha256'];continue
 src=R/'originals'/row['original'];assert sha(src)==row['original_sha256'];box=row['crop']
 if box is None:shutil.copy2(src,dst)
 else:Image.open(src).convert('RGB').crop(tuple(box)).save(dst)
 assert sha(dst)==row['asset_sha256'],dst
print('Verified',len(manifest),'exact reviewed image plates from original sources.')
