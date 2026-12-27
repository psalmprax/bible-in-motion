import argparse,json,hashlib
from pathlib import Path
from motion_checks import verify_native_motion
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args()
 x=a.root/'receipt.json';y=a.root/'motion-receipt.json'
 d=verify_native_motion(json.loads(x.read_text()),json.loads(y.read_text()));d['render_receipt_sha256']=hashlib.sha256(x.read_bytes()).hexdigest();d['decode_receipt_sha256']=hashlib.sha256(y.read_bytes()).hexdigest()
 (a.root/'r10-motion-check.json').write_text(json.dumps(d,indent=2)+'\n');print(d)
