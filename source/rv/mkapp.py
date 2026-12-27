import os,shutil,re,glob
S='/home/claude/bible/pub/';O='/home/claude/rv/app/'
for f in('acts.js','beats.js','chapters.js','plus.js'):shutil.copy(S+f,O+f)
h=open(S+'index.html').read()
shutil.copy('/home/claude/rv/acts2.js',O+'acts2.js');shutil.copy('/home/claude/rv/acts3.js',O+'acts3.js')
def r(a,b,n=1):
    global h
    if a not in h:raise SystemExit('page missing: '+a[:70])
    h=h.replace(a,b,n)
r('<script src="engine.js"></script>','<script src="hd.js"></script><script src="engine.js"></script>');r('<script src="acts.js"></script>','<script src="acts.js"></script><script src="acts3.js"></script><script src="acts2.js"></script>')
r('<title>Bible in Motion</title>','<title>Bible in Motion: Real View</title>')
h=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="The whole Bible as lifelike moving pictures. Pick any of 66 books or a famous story, read it over a realistic scene that changes with every verse, or play it full screen with large captions and a spoken voice. Path-traced deserts, cities, temples, palaces, seas and robed people under real skies, at dawn, noon, sunset and night. In 24 languages, with search, reading plans, notes and a video maker. Also: cinematic Bible, 3D Bible app, animated scripture, Bible film.">',h,1)
r('#day{color:var(--gold)!important;font-weight:600}','#day{color:var(--gold)!important;font-weight:600}#day::before{content:"Real View · "}#great{grid-column:1/-1;background:linear-gradient(100deg,#ffd98a38,#fffaf01c)!important}#gm{position:fixed;inset:0;z-index:8;background:#07090d}#gm iframe{width:100%;height:100%;border:0;display:block}#gmx{position:absolute;z-index:1;top:calc(var(--t) + 26px);right:var(--l);background:#0a1220b0}')
r('</style>','.list .pic{display:flex;flex-direction:column;justify-content:flex-start;align-items:stretch;padding:0 14px 12px;overflow:hidden}.list .pic .th{display:block;aspect-ratio:4/3;margin:0 -14px 10px;background:#0d131b url(art/shelf.webp) 0 0/600% 500%}.list .pic .th.cin{aspect-ratio:3/4;background:#0d131b url(art/cine.webp) 0 0/500% 300%}.list:has(.pic){grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}</style>')
_p=open(O+'plus.js').read();assert 'return{mark,panel' in _p;open(O+'plus.js','w').write(_p.replace('return{mark,panel','return{toast:say_,mark,panel',1))
r("const o=['lib','info','langs'].find","if(e.key=='Escape'&&!$('vox').hidden){e.preventDefault();return voxClose()}const o=['lib','vox','info','langs'].find")
r("if(!E.start())$('sky')","const up_=E.start();if(!up_)$('sky')")
# ---- voices
r("function verse(i){halt();paused=false;v=Math.max(0,i);wi=0;","function verse(i){halt();paused=false;setv(Math.max(0,i));const r=run;tm=setTimeout(()=>{if(r==run&&!(i==0&&voiceHelp()))speak()},i?450:1100)}\nfunction setv(i){v=i;wi=0;")
r("word(0);st.set('at',[P,v]);const r=run;tm=setTimeout(()=>{if(r==run&&!(i==0&&voiceHelp()))speak()},i?450:1100)}","word(0);st.set('at',[P,v])}")
r("function halt(){run++;","function halt(){run++;tHush();")
r("let vs=mute||X?.making?[]:voices(lgOf(L[v])),S=W,n0=from;","const R_=mute||X?.making?null:reader(lgOf(L[v]));if(R_?.nat)return tSay(r,from,R_.nat);let vs=R_?.dev?[R_.dev]:[],S=W,n0=from;")
r("vs=voices('en');if(vs.length){S=J.split(' ')","vs=best('en');if(vs.length){S=J.split(' ')")
r("u.voice=vs.find(x=>/natural|neural|premium|enhanced|siri|google/i.test(x.name))||vs[0];u.lang=u.voice.lang;u.rate=.88;","u.voice=vs[0];u.lang=u.voice.lang;u.rate=RATE()*.93;")
r("st.get('envoice',false)||voices(lang).length)return false;","st.get('envoice',false)||reader(lang))return false;")
r("$('hold').onclick=()=>{paused=!paused;paused?halt():speak()};","$('hold').onclick=()=>{paused=!paused;if(TQ&&TQ.r==run){(paused?NV.pause():NV.resume()).catch(()=>{});return}paused?halt():speak()};")
r("const amb=()=>st.get('amb',true)&&!mute;",open('/home/claude/rv/vox.js').read()+"const amb=()=>st.get('amb',true)&&!mute;")
r('<button class="round" id="mute"','<span id="tslot" style="width:44px;height:44px" hidden></span><button class="round" id="voxb" aria-label="Choose a voice"><svg viewBox="0 0 24 24"><path d="M12 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM4 20c0-3.3 3.6-5.5 8-5.5M17 13v7M14 15.5v2M20 15.5v2"/></svg></button><button class="round" id="mute"')
r('<section id="info" class="sheet" hidden>','<section id="vox" class="sheet" hidden><div><div class="head"><div><h2 id="voxh">Voice</h2><button class="round" id="voxx" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div><p id="voxmsg" role="status" lang="en"></p><div id="voxlist"></div></div></section>\n<section id="info" class="sheet" hidden>')
r('<button class="round" id="pch"','<button class="round" id="voxr" aria-label="Choose a voice"><svg viewBox="0 0 24 24"><path d="M12 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM4 20c0-3.3 3.6-5.5 8-5.5M17 13v7M14 15.5v2M20 15.5v2"/></svg></button><button class="round" id="pch"')
r('<button class="soft" id="size">','<button class="soft" id="voxs">Choose a voice</button><button class="soft" id="size">')
r("$('more').onclick=()=>$('info').hidden=false;","$('more').onclick=()=>$('info').hidden=false;$('voxb').onclick=$('voxr').onclick=voxOpen;$('voxs').onclick=voxOpen;$('voxx').onclick=voxClose;")
r("!$('langs').hidden||!$('mine').hidden)","!$('langs').hidden||!$('mine').hidden||!$('vox').hidden)")
r("</style>","#vox [aria-pressed=true]{outline:2px solid var(--gold)}#voxmsg:empty{display:none}#vox{z-index:7}</style>")
r('<div id="ways">','<div id="ways"><button id="great"><span>Great moments</span><small>13 scenes made by hand</small></button>')
r('<p id="toast"','<section id="gm" aria-label="Great moments" hidden><button class="round" id="gmx" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></section>\n<p id="toast"')
a=h.index('<h3>How the pictures are chosen</h3>');b=h.index('<h3>Sources</h3>');h=h[:a]+'<h3>How the pictures are made</h3><p>Every place, person, animal and object was built in 3D and rendered with real light, once for each direction the light can come from. This app mixes those pictures while you watch, so any verse can play at dawn, noon, sunset, by night or in a storm, without a video. The app reads who speaks, bows, trembles or comes in, and moves the picture at that word.</p><p>Thirty stories are played by actors who face each other, speak, weep and embrace; you find them first on the Stories shelf, and the same scenes return wherever the Bible tells of them again. Thirteen more are directed moment by moment, and thirteen scenes were rendered by hand from first to last under Great moments. The figures are an artist’s impression, not portraits.</p><p>The human figures start from the MakeHuman base body, which its makers placed in the public domain (CC0).</p>'+h[b:]
r("function only(...s){","function only(...s){if(!s.includes('story'))cine();")
r("function setv(i){v=i;","""var CINE={gen:{'7.17':'noah','7.18':'noah','7.19':'noah'},exo:{'3.2':'bush','3.3':'bush','14.22':'redsea','14.29':'redsea'},jos:{'6.20':'jericho'},'1sa':{'17.45':'david','17.46':'david','17.47':'david'},dan:{'3.25':'furnace','6.22':'den'},jon:{'1.17':'jonah','2.1':'jonah','2.2':'jonah'},luk:{'2.7':'birth','23.46':'cross'},mrk:{'4.39':'calm'},mat:{'14.25':'walk','28.5':'tomb','28.6':'tomb'}};var cineK='';
function cine(k){k=k||'';if(k==cineK)return;cineK=k;const S=$('story'),o=[...S.querySelectorAll('.cine')];if(k){const f=document.createElement('iframe');f.className='cine';f.tabIndex=-1;f.setAttribute('aria-hidden','true');f.src='moments.html#'+k+'~bare';S.prepend(f)}o.forEach(f=>{f.style.opacity=0;setTimeout(()=>f.remove(),700)})}
function setv(i){v=i;cine(view=='story'&&!X?.making?CINE[P.b]?.[L[i].c+'.'+L[i].v]:'');""")
r("</style>","#story .cine{position:absolute;inset:0;width:100%;height:100%;border:0;pointer-events:none;transition:opacity .6s;color-scheme:normal}</style>")
r("\n</script></body></html>","\n{const g=document.getElementById('gm'),o=k=>{const f=document.createElement('iframe');f.src='moments.html'+(typeof k=='string'?'#'+k:'');f.title='Great moments';g.append(f);g.hidden=false;document.getElementById('gmx').focus()},x=()=>{g.querySelector('iframe')?.remove();g.hidden=true;document.getElementById('great').focus()};document.getElementById('great').onclick=o;self.filmOpen=o;document.getElementById('gmx').onclick=x;addEventListener('keydown',e=>{if(e.key=='Escape'&&!g.hidden)x()})}\n</script></body></html>") if "\n</script></body></html>" in h else r("</script></body></html>","{const g=document.getElementById('gm'),o=()=>{const f=document.createElement('iframe');f.src='moments.html';f.title='Great moments';g.append(f);g.hidden=false;document.getElementById('gmx').focus()},x=()=>{g.querySelector('iframe')?.remove();g.hidden=true;document.getElementById('great').focus()};document.getElementById('great').onclick=o;document.getElementById('gmx').onclick=x;addEventListener('keydown',e=>{if(e.key=='Escape'&&!g.hidden)x()})}\n</script></body></html>")
r("T={};const text=(b,l)=>(T[l+PK[b]]??=fetch(`text/${l}${PK[b]}.json`","T={};const pk=(b,l)=>l=='en'||l=='kj'?PK[b]:'p'+(PK[b]>>1);/* other languages come in five parts */const text=(b,l)=>(T[l+pk(b,l)]??=fetch(`text/${l}${pk(b,l)}.json`")
r("delete T[l+PK[b]]","delete T[l+pk(b,l)]")
r("f=[...Array(10)].map((_,i)=>`text/${lang}${i}.json`)","f=[...Array(5)].map((_,i)=>`text/${lang}p${i}.json`)");r("b.textContent=++n*10+'%'","b.textContent=++n*20+'%'")
r("function shelf(){","const FILMS=[['noah','Noah’s ark','Genesis 7:18'],['bush','The burning bush','Exodus 3:2'],['redsea','The Red Sea','Exodus 14:22'],['jericho','Jericho','Joshua 6:20'],['david','David and Goliath','1 Samuel 17:45'],['furnace','The fiery furnace','Daniel 3:25'],['den','Daniel and the lions','Daniel 6:22'],['jonah','Jonah','Jonah 1:17'],['birth','The birth of Jesus','Luke 2:7'],['calm','The storm made calm','Mark 4:39'],['walk','Walking on the water','Matthew 14:25'],['cross','The cross','Luke 23:46'],['tomb','The empty tomb','Matthew 28:6']];const ACTED=['gen 2:4-25','gen 4:1-16','gen 22:1-18','gen 37:1-36','gen 45:1-15','exo 5:1-9|Moses before Pharaoh','exo 7:8-13|The rods become serpents','rut 1','rut 2','1ki 18:20-39','est 5:1-8','est 7','dan 5','1sa 17|David and Goliath','gen 8|Noah','luk 2|Christmas','luk 10|The Good Samaritan','jhn 20|The empty tomb','jon 4|Jonah under the gourd','gen 7|Noah and the ark','gen 28|Jacob and the ladder','mrk 4|Jesus calms the storm','dan 6|Daniel and the lions','mat 14|Walking on the water','luk 19|Zacchaeus','luk 15:11-32','mat 26:17-30','luk 22:14-23|This do in remembrance of me','act 2:1-13','act 2:14-41|Peter speaks to the crowd'].map(q=>{const[r,t]=q.split('|');return ALL.find(x=>x.ref==r)||{...parseRef(r),ref:r,title:t||r,g:'',cast:[]}});function shelf(){")
r("$('shelf').replaceChildren(...(tab=='stories'?STORIES.map(","$('shelf').replaceChildren(...(tab=='stories'?[box('Cinematic moments','list',...FILMS.map(([k,t,r],i)=>{const b=document.createElement(`button`),e=document.createElement(`i`),s=document.createElement(`span`),n=document.createElement(`small`);e.className=`th cin`;e.style.backgroundPosition=`${i%5*25}% ${(i/5|0)*50}%`;s.textContent=t;n.textContent=r;b.append(e,s,n);b.className=`pic`;b.onclick=()=>filmOpen(k);return b})),box('Acted stories','list',...ACTED.map((p,i)=>{const b=storyBtn(p),t=document.createElement(`i`);t.className=`th`;t.style.backgroundPosition=`${i%6*20}% ${(i/6|0)*25}%`;b.prepend(t);b.classList.add(`pic`);return b}))].concat(STORIES.map(");r("ALL.filter(x=>x.g==g).map(storyBtn))):[box(tr('ot')","ALL.filter(x=>x.g==g).map(storyBtn)))):[box(tr('ot')")
open(O+'index.html','w').write(h)
t=open('/home/claude/real/w3/index.html').read().replace('Real View: Thirteen Bible Scenes','Great moments').replace("#st{position:absolute;top:max(14px","#st{position:absolute;padding-right:60px;top:max(14px");open(O+'moments.html','w').write(t)
for f in glob.glob('/home/claude/real/w3/*/'):shutil.copytree(f,O+os.path.basename(f[:-1]),dirs_exist_ok=True)
import json
shutil.rmtree(O+'text',ignore_errors=True);os.makedirs(O+'text')
for f in glob.glob(S+'text/*.json'):
    n=os.path.basename(f)[:-5]
    if n[:2] in('en','kj') or not n[-1].isdigit():shutil.copy(f,O+'text/');continue
    l,k=n[:-1],int(n[-1])
    if k%2:continue
    d=json.load(open(f));d.update(json.load(open(f'{S}text/{l}{k+1}.json')));json.dump(d,open(f'{O}text/{l}p{k>>1}.json','w'),ensure_ascii=False,separators=(',',':'))
# i18n merged: menu words of six languages to a file; Great moments: one list for all thirteen
shutil.rmtree(O+'i18n',ignore_errors=True);os.makedirs(O+'i18n');LL=sorted(os.path.basename(f)[:-5] for f in glob.glob(S+'i18n/*.json'));GR={}
for i in range(0,len(LL),3):
    json.dump({l:json.load(open(f'{S}i18n/{l}.json')) for l in LL[i:i+3]},open(f'{O}i18n/{i//3}.json','w'),ensure_ascii=False,separators=(',',':'))
    for l in LL[i:i+3]:GR[l]=i//3
h=open(O+'index.html').read();a="await(await fetch('i18n/'+l+'.json')).json()"
if a not in h:raise SystemExit('i18n loader')
h=h.replace(a,"(await(await fetch('i18n/'+"+json.dumps(GR,separators=(',',':'))+"[l]+'.json')).json())[l]");open(O+'index.html','w').write(h)

t=open(O+'moments.html').read();MT={}
for a,b in(("const C={};const load=","const C={};let MT;const load="),("m=await(await fetch(k+'/meta.json')).json()","m=(await(MT??=fetch('moments.json').then(r=>r.json())))[k]"),("$('old').src=id+'/old.webp';",""),('id="cmp" aria-pressed','id="cmp" style="display:none" aria-pressed')):
    if a not in t:raise SystemExit('moments: '+a)
    t=t.replace(a,b)
def q(x,y):
    global t
    if x not in t:raise SystemExit('moments patch: '+x[:60])
    t=t.replace(x,y,1)
q("cv=$('c'),gl=cv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'low-power'});if(!gl){$('cap').textContent='This browser cannot show the scenes.';return}","cv=$('c');let no3=false;try{no3=sessionStorage.getItem('no3d')=='1'}catch{}const gl=no3?null:cv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'low-power'}),D2=!gl,cx2=D2?cv.getContext('2d'):null;if(gl)cv.addEventListener('webglcontextlost',()=>{try{sessionStorage.setItem('no3d','1')}catch{}location.reload()});")
q("t=gl.createTexture();gl.bindTexture","t=D2?im:gl.createTexture();if(D2)return im;gl.bindTexture")
q("const P=comp(make(m));","const P=D2?null:comp(make(m));")
q("s.T.forEach(t=>gl.deleteTexture(t));gl.deleteProgram(s.P)","if(D2)return s.T.forEach(t=>t.close?.());s.T.forEach(t=>gl.deleteTexture(t));gl.deleteProgram(s.P)")
q("(async()=>{const $=i=>document.getElementById(i),","(async()=>{const bare=location.hash.endsWith('~bare');if(bare)document.documentElement.className='bare';const $=i=>document.getElementById(i),")
q("location.hash.slice(1)","location.hash.slice(1).split('~')[0]")
q('<div id="stage">','<canvas id="bk" width="40" height="24"></canvas><div id="stage">')
q("step(calm.matches?0:s);draw();","step(calm.matches?0:s);draw();if(bare&&cur&&innerWidth/innerHeight>.7&&(bn_++%12==0||bn_<4)){const cw=cv.width,ch=cv.height,q=Math.max(1,20*(1-cv.clientWidth/innerWidth/1.16));bk.drawImage(cv,0,0,cw*.09,ch,0,0,q+3,24);bk.drawImage(cv,cw*.91,0,cw*.09,ch,37-q,0,q+3,24);bk.drawImage(cv,cw*.09,0,cw*.82,ch,q+3,0,34-2*q,24);$('bk').style.opacity=$('stage').classList.contains('in')?1:0}")
q("document.hidden)return;","document.hidden||t-last<27)return;")
q("const loop=t=>","let bn_=0;const bk=$('bk').getContext('2d');const loop=t=>")
q("load((n+1)%SC.length).catch(()=>{});try{","if(bare)return;load((n+1)%SC.length).catch(()=>{});try{")
q("</style>",".bare,.bare body{background:none}.bare #ui,.bare #cap,.bare #st,.bare #fade{display:none}#bk{display:none}.bare #bk{display:block;position:fixed;inset:-8%;width:116%;height:116%;object-fit:fill;filter:blur(26px) brightness(.88);opacity:0;transition:opacity .9s}.bare #stage{opacity:0;transition:opacity .9s}.bare #stage.in{opacity:1}.bare body::after{content:'';position:fixed;inset:45% 0 0;background:linear-gradient(#05070a00,#05070acc)}@media(min-aspect-ratio:7/10){.bare #stage{max-width:calc(100dvh*.75);-webkit-mask:linear-gradient(90deg,#0000,#000 16% 84%,#0000);mask:linear-gradient(90deg,#0000,#000 16% 84%,#0000)}}</style>")
q("tex=async(u,g)=>{const r=await fetch(u);if(!r.ok)throw Error(u);const im=await createImageBitmap(await r.blob(),{","tex=async(k,q,g,B)=>{const b=await(B[q[0]]??=fetch(k+'/'+q[0]+'.webp').then(r=>{if(!r.ok)throw Error(k);return r.blob()})),im=await createImageBitmap(b,q[1],q[2],q[3],q[4],{")
q("N.map(n=>tex(k+'/'+n+'.webp',/figa|mz/.test(n)))","N.map(n=>tex(k,m.at[n],/figa|mz/.test(n),FB))")
q("const T=await Promise.all(N","const FB={},T=await Promise.all(N")
q("const draw=()=>{if(!cur)return;",open('/home/claude/rv/film2d.js').read()+open('/home/claude/rv/shot2d.js').read()+"const draw=()=>{if(!cur)return;if(cur.shot)return draw3();if(D2)return draw2();")
q("cx2=D2?cv.getContext('2d'):null","c3=document.createElement('canvas'),cx2=(D2?cv:c3).getContext('2d')")
q("const f1=x=>","const f1=x=>")
q("const load=i=>C[i]??=(async()=>{const k=SC[i][0],","const load=i=>C[i]??=(async()=>{if(SC[i][4])return loadShot(SC[i][4]);const k=SC[i][0],")
q("p.then(s=>{if(D2)","p.then(s=>{if(s.shot)return s.P.close?.();if(D2)")
q("cur=s;F=0;const[id,t,v,r]=SC[n];","cur=s;s.t0=T;F=0;if(s.shot&&!bare)sayText(SC[n][2]);else VQ=[];if(!D2){c3.width=cv.width;c3.height=cv.height;c3.style.display=s.shot?'':'none'}const[id,t,v,r]=SC[n];")
q("cv.width=Math.min(720,cv.clientWidth*d)|0","cv.width=Math.min(cv.clientWidth>cv.clientHeight*.7?1080:720,cv.clientWidth*d)*(cur?.shot?QL:1)|0")
q("draw();$('stage').classList.add('in')","$('stage').classList.toggle('w',!!s.shot);size();if(!D2){c3.width=cv.width;c3.height=cv.height}draw();$('stage').classList.add('in')")
q("</style>","#stage.w{max-width:calc(100dvh*1.1)}#dots{display:none}#cap{z-index:3;bottom:calc(74px + env(safe-area-inset-bottom))!important;font-size:clamp(17px,4.6vw,24px)!important}#ui{padding-top:150px;pointer-events:none}#ui button{pointer-events:auto}</style>")
q("$('s2').textContent=(s.m.kb/1024).toFixed(1)+' MB'","$('s2').textContent=(n+1)+' / '+SC.length")
q("SC.forEach((s,i)=>{const b=","if(!D2)cv.after(c3);await(async()=>{const j=await(MT??=fetch('moments.json').then(r=>r.json())),BN=j.books,ref=s=>BN[s[0]]+' '+s[1]+':'+s[2],Z=j.shots.map(s=>[s[0]+'-'+s[1]+'-'+s[2],BN[s[0]]+' '+s[1],s[8],ref(s),{p:s[3],s:s[4],f:s[5]&1,m:s[5]>>1&1,z:s[5]>>2&1,x:s[6],o:s[7],d:s[9]}]),OR=Object.keys(BN),K_=r=>{const m=r.match(/^(.+) (\\d+):(\\d+)$/),b=OR.findIndex(k=>BN[k]==m[1]);return b*1e6+m[2]*1e3+ +m[3]};SC.push(...Z);SC.sort((a,b)=>K_(a[3])-K_(b[3]))})();0&&SC.forEach((s,i)=>{const b=")

open(O+'moments.html','w').write(t)
for f in glob.glob(O+'*/meta.json'):MT[os.path.basename(os.path.dirname(f))]=json.load(open(f));os.remove(f)
for f in glob.glob(O+'*/old.webp'):os.remove(f)
json.dump(MT,open(O+'moments.json','w'),separators=(',',':'));print('app ok',sum(len(x[2]) for x in os.walk(O))-3,'files')
