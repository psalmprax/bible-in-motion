"""cinepatch.py: the app's own page learns the cinematic scenes: a tab with all of them, and stories that show them."""
O='/home/claude/rv/app/';h=open(O+'index.html').read()
def r(a,b,n=1):
    global h
    if h.count(a)<1:raise SystemExit('cinepatch: '+a[:80])
    h=h.replace(a,b,n)
r('<span>Great moments</span><small>13 scenes made by hand</small>','<span>Cinematic scenes</span><small id="ncin">Every one plays in 3D light</small>')
r('aria-label="Browse by"><button data-lib="stories"','aria-label="Browse by"><button data-lib="cine">Cinematic</button><button data-lib="stories"')
r("document.getElementById('great').onclick=o;","document.getElementById('great').onclick=()=>self.libOpen('cine');")
i=h.index("[box('Cinematic moments','list',");j=h.index("box('Acted stories','list',",i);h=h[:i]+'['+h[j:]
r("function shelf(){","""/* all cinematic scenes, by book */
let MJ=null;const mjp=fetch('moments.json').then(r=>r.json()).then(j=>{MJ=j;const n=j.shots.length+FILMS.length;$('ncin').textContent=n+' scenes';j.at={};for(const s of j.shots)(j.at[s[0]+'.'+s[1]+'|'+(/^say(?!s?on)/.test(s[4])&&s[4]!='sonsay'?'elijahcall':s[4])]??=[]).push(s[2]);return j}).catch(()=>{});
function cineShelf(q=''){if(!MJ){$('shelf').textContent='Loading…';mjp.then(()=>tab=='cine'&&cineShelf(q));return}const O_=BOOKS.map(b=>b[0]),F_=FILMS.map(([k,t,r])=>{const m=r.match(/^(.+) (\\d+):(\\d+)$/),b=BOOKS.find(x=>x[1]==m[1])[0];return[b,+m[2],+m[3],t,k]}),A_=[...MJ.shots.map((s,i)=>[s[0],s[1],s[2],s[8],s[0]+'-'+s[1]+'-'+s[2],i+13]),...F_.map((f,i)=>[...f,i])].sort((a,b)=>O_.indexOf(a[0])-O_.indexOf(b[0])||a[1]-b[1]||a[2]-b[2]);
 const G={};for(const a of A_){const ref=bn(a[0])+' '+a[1]+':'+a[2];if(q&&!(ref+' '+a[3]).toLowerCase().includes(q))continue;(G[a[0]]??=[]).push(a)}const M_=['is','ib'];$('shelf').replaceChildren(...Object.keys(G).map(b=>box(bn(b)+' · '+G[b].length,'list cinl',...G[b].map(a=>{const c=document.createElement('button'),e=document.createElement('i'),s=document.createElement('span'),n=document.createElement('small');e.className='th cin';e.style.backgroundPosition=`${a[5]%24/23*100}% ${(a[5]/24|0)/23*100}%`;s.textContent=a[3];n.textContent=bn(a[0])+' '+a[1]+':'+a[2];c.append(e,n,s);c.className='pic';c.onclick=()=>filmOpen(a[4]);return c}))));if(!Object.keys(G).length)$('shelf').textContent='No cinematic scene for that yet.'}
function shelf(){if(tab=='cine')return cineShelf($('find').value.trim().toLowerCase());""")
r("const lib=t=>{tab=t;","const lib=self.libOpen=t=>{tab=t;document.querySelectorAll('#lib [data-lib]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lib==t));")
r("cine(view=='story'&&!X?.making?CINE[P.b]?.[L[i].c+'.'+L[i].v]:'');","")
r("look(v);E.shot(v);","look(v);E.shot(v);cineNow();")
r("bk=k;E.show(ZB[k][1])","bk=k;E.show(ZB[k][1]);cineNow()")
r("function word(i){","function word(i){if(view=='story'&&i)for(const f of document.querySelectorAll('#story .cine'))f.contentWindow?.postMessage({w:W[Math.min(i,W.length-1)]},'*');/*cw_*/")
r("function setv(i){","""function cineNow(){if(view!='story'||X?.making)return cine();const c=L[v].c,n=L[v].v,f=CINE[P.b]?.[c+'.'+n];if(f)return cine(f);const s=MJ&&Z[v]?.[bk]?.[1]?.s;let k='';for(const w in s||{}){const V=MJ.at[P.b+'.'+c+'|'+w];if(V){k=P.b+'-'+c+'-'+V.reduce((a,b)=>Math.abs(b-n)<Math.abs(a-n)?b:a);break}}cine(k)}
addEventListener('message',e=>{if(e.data!='cine-in')return;const A=[...$('story').querySelectorAll('.cine')],i=A.findIndex(f=>f.contentWindow==e.source);if(i>=0)A.slice(i+1).forEach(f=>{f.style.opacity=0;setTimeout(()=>f.remove(),900)})});
function setv(i){""")
r("S.prepend(f)}o.forEach(f=>{f.style.opacity=0;setTimeout(()=>f.remove(),700)})}","S.prepend(f);/* the last picture stays until the new one is ready */o.forEach((x,j)=>j?x.remove():setTimeout(()=>x.remove(),6000))}else o.forEach(f=>{f.style.opacity=0;setTimeout(()=>f.remove(),700)})}")
r("0 0/500% 300%}","0 0/2400% 2400%}.cinl .pic{padding-bottom:12px}.cinl .pic span{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font-size:13.5px;line-height:1.35}.cinl .pic small{color:#ffd98a;margin-bottom:4px}")
open(O+'index.html','w').write(h)
t=open(O+'moments.html').read();a="draw();$('stage').classList.add('in')"
if a not in t:raise SystemExit('cinepatch in')
t=t.replace(a,a+";if(bare)parent.postMessage('cine-in','*')");t=t.replace("window.film={step,","window.film={get cur(){return cur},step,");t=t.replace("if(s.shot)return s.P.close?.();","if(s.shot){s.A.dispose?.();return s.P.close?.()}");open(O+'moments.html','w').write(t)
