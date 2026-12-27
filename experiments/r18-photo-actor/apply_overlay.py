"""Install R18 opt-in pilot only into a separate exact R16 real-view runtime."""
from pathlib import Path
import argparse,hashlib,shutil
p=Path(__file__).parent
a=argparse.ArgumentParser();a.add_argument("real_view",type=Path);args=a.parse_args();d=args.real_view.resolve()
expected={'moments.html':'e15196da1a68616a67f24e79f8d6e840bb59093fa5c617023db78f1c1b17a314','cinema-r16.js':'0a1e21c9ce59c46438cf9bff6155a5196d1bba0e1ff9d880f844f9176cf390db'}
for f,h in expected.items():assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h,f"Not exact frozen R16 {f}; merge manually"
(d/'r18').mkdir(exist_ok=True)
for f in expected:shutil.copy2(p/'web'/f,d/f)
for f in ('h_sayold-photo.webp','h_sayyoung-photo.webp'):shutil.copy2(p/'web/r18'/f,d/'r18'/f)
print("Opt-in only. Young: moments.html?photoActor=1&framing=1#isa-2-1; old: moments.html?photoActor=1&grounding=1#deu-30-11")
