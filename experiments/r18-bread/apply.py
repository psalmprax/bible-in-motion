from pathlib import Path
import shutil,json,hashlib,os
P=Path(__file__).parent
SRC=Path(os.environ.get('BIBLE_R16_WEB',str(P.parent/'bible-r18-actor/apk/assets/web')))
DST=P/'web'
if not DST.exists(): shutil.copytree(SRC,DST,copy_function=shutil.copy2)
# Existing original source remains byte-for-byte; pilot-only renderer copy.
p=DST/'moments.html';s=(SRC/'moments.html').read_text()
old="let fi=extension&&baseFi?.b"
new="""const photoBread=n==='breadbreak'&&!!extension&&new URLSearchParams(location.search).get('photoBread')==='1';let photoIm=photoBread?await bmp('cinema-r18/h_breadbreak-photo.webp').catch(()=>null):null,photoMid=photoIm?await bmp('cinema-r18/h_breadbreak-photo-mid.webp').catch(()=>null):null;if(photoIm&&!photoMid){photoIm.close?.();photoIm=null}let fi=extension&&baseFi?.b"""
assert s.count(old)==1;s=s.replace(old,new)
old="midIm=fi?.r13?await bmp(fi.r13.file).catch(()=>null):null"
new="midIm=photoMid??(fi?.r13?await bmp(fi.r13.file).catch(()=>null):null)"
assert s.count(old)==2;s=s.replace(old,new,1)
old="im=await bmp('art/h_'+n+'.webp')"
new="im=photoIm??await bmp('art/h_'+n+'.webp')"
assert s.count(old)==1;s=s.replace(old,new)
# Crop only a successfully loaded photographic bread actor; missing-asset fallback identical.
old="A.flow=flow;A.flowExtension";new="A.photoBread=!!photoIm;A.flow=flow;A.flowExtension"
assert s.count(old)==1;s=s.replace(old,new)
p.write_text(s)
q=DST/'cinema-r16.js';t=(SRC/'cinema-r16.js').read_text()
old="const y=A.close?H*(bare?.90:.85)-h:floor*H-h*foot;"
new="const y=A.close?(A.photoBread?H+Math.max(1,H*.004):H*(bare?.90:.85))-h:floor*H-h*foot;"
assert t.count(old)==1;q.write_text(t.replace(old,new))
d=DST/'cinema-r18';d.mkdir(exist_ok=True)
for f in ['h_breadbreak-photo.webp','h_breadbreak-photo-mid.webp']:shutil.copy2(P/('h_breadbreak-v3-mid.webp' if '-mid' in f else 'h_breadbreak-v3.webp'),d/f)
print('source moments SHA',hashlib.sha256((SRC/'moments.html').read_bytes()).hexdigest())
print('overlay moments SHA',hashlib.sha256(p.read_bytes()).hexdigest())
