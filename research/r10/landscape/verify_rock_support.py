import argparse,json,hashlib
from pathlib import Path
from rock_support_checks import verify_support
def main():
 p=argparse.ArgumentParser();p.add_argument('--receipt',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 d=verify_support(json.loads(a.receipt.read_text()));d['source_receipt_sha256']=hashlib.sha256(a.receipt.read_bytes()).hexdigest()
 a.out.write_text(json.dumps(d,indent=2)+'\n');print(d)
if __name__=='__main__':main()
