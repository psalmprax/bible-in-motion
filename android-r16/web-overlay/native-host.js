/* Native Android integration, enabled only when the installed shell provides its bridges. */
(()=>{
'use strict';
if(!window.AndroidHost)return;
document.documentElement.classList.add('native-android');
const bridge=window.AndroidVoice;
if(bridge){
 let active=null,serial=0;
 const synth=new EventTarget();
 const dispatch=(which,extra={})=>{
   const u=active?.utterance;if(!u)return;
   const fn=u['on'+which];if(typeof fn==='function')fn.call(u,extra);
 };
 class Utterance {
   constructor(text=''){this.text=String(text);this.voice=null;this.lang='en';this.rate=1;}
 }
 synth.getVoices=()=>{try{return JSON.parse(bridge.getVoices())}catch{return[]}};
 Object.defineProperties(synth,{speaking:{get:()=>!!active},pending:{get:()=>false},paused:{get:()=>false}});
 synth.cancel=()=>{active=null;bridge.cancel()};
 synth.speak=u=>{
   synth.cancel();const v=u.voice||synth.getVoices().find(v=>v.lang.toLowerCase().startsWith(u.lang.toLowerCase()));
   if(!v){setTimeout(()=>u.onerror?.({error:'voice-unavailable'}),0);return}
   const id=String(++serial);active={id,utterance:u};bridge.speak(id,u.text,v.voiceURI,Number(u.rate)||1);
 };
 window.BIMNativeSpeechEvent=(id,type,offset)=>{
   if(!active||active.id!==String(id))return;
   if(type==='end'||type==='error'){
     const entry=active;active=null;entry.utterance['on'+type]?.({charIndex:offset,error:type==='error'?'device-voice-error':undefined});
   }else dispatch(type,{charIndex:offset});
 };
 window.BIMNativeSpeechRefresh=()=>synth.dispatchEvent(new Event('voiceschanged'));
 try{
   Object.defineProperty(window,'speechSynthesis',{configurable:true,value:synth});
   Object.defineProperty(window,'SpeechSynthesisUtterance',{configurable:true,value:Utterance});
 }catch(e){console.warn('Native speech bridge unavailable',e)}
}
const $=id=>document.getElementById(id);
window.BIMNativeBack=()=>{
 const order=[['out','outx'],['filmw','filmx'],['mk','mkx'],['rec','rx'],['vs','vsx'],['gm','gmx'],['nov','novok'],['vox','voxx'],['mine','[data-x="mine"]'],['info','[data-x="info"]'],['langs','[data-x="langs"]'],['lib','[data-x="lib"]'],['story','quit'],['after','home2'],['reader','back']];
 for(const [panel,control] of order){
   const el=$(panel);if(!el||el.hidden)continue;
   (control.startsWith('[')?document.querySelector(control):$(control))?.click();
   return true;
 }
 return false;
};
window.BIMNativePause=()=>{
 window.BIMPausePlayback?.();window.dispatchEvent(new Event('bim-native-pause'));bridge?.cancel();
};
function launch(){
 const story=$('story'),gm=$('gm'),reader=$('reader'),film=$('filmw'),sheet=$('vox');
 if(!story)return;
 const nav=document.createElement('div');nav.id='native-transport';nav.setAttribute('role','group');nav.setAttribute('aria-label','Playback controls');
 const button=(id,label,fn)=>{
   const b=document.createElement('button');b.type='button';b.id=id;b.className='native-transport-button';b.setAttribute('aria-label',label);b.textContent=label;b.onclick=fn;nav.append(b);return b
 };
 button('native-previous','Previous',()=>$('prev').click());
 const play=button('native-play-pause','Pause',()=>$('hold').click());
 button('native-next','Next',()=>$('next').click());
 const count=document.createElement('small');count.id='native-progress';count.setAttribute('aria-live','off');nav.append(count);story.append(nav);
 // The home screen always offers an explicit return to the last saved location.
 const note=document.createElement('p');note.className='native-offline-banner';note.textContent='OFFLINE EDITION · SCRIPTURE & CINEMA';$('home').prepend(note);
 const resume=document.createElement('button');resume.id='native-resume';resume.className='soft';resume.type='button';resume.hidden=true;resume.onclick=()=>window.BIMResumePassage?.();
 $('home').querySelector('.act')?.after(resume);
 const refresh=()=>{
   const state=window.BIMPlaybackState?.()||{};
   const visible=!story.hidden;
   play.textContent=state.paused?'Play':'Pause';play.setAttribute('aria-label',state.paused?'Resume story':'Pause story');
   count.textContent=visible&&state.total>0?'Verse '+(state.index+1)+' of '+state.total:'';
   $('native-previous').disabled=state.index<=0;
   if(window.BIMLastPassage){
     const last=window.BIMLastPassage();
     resume.hidden=!last;resume.textContent=last?'Continue · '+last:'Continue reading';
   }
 };
 let lastWindow='';
 const update=()=>{
   const panels=['lib','langs','mine','info','vox','vs','mk','rec','out','nov'];
   const modal=panels.some(id=>$(id)&&!$(id).hidden);
   const full=(!story.hidden||!gm?.hidden||!film?.hidden)&&!modal;
   const awake=(!story.hidden||!gm?.hidden||!film?.hidden||!$('rec')?.hidden);
   const key=full+':'+awake;if(key!==lastWindow){lastWindow=key;window.AndroidHost.screen(full,awake)}
   refresh();
 };
 for(const id of ['story','gm','reader','filmw','vox','home','lib','langs','mine','info','vs','mk','rec','out','nov','after']){
   const p=$(id);if(p)new MutationObserver(update).observe(p,{attributes:true,attributeFilter:['hidden']});
 }
 document.addEventListener('bim-playback',refresh);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)window.BIMNativePause();else update()});
 update();
 // Clearly distinguish Android capabilities from browser paths.
 const settings=$('info')?.querySelector('h2');
 if(settings){
   const p=document.createElement('p');p.className='native-device-note';p.textContent='Offline: no Internet permission. Narration uses installed offline voices. Recording requests microphone access only when you tap Record. Downloads and sharing use Android’s own file tools.';settings.parentElement?.parentElement?.after(p);
 }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',launch);else launch();
})();
