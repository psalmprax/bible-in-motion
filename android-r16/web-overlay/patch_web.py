"""Add only Android-specific integration over a preserved source tree."""
from pathlib import Path
import shutil,sys
root=Path(sys.argv[1])
overlay=Path(__file__).parent
for name in ("native-host.js","native-host.css"): shutil.copyfile(overlay/name, root/name)
index=root/"index.html"; app=root/"app.js"
s=index.read_text()
# Avoid even attempted network fetch on Android: system fonts are already the terminal fallback.
s=s.replace('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Gentium+Book+Plus:wght@400;700&display=swap">','')
def replace(s,a,b):
 if s.count(a)!=1: raise RuntimeError(f"Expected exactly one occurrence of {a[:80]!r}, found {s.count(a)}")
 return s.replace(a,b)
s=replace(s,'<script src="app.js"></script>','<link rel="stylesheet" href="native-host.css">\n<script src="native-host.js"></script>\n<script src="app.js"></script>')
s=replace(s,'function setv(i){v=i;','function setv(i){v=i;document.dispatchEvent(new Event("bim-playback"));')
s=replace(s,"$('hold').onclick=()=>{paused=!paused;", "$('hold').onclick=()=>{paused=!paused;document.dispatchEvent(new Event('bim-playback'));if(!paused)E.sound(amb());")
s=replace(s,"document.addEventListener('visibilitychange',()=>{if(document.hidden&&view=='story'&&!paused&&!X?.making){paused=true;halt()}});",
"""const nativePlaybackEvent=()=>document.dispatchEvent(new Event('bim-playback'));
const nativePlaybackPause=()=>{if(view=='story'&&!paused&&!X?.making){paused=true;halt();nativePlaybackEvent()}if(view=='story')E.sound(false)};
document.addEventListener('visibilitychange',()=>{if(document.hidden)nativePlaybackPause()});
if(window.AndroidHost){
 window.BIMPausePlayback=nativePlaybackPause;
 window.BIMPlaybackState=()=>({paused,index:v,total:L?.length||0,view});
 const lastNative=()=>{const a=st.get('at',null),p=a?.[0],i=a?.[1];return p&&BOOKS.some(b=>b[0]==p.b&&Number.isInteger(p.c)&&p.c>0&&p.c<=b[2]&&Number.isInteger(p.C)&&p.C>=p.c&&p.C<=b[2]&&Number.isInteger(p.v)&&p.v>0)&&Number.isInteger(i)&&i>=0?a:null};
 window.BIMLastPassage=()=>{const a=lastNative();return a?label(a[0]):''};
 window.BIMResumePassage=()=>{const a=lastNative();if(a)open_(a[0],'read',a[1])};
}""")
s=replace(s,"function verse(i){halt();paused=false;setv", "function verse(i){halt();paused=false;setv")
# Native voice list is asynchronous; on a failed or missing installed voice normal pacing survives.
index.write_text(s)
s=app.read_text()
s=replace(s,"if(F){if(!F.begin(file,blob.type.split(';')[0]))throw 0;for(let i=0;i<blob.size;i+=393216)F.part(await b64(blob.slice(i,i+393216)));const ok=F.end(!!share);if(ok&&!share&&F.down())say_('Saved in Downloads: '+file);if(!ok)say_('This phone could not save the file.');return}",
"""if(F){try{if(blob.size>160*1024*1024)throw Error('File is too large');if(!F.begin(file,blob.type.split(';')[0]))throw Error('Cannot start');for(let i=0;i<blob.size;i+=393216)if(F.part(await b64(blob.slice(i,i+393216)))===false)throw Error('Cannot write');const ok=F.end(!!share);if(ok&&!share&&F.down())say_('Saved in Downloads: '+file);if(!ok)throw Error('Cannot save');}catch(e){F.abort?.();say_(blob.size>160*1024*1024?'Export is too large. Make a shorter video.':'This phone could not save the file.');}return}""")
s=replace(s,"if($('rec').hidden){stopMic();return}","if($('rec').hidden||document.hidden){stopMic();return}")
s=replace(s,"document.addEventListener('visibilitychange',()=>{if(!document.hidden)return;stop('The video stopped because the app was closed. Keep it open next time.');if(rec){rec.keep=false;rec.stop()}});",
"""const pauseRecording=()=>{stop('The video stopped because the app was closed. Keep it open next time.');if(rec&&rec.state!='inactive'){rec.keep=false;rec.stop()}stopMic()};
document.addEventListener('visibilitychange',()=>{if(document.hidden)pauseRecording()});window.addEventListener('bim-native-pause',pauseRecording);""")
s=replace(s,"if(self.AndroidFiles===undefined&&!navigator.mediaDevices?.getUserMedia)","if(!navigator.mediaDevices?.getUserMedia||!self.MediaRecorder)")
s=replace(s,"This browser cannot make videos. Try Chrome, or the Android app.","The browser engine on this device does not support video encoding. You can still make a verse picture.")
app.write_text(s)
