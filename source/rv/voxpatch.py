"""the voice chooser, for both editions: apply(html, plus.js text) -> both, changed"""
import re
def apply(h,p):
    m=open('/home/claude/rv/mkapp.py').read();i=m.index("# ---- voices");seg=m[i:];end=seg.index("\nr('<div id=\"ways\">'") if "\nr('<div id=\"ways\">'" in seg else len(seg);box={'h':h}
    def r(a,b,n=1):
        if a not in box['h']:raise SystemExit('voice patch missing: '+a[:70])
        box['h']=box['h'].replace(a,b,n)
    exec(seg[:end],{'r':r,'open':open})
    r("const o=['lib','info','langs'].find","if(e.key=='Escape'&&!$('vox').hidden){e.preventDefault();return voxClose()}const o=['lib','vox','info','langs'].find")
    return box['h'],p.replace('return{mark,panel','return{toast:say_,mark,panel',1)
