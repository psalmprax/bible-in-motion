/* ---------- the reading voice: people's recordings first, then the voice the listener chose, then the best the device has ---------- */
const RATE=()=>st.get('vrate',.95),VC={buttery:'Buttery',airy:'Airy',glassy:'Glassy',rounded:'Rounded'},ODD=/^(albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|fred|junior|kathy|ralph|eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i,FINE=/natural|neural|premium|enhanced|siri|google/i;
let NV=null,TL=null,TQ=null,tOff=0,tBad=false,tPos=0,tK=1,trying=false;
/* the languages the natural voices can speak; where the page cannot ask, only English is offered */
const tCan=l=>!!NV&&!tBad&&(TL?TL.includes(l=='tl'&&TL.includes('fil')?'fil':l):l=='en'),tTag=l=>l=='tl'&&TL?.includes('fil')?'fil':l;
const best=l=>voices(l).filter(x=>!ODD.test(x.name)).sort((a,b)=>FINE.test(b.name)-FINE.test(a.name)),picked=l=>st.get('vox',{})[l]||'',pick_=(l,x)=>{const o=st.get('vox',{});o[l]=x;st.set('vox',o)};
/* which voice reads this language now */
function reader(l){const p=picked(l);if(p.startsWith('d:')){const x=voices(l).find(x=>'d:'+x.voiceURI==p);if(x)return{dev:x}}if(tCan(l)&&Date.now()>tOff)return{nat:p.startsWith('c:')?p.slice(2):'buttery'};const x=best(l)[0];return x?{dev:x}:null}
const wsh=W=>{let t=0;const o=W.map(w=>{const a=t;t+=1.4+w.length*.42+(/[.;:?!؟।][”’»]*$/.test(w)?3.4:/[,،][”’»]*$/.test(w)?1.6:0);return a});return{s:o.map(x=>x/t),t}};
async function tInit(){try{NV=await self.claude?.use?.('tts')||null}catch{NV=null}if(!NV)return;try{TL=await NV.languages?.()||null}catch{TL=null}if(TL)TL=TL.map(x=>x.toLowerCase().split('-')[0]);
 NV.onLine(({id})=>{const q=TQ,j=+id;if(!q||q.r!=run||!(j>=0))return;q.now=j;tPos=0;if(j!=v){setv(j);tMore()}});
 NV.onPosition(({ms,id})=>{const q=TQ;if(!q||q.r!=run||+id!=v||paused)return;tPos=ms;const S=q.S?.v==v?q.S:(q.S={v,...wsh(W)}),u=(ms-120)/(S.t*118*tK/RATE());let i=Math.max(wi,q.a?.v==v?q.a.w:0);while(i+1<S.s.length&&S.s[i+1]<=u)i++;if(i!=wi)word(i)});
 NV.onState(({state,reason})=>{if(state!='idle')return;const q=TQ;if(!q||q.r!=run)return;if(reason=='viewer_stopped'||reason=='interrupted'||reason=='time_limit'||reason=='hidden'){paused=true;TQ=null;run++}});
 NV.soundButton?.($('tslot'),{tone:'dark'}).then(on=>{$('tslot').hidden=!on}).catch(()=>{});if(!$('vox').hidden)voxList()}
const tLine=j=>({text:L[j].t.slice(0,2000),id:String(j),language:tTag(lgOf(L[j])),gapBeforeMs:450});
function tDone(q,j){return({playedMs})=>{if(TQ!=q||q.r!=run)return;if(playedMs>1500&&q.S?.v==j&&!q.a)tK=Math.max(.6,Math.min(1.8,playedMs/(q.S.t*118/RATE())*.6+tK*.4));if(j==v&&j>=q.z){word(W.length-1);TQ=null;after(q.r)}}}
function tFail(q){return e=>{if(TQ!=q||q.r!=run)return;const c=e?.code;if(c=='stopped')return;TQ=null;if(c=='not_granted'){tBad=true;return pace(q.r)}if(c=='no_gesture'||c=='busy')return pace(q.r);tOff=Date.now()+Math.max(6e4,e?.retryAfterMs||3e5);if(c=='rate_limited'&&!q.told)X?.toast?.('The natural voices need a short rest. Using this device’s voice for now.');speak()}}
/* one verse is always made ready ahead, so the reading does not stop between verses */
function tMore(){const q=TQ;if(!q||q.r!=run||q.z>v||q.z+1>=L.length)return;const j=q.z+1;if(!(reader(lgOf(L[j]))||{}).nat)return;q.z=j;NV.add([tLine(j)],{voice:q.voice,rate:RATE()}).then(tDone(q,j)).catch(tFail(q))}
function tSay(r,from,voice){const j=v,q=TQ={r,z:j,voice,a:from?{v:j,w:from}:null,now:j};const l=tLine(j);if(from)l.text=W.slice(from).join(' ');if(from){const S=wsh(W);q.S={v:j,...S,s:S.s.map(x=>x-S.s[from])}}
 const go=setTimeout(()=>{if(TQ==q&&q.r==run&&!NV.active()){TQ=null;tOff=Date.now()+6e4;speak()}},9000);NV.speak([l],{voice,rate:RATE()}).then(x=>{clearTimeout(go);tDone(q,j)(x)}).catch(e=>{clearTimeout(go);tFail(q)(e)});tMore()}
const tHush=()=>{if(TQ){TQ=null;NV.stop().catch(()=>{})}};
/* ---- the sheet where a voice is chosen ---- */
const LN=(t,p,on,now)=>{const b=btn(t,p,on);b.onclick=on;b.setAttribute('aria-pressed',!!now);return b},region=c=>{const r=/[-_]([A-Za-z]{2})\b/.exec(c||'')?.[1];if(!r)return'';try{return new Intl.DisplayNames([lang,'en'],{type:'region'}).of(r.toUpperCase())}catch{return r}};
const vname=x=>x.name.replace(/^(Microsoft|Google|com\.apple\.\S*)\s*/i,'').replace(/\s*Online\s*\(Natural\).*$/i,'').replace(/\s*[-–(].*$/,'').trim()||x.name;
let demo=0;async function hear(l,r){const k=++demo;halt();paused=true;try{syn?.cancel();NV?.stop().catch(()=>{})}catch{}let t='';try{t=(await text('jhn',l=='en'?tl():l))[2][15]}catch{return}if(k!=demo)return;
 if(r.nat){try{await NV.speak(t.slice(0,2000),{voice:r.nat,rate:RATE(),language:tTag(l)})}catch(e){if(e.code!='stopped')$('voxmsg').textContent=e.code=='rate_limited'?'The natural voices need a short rest. Try again in a few minutes.':'This voice could not start here.'}return}
 const u=new SpeechSynthesisUtterance(t);u.voice=r.dev;u.lang=r.dev.lang;u.rate=RATE()*.93;syn.speak(u)}
function voxList(){const l=lang,O=$('voxlist'),D=best(l),R=reader(l),K=[],n=LANGS[l][0]==LANGS[l][1]?LANGS[l][0]:LANGS[l][0]+' ('+LANGS[l][1]+')';$('voxmsg').textContent='';
 const nat=x=>LN(x=='any'?LANGS[l][0]:VC[x],'Natural voice',()=>{const w=x=='any'?'buttery':x;pick_(l,'c:'+w);voxList();hear(l,{nat:w})},R?.nat==(x=='any'?R?.nat:x));
 if(tCan(l))K.push(box('Natural voices','list',...(l=='en'?Object.keys(VC).map(nat):[nat('any')])));
 if(D.length)K.push(box('Voices on this device','list',...D.slice(0,24).map(x=>LN(vname(x)+(FINE.test(x.name)?' ★':''),[region(x.lang),FINE.test(x.name)?'better quality':''].filter(Boolean).join(' · '),()=>{pick_(l,'d:'+x.voiceURI);voxList();hear(l,{dev:x})},R?.dev?.voiceURI==x.voiceURI))));
 if(!K.length||!tCan(l)&&!D.some(x=>FINE.test(x.name))){const p=document.createElement('p');p.textContent=K.length?`These are the only voices this device has for ${n}, and they may sound mechanical. You can add better ones in the device’s text-to-speech settings.`:`There is no voice for ${n} on this device yet. The words still move on their own, or you can hear the English instead. You can add a voice in the device’s text-to-speech settings, or record your own under My voice.`;K.push(p);if(!K[1]&&!D.length)K.push(box('','act',Object.assign(document.createElement('button'),{className:'soft',textContent:tr('voiceen')+': '+tr(st.get('envoice',false)?'on':'off'),onclick(){st.set('envoice',!st.get('envoice',false));vb();voxList()}})))}
 K.push(box('Speed','act',...[['Slow',.8],['Calm',.95],['Normal',1.05],['Fast',1.25]].map(([t,r])=>{const b=Object.assign(document.createElement('button'),{className:'soft',textContent:t,onclick(){st.set('vrate',r);voxList();const q=reader(l);if(q)hear(l,q)}});b.setAttribute('aria-pressed',RATE()==r);return b})));
 $('voxh').textContent='Voice · '+LANGS[l][0];O.replaceChildren(...K);for(const b of O.querySelectorAll('small,p,h3'))b.lang='en'}
let wasOn=false;function voxOpen(){wasOn=view=='story'&&!paused;halt();if(view=='story')paused=true;$('vox').hidden=false;voxList();$('vox').scrollTop=0}
function voxClose(){demo++;try{syn?.cancel();NV?.stop().catch(()=>{})}catch{}$('vox').hidden=true;if(view=='story'&&wasOn){paused=false;speak()}}
try{syn?.addEventListener?.('voiceschanged',()=>{if(!$('vox').hidden)voxList()})}catch{}
tInit();
