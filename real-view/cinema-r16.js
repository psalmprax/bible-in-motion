/* R16 cinematic director. New generated photographic 2D plates/mattes; original
 * actor atlases and authored scripture retained. No remote assets. The module
 * is a distinct default route, not a universal film-quality/3D claim. */
const CinemaR16=(()=>{
 'use strict';
 const IDS=['noah','bush','redsea','jericho','david','furnace','den','jonah','birth','calm','walk','cross','tomb'];
 const clamp=(a,b,x)=>Math.min(b,Math.max(a,x)),ease=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
 const enabled=()=>!new URLSearchParams(location.search).has('classic')&&!location.hash.includes('~classic');
 const root='cinema-r16/',slug=x=>typeof x==='string'&&/^[a-z0-9_-]+$/.test(x);
 let metadata,flowMeta;const actorFlow=async n=>{const j=await(flowMeta??=fetch(root+'actor-flow-overlay.json').then(r=>r.ok?r.json():{}).catch(()=>({})));const x=(j.actors||j)[n];return x&&typeof x.file==='string'&&/^cinema-r16\/motion\/[a-z0-9_-]+\.webp$/.test(x.file)&&Number.isInteger(x.my)&&x.my>=0?x:null};const getMeta=()=>metadata??=fetch(root+'plate-profiles.json').then(r=>r.ok?r.json():{}).catch(()=>({}));
 const photo=async path=>{const r=await fetch(path);if(!r.ok)throw Error(path);return createImageBitmap(await r.blob())};
 const profiles={
  action:{name:'action',duration:8,zoom:.063,drift:.032,body:.68,close:.74,width:.92,foot:.82,shadow:.22,motion:'urgent'},
  sacred:{name:'sacred',duration:13,zoom:.033,drift:.012,body:.67,close:.73,width:.86,foot:.82,shadow:.14,motion:'reverent'},
  intimacy:{name:'intimacy',duration:12,zoom:.045,drift:.017,body:.74,close:.81,width:.88,foot:.84,shadow:.14,motion:'intimate'},
  dialogue:{name:'dialogue',duration:11,zoom:.037,drift:.016,body:.69,close:.77,width:.86,foot:.83,shadow:.16,motion:'conversation'},
  travel:{name:'travel',duration:10,zoom:.037,drift:.055,body:.62,close:.71,width:.83,foot:.82,shadow:.18,motion:'tracking'},
  crowd:{name:'crowd',duration:11,zoom:.030,drift:.030,body:.62,close:.72,width:.93,foot:.82,shadow:.16,motion:'establishing'},
  narrative:{name:'narrative',duration:11,zoom:.040,drift:.022,body:.69,close:.75,width:.90,foot:.82,shadow:.17,motion:'observational'}
 };
 // Based on the existing authored actor/action and verse semantics, not arbitrary IDs.
 function classify(actor='',caption='',plate=''){
  const a=actor.toLowerCase(),v=caption.toLowerCase();
  if(/strike|davidrun|baaldance|fall|strip|liondens|runembrace|kingrage|fight|slay|attack|seize/.test(a)||/smote|battle|sword|slew|fled|fell down flat/.test(v)&&!(/said|spake/.test(v)))return 'action';
  if(/manger|nativity|birth|embrace|kiss|weep|lament|ruthvow|abembrace|child/.test(a)||/kissed|embraced|wept/.test(v))return 'intimacy';
  if(/pray|psalm|angel|altar|abraise|breadbreak|supper|emptytomb|worship|noahrainbow|elijahcall/.test(a)||/prayed|worshipped|blessed the lord|gave thanks/.test(v))return 'sacred';
  if(/walk|ride|lead|march|journey|trail|travel|shepherd|road/.test(a)||/journeyed|went forth|went up|departed/.test(v))return 'travel';
  if(/crowd|army|upperroom|group|flock|hosts/.test(a)||/multitude|congregation|all the people/.test(v)||plate==='battle_eve')return 'crowd';
  if(/say|speak|ask|talk|teacher|king|father|phar|peter|paul|prophet|josegypt/.test(a)||/said|spake|answered|asked/.test(v))return 'dialogue';
  return 'narrative';
 }
 const environment=plate=>{const p=plate.split('_')[0];return /river|shore/.test(p)?'water':/garden|pasture|field/.test(p)?'vegetation':/mount|desert|road|camp|battle/.test(p)?'landscape':/palace|prison|room|temple|street|gate|ruins/.test(p)?'built':p==='heaven'?'vision':'landscape'};
 function cleanMeta(raw,m,p){const q=raw||{},number=(v,d)=>Number.isFinite(v)?clamp(.05,.95,v):d,polys=v=>Array.isArray(v)?v.filter(a=>Array.isArray(a)&&a.length>=3&&a.every(k=>Array.isArray(k)&&k.length===2&&k.every(x=>Number.isFinite(x)&&x>=0&&x<=1))):[];
  return {ground:number(q.ground,m?.foot??.80),horizon:number(q.horizon,m?.hy??.50),focal:number(q.focal,.50),light:['l','r','b'].includes(q.light)?q.light:(m?.ld||'b'),tone:['day','eve','night','fire','storm','heaven'].includes(q.tone)?q.tone:(m?.lt||'day'),foreground:polys(q.foreground),water:polys(q.water),fire:Array.isArray(q.fire)?q.fire.filter(a=>a.length===3&&a.every(x=>Number.isFinite(x)&&x>=0&&x<=1)):[],environment:q.environment||environment(p),assetQuality:q.assetQuality||'new original generated matte'};
 }
 const bespokeProfiles={
  noah:{motion:'storm',duration:12,zoom:.045,drift:.026,water:[[[0,.61],[1,.61],[1,1],[0,1]]],protect:[[[.27,.20],[.79,.20],[.79,.80],[.27,.80]]],rain:.75},
  bush:{motion:'fire-revelation',duration:13,zoom:.041,drift:.016,fire:true,dust:.18},
  redsea:{motion:'water-corridor',duration:12,zoom:.055,drift:.020,water:[[[0,.13],[.23,.20],[.28,.80],[0,1]],[[.76,.18],[1,.12],[1,1],[.72,.80]]],protect:[[[.31,.12],[.69,.12],[.69,1],[.31,1]]],mist:.30},
  jericho:{motion:'dust-and-rubble',duration:10,zoom:.041,drift:.025,dust:.48},
  david:{motion:'dramatic-confrontation',duration:9,zoom:.063,drift:.029,dust:.23},
  furnace:{motion:'fire-volume',duration:12,zoom:.038,drift:.014,fire:true,dust:.10},
  den:{motion:'silent-cave',duration:13,zoom:.031,drift:.013,motes:.36},
  jonah:{motion:'underwater',duration:12,zoom:.047,drift:.020,bubbles:.6,deep:true},
  birth:{motion:'intimate-birth',duration:14,zoom:.035,drift:.011,motes:.25,warm:true},
  calm:{motion:'storm-to-rest',duration:12,zoom:.039,drift:.019,water:[[[0,.56],[1,.56],[1,1],[0,1]]],protect:[[[.24,.18],[.80,.18],[.80,.79],[.24,.79]]],rain:.55,calm:true},
  walk:{motion:'water-walk',duration:12,zoom:.040,drift:.018,water:[[[0,.56],[1,.56],[1,1],[0,1]]],protect:[[[.25,.12],[.75,.12],[.75,.86],[.25,.86]]],mist:.12},
  cross:{motion:'respectful-witness',duration:15,zoom:.025,drift:.009,motes:.09},
  tomb:{motion:'light-revelation',duration:14,zoom:.034,drift:.013,motes:.32,warm:true}
 };
 async function composite(shot,oldMeta,id,caption){if(!enabled()||!slug(shot.p))return null;const path=root+'plates/'+shot.p+'.webp';try{const [im,m]=await Promise.all([photo(path),getMeta()]);return {kind:'composite',id,plateId:shot.p,actor:shot.s,profileId:classify(shot.s,caption,shot.p),assetPath:path,im,meta:cleanMeta(m.plates?.[shot.p],oldMeta,shot.p)}}catch(e){return null}}
 async function bespoke(id){if(!enabled()||!IDS.includes(id))return null;const path=root+'bespoke/'+id+'.webp';try{const [im,m]=await Promise.all([photo(path),getMeta()]);const p=bespokeProfiles[id],q=cleanMeta(m.bespoke?.[id],{},id);return {kind:'bespoke',id,profileId:p.motion,assetPath:path,im,profile:{...p,...(m.bespoke?.[id]||{})},meta:q}}catch(e){return null}}
 const cv=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a};
 function pathPoly(g,poly,X,Y){g.beginPath();poly.forEach(([u,v],i)=>i?g.lineTo(X(u),Y(v)):g.moveTo(X(u),Y(v)));g.closePath()}
 function optionalClip(g,polys,X,Y){g.beginPath();for(const poly of polys){poly.forEach(([u,v],i)=>i?g.lineTo(X(u),Y(v)):g.moveTo(X(u),Y(v)));g.closePath()}g.clip()}
 // Background retains its authored grade. The tiny sampled plate is used only
 // to determine a restrained reflected colour on the actor, never to recolour the whole frame.
 function plateSamples(r){if(r.samples)return r.samples;const c=cv(32,32),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(r.im,0,0,32,32);return r.samples=g.getImageData(0,0,32,32).data}
 function samplePlate(r,u,v){const d=plateSamples(r),i=clamp(0,31,Math.round(u*31)),j=clamp(0,31,Math.round(v*31)),a=[0,0,0];let n=0;for(let y=Math.max(0,j-2);y<=Math.min(31,j+2);y++)for(let x=Math.max(0,i-2);x<=Math.min(31,i+2);x++){const k=(y*32+x)*4;a[0]+=d[k];a[1]+=d[k+1];a[2]+=d[k+2];n++}return a.map(x=>Math.round(x/n))}
 function projection(r,W,H,z,groundY,pan,actorX,mirror,wide){const im=r.im,m=r.meta,q=Math.max(W/im.width,H/im.height)*z,w=im.width*q,h=im.height*q;let x=W*(.5+pan)-(m.focal+(actorX/W-.5)*.11)*w,y=groundY*H-m.ground*h;x=clamp(W-w,0,x);y=clamp(H-h,0,y);return {q,w,h,x,y,mirror,X:u=>x+u*w,Y:v=>y+v*h}}
 function drawPlate(g,r,B,close){g.save();if(B.mirror){g.translate(g.canvas.width,0);g.scale(-1,1)}let im=r.im;if(close){if(!r.soft){const s=cv(Math.min(im.width,560),Math.round(Math.min(im.width,560)*im.height/im.width));s.getContext('2d').drawImage(im,0,0,s.width,s.height);r.soft=s}im=r.soft}g.drawImage(im,B.x,B.y,B.w,B.h);g.restore()}
 function feet(A,j){if(!A.SH?.[j])return null;if(!A.r16feet)A.r16feet={};if(j in A.r16feet)return A.r16feet[j];const c=A.SH[j],g=c.getContext('2d',{willReadFrequently:true}),d=g.getImageData(0,0,c.width,c.height).data,W=c.width,H=c.height;let row=H-1;for(;row>=0;row--){let n=0;for(let x=0;x<W;x++)if(d[(row*W+x)*4+3]>55)n++;if(n>=Math.max(1,W*.012))break}if(row<H*.45)return A.r16feet[j]=null;const a=[];let st=-1;for(let x=0;x<=W;x++){let hit=false;if(x<W){for(let y=Math.max(0,row-Math.max(2,H*.07|0));y<=row;y++)if(d[(y*W+x)*4+3]>65){hit=true;break}}if(hit&&st<0)st=x;if(!hit&&st>=0){if(x-st>=1)a.push([(st+x)/(2*W),Math.max(.035,(x-st)/W)]);st=-1}}return A.r16feet[j]={bottom:(row+1)/H,groups:a.length?a:[[.5,.20]]}}
 function preciseSoles(A,i){const k=A.soleCache??={};if(i in k)return k[i];const c=A.get(i);if(!c)return null;const x=c.getContext('2d',{willReadFrequently:true}),d=x.getImageData(0,0,c.width,c.height).data,W=c.width,H=c.height;let row=H-1;for(;row>=0;row--){let n=0;for(let u=0;u<W;u++)if(d[(row*W+u)*4+3]>127)n++;if(n>=3)break}if(row<H*.45)return k[i]=null;const band=Math.max(2,Math.round(H*.018)),out=[];let st=-1;for(let u=0;u<=W;u++){let hit=false;if(u<W)for(let y=row-band;y<=row;y++)if(d[(y*W+u)*4+3]>127){hit=true;break}if(hit&&st<0)st=u;if(!hit&&st>=0){if(u-st>=3){let low=row;for(;low>=row-band;low--){let n=0;for(let q=st;q<u;q++)if(d[(low*W+q)*4+3]>127)n++;if(n>=2)break}out.push({u:(st+u)/2/W,width:(u-st)/W,bottom:(low+1)/H})}st=-1}}return k[i]={bottom:(row+1)/H,groups:out}}
 function groundedShadow(g,shadow,actorX,actorY,w,h,foot,groups,flip,light,tone,amount){if(!groups?.length)return false;drawFootShadow(g,shadow,actorX,actorY,w,h,foot,[],flip,light,tone,amount);for(const q of groups){const x=actorX+(flip?1-q.u:q.u)*w,y=actorY+h*q.bottom,rx=Math.max(2,w*q.width*.58),ry=Math.max(1.3,h*.008);g.save();g.translate(x,y-h*.0015);g.scale(rx,ry);const z=g.createRadialGradient(0,0,0,0,0,1);z.addColorStop(0,'rgba(22,16,12,.71)');z.addColorStop(.4,'rgba(22,16,12,.47)');z.addColorStop(1,'rgba(22,16,12,0)');g.fillStyle=z;g.beginPath();g.arc(0,0,1,0,Math.PI*2);g.fill();g.restore()}return true}
 let tintScratch=null;
 function toned(im,tone,bounce,light,alpha){if(!im||!im.width||!im.height)return im;const W=im.width,H=im.height,c=tintScratch??=cv(W,H);if(c.width!==W)c.width=W;if(c.height!==H)c.height=H;const g=c.getContext('2d');g.globalCompositeOperation='copy';g.globalAlpha=1;const lum=(bounce[0]*.2126+bounce[1]*.7152+bounce[2]*.0722)/255,bright=tone==='night'?clamp(.70,.92,.72+lum*.35):tone==='fire'?clamp(.77,.96,.78+lum*.30):.97;if('filter'in g)g.filter=`contrast(${tone==='night'?1.04:1.07}) brightness(${bright})`;g.drawImage(im,0,0);if('filter'in g)g.filter='none';g.globalCompositeOperation='source-atop';let z=g.createLinearGradient(0,0,0,H);z.addColorStop(0,'rgba(0,0,0,0)');z.addColorStop(.55,'rgba(0,0,0,0)');z.addColorStop(1,`rgba(${bounce[0]},${bounce[1]},${bounce[2]},${alpha})`);g.fillStyle=z;g.fillRect(0,0,W,H);const side=light==='r'?W:0,other=light==='r'?0:W,R=g.createLinearGradient(side,0,other,0);R.addColorStop(0,tone==='eve'||tone==='fire'?'rgba(255,195,120,.075)':'rgba(215,230,245,.055)');R.addColorStop(.42,'rgba(0,0,0,0)');R.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=R;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';return c}
 function drawFootShadow(g,shadow,actorX,actorY,w,h,foot,groups,flip,light,tone,amount){if(!shadow||!foot)return;const fy=actorY+h*foot,cx=actorX+w*.5,dir=light==='l'?1:light==='r'?-1:.12;g.save();g.globalAlpha=(tone==='night'? .18:tone==='fire'?.28:.30);g.translate(cx,fy);g.transform(1,0,-dir*.28,-amount,0,0);if(flip)g.scale(-1,1);if('filter'in g)g.filter='blur(1.8px)';g.drawImage(shadow,-w/2,-h*foot,w,h);g.restore();
  for(const [u,bw] of groups){const x=actorX+(flip?1-u:u)*w,y=fy,rx=Math.max(3,Math.min(w*.20,w*bw*.57)),ry=Math.max(2,h*.021);g.save();g.translate(x,y);g.scale(rx,ry);const z=g.createRadialGradient(0,0,0,0,0,1);z.addColorStop(0,'rgba(0,0,0,.57)');z.addColorStop(.36,'rgba(0,0,0,.36)');z.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=z;g.beginPath();g.arc(0,0,1,0,Math.PI*2);g.fill();g.restore()}
 }
 const rand=(i,k)=>{const a=Math.sin(i*127.1+k*311.7)*43758.5453123;return a-Math.floor(a)};
 // Separate camera projection from local deformation. Reviewed masks below
 // cover rigid structures, people and shoreline intrusions inside or near
 // the older water polygons. They are conservative source-space bounds,
 // not automatic instance segmentation or independent character animation.
 const rigidWaterGuards={
  noah:[[0,.26,1,.62]], // ark
  redsea:[[0,.34,.30,1],[.33,.23,.43,.70],[.45,.43,1,1]], // Moses, staff, travelers
  calm:[[0,.19,.81,.94],[.79,.57,1,.91]], // boat, passengers, rope and rigging
  walk:[[.20,.06,.86,.75],[0,.20,.32,.45]], // Jesus and boat
  jonah:[[0,.46,.31,.77],[.44,.22,1,.56],[0,.17,.22,.38]], // Jonah, fish, ship
  river_day:[[0,.55,1,.67]], // foreground reeds and bank
  shore_day:[[0,.27,.21,.45],[0,.56,1,1]], // boat and shoreline rocks
  shore_eve:[[0,.30,.15,.48],[0,.59,1,1]] // boat and shoreline
 };
 const bounds=poly=>[Math.min(...poly.map(q=>q[0])),Math.min(...poly.map(q=>q[1])),Math.max(...poly.map(q=>q[0])),Math.max(...poly.map(q=>q[1]))];
 function waterGuards(r){return [...(rigidWaterGuards[r.id]||rigidWaterGuards[r.plateId]||(r.profile?.protect||[]).map(bounds)),...(r.meta.foreground||[]).map(bounds)]}
 function convex(poly){let sign=0;for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],c=poly[(i+2)%poly.length],k=(b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]);if(Math.abs(k)<1e-10)continue;const s=Math.sign(k);if(sign&&s!==sign)return false;sign=s}return !!sign}
 function section(poly,v){const hits=[];for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length];if((a[1]<=v&&v<b[1])||(b[1]<=v&&v<a[1]))hits.push(a[0]+(b[0]-a[0])*(v-a[1])/(b[1]-a[1]))}return hits.length===2?[Math.min(...hits),Math.max(...hits)]:null}
 function subtract(runs,a,b){const out=[];for(const [l,h]of runs){if(b<=l||a>=h)out.push([l,h]);else{if(a>l)out.push([l,a]);if(b<h)out.push([b,h])}}return out}
 // Convex authored water polygons have linear strip boundaries. Intersect
 // both strip edges and leave source-pixel filtering guard bands. Subtract
 // rigid bounds for the whole strip, not merely its centre. Unknown or
 // unsupported masks receive no deformation (fail closed).
 function waterPlan(r,polys){
  const im=r.im,marginX=2/im.width,marginY=2/im.height,guards=waterGuards(r),bands=[];
  for(const poly of polys||[]){if(!convex(poly))continue;const [,top,,bottom]=bounds(poly),n=48,dv=(bottom-top)/n;
   if(dv<=0)continue;
   for(let k=0;k<n;k++){const v=top+k*dv,lo=v-marginY,hi=v+dv+marginY;if(lo<=top||hi>=bottom)continue;
    const a=section(poly,lo),b=section(poly,hi);if(!a||!b)continue;
    let runs=[[Math.max(a[0],b[0])+marginX,Math.min(a[1],b[1])-marginX]];
    for(const [x0,y0,x1,y1]of guards)if(lo<=y1&&hi>=y0)runs=subtract(runs,x0-marginX,x1+marginX);
    for(const [l,h]of runs)if(h-l>4*marginX)bands.push({v,dv,l,h,depth:(v-top)/(bottom-top)});
   }
  }return bands
 }
 function water(g,r,B,t,polys,amp=1){
  if(!polys?.length||!amp)return;
  // Cached source geometry depends only on immutable metadata and plate size.
  const bands=r.waterBands??=waterPlan(r,polys),im=r.im;
  g.save();if(B.mirror){g.translate(g.canvas.width,0);g.scale(-1,1)}
  for(const {v,dv,l,h,depth}of bands){
   const raw=(Math.sin(t*1.35+v*75)*.8+Math.sin(t*.91-v*43)*.6)*Math.pow(depth,1.3)*amp*im.height/im.width/650;
   const taper=Math.min((h-l)/3,Math.max(.015,Math.abs(raw)*4)),dx=clamp(-taper*.45,taper*.45,raw);
   // Piecewise-affine source sampling: both edges stay anchored, middle
   // water moves, and all samples stay inside the same admitted strip.
   const D=[l,l+taper,h-taper,h],S=[l,l+taper-dx,h-taper-dx,h];
   for(let q=0;q<3;q++)if(D[q+1]>D[q])g.drawImage(im,S[q]*im.width,v*im.height,(S[q+1]-S[q])*im.width,dv*im.height,B.X(D[q]),B.Y(v),(D[q+1]-D[q])*B.w,dv*B.h)
  }g.restore()
 }
 function foreground(g,r,B){if(!r.meta.foreground.length)return;if(!r.fg){const im=r.im,c=cv(im.width,im.height),x=c.getContext('2d'),m=cv(im.width,im.height),k=m.getContext('2d');x.drawImage(im,0,0);if('filter'in k)k.filter='blur(2px)';k.fillStyle='#fff';for(const p of r.meta.foreground){pathPoly(k,p,u=>u*m.width,v=>v*m.height);k.fill()}x.globalCompositeOperation='destination-in';x.drawImage(m,0,0);x.globalCompositeOperation='source-over';r.fg=c}g.save();if(B.mirror){g.translate(g.canvas.width,0);g.scale(-1,1)}g.drawImage(r.fg,B.x,B.y,B.w,B.h);g.restore()}
 function particles(g,W,H,t,type,count=30,strength=.3){if(!strength)return;g.save();if(type==='rain'){g.strokeStyle=`rgba(190,207,222,${strength*.24})`;g.lineWidth=Math.max(.6,H*.00125);g.beginPath();for(let i=0;i<count*3;i++){const y=((rand(i,2)+t*(.33+.12*rand(i,3)))%1+1)%1,x=((rand(i,1)-t*.07)%1+1)%1;g.moveTo(x*W,y*H);g.lineTo(x*W-H*.012,y*H+H*(.024+.027*rand(i,4)))}g.stroke()}else{for(let i=0;i<count;i++){const speed=(.008+rand(i,2)*.026)*(type==='bubbles'?2.8:type==='embers'?1.6:1),v=((rand(i,1)-t*speed)%1+1)%1,u=((rand(i,0)+.012*Math.sin(t*.45+i))%1+1)%1;let y=type==='embers'?.3+v*.63:v,x=u*W,rad=H*(.0007+.0018*rand(i,4));const fade=(.3+.7*Math.sin(t*.8+i)*Math.sin(t*.8+i))*strength;g.globalAlpha=fade;g.fillStyle=type==='embers'?'#ffbc5f':type==='bubbles'?'#c3edf1':type==='dust'?'#d8bb9b':'#f2dfb6';g.beginPath();g.arc(x,y*H,rad*(type==='bubbles'?2:1),0,Math.PI*2);g.fill()}}g.restore()}
 function glow(g,W,H,t,points,type,alpha=.12){if(!points.length)return;g.save();g.globalCompositeOperation='screen';for(const [x,y,size]of points){const r=Math.max(H*.03,size*H),f=alpha*(.74+.26*Math.sin(t*4.4+x*12)*Math.sin(t*7.7));const a=g.createRadialGradient(W*x,H*y,0,W*x,H*y,r);a.addColorStop(0,type==='fire'?`rgba(255,143,50,${f})`:`rgba(255,221,158,${f})`);a.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=a;g.fillRect(W*x-r,H*y-r,r*2,r*2)}g.restore()}
 function ambient(g,r,B,W,H,t,profile,calm){const m=r.meta;if(!calm&&m.water.length)water(g,r,B,t,m.water,.75);if(!calm&&m.fire.length)glow(g,W,H,t,m.fire.map(([x,y,a])=>[(B.mirror?W-B.X(x):B.X(x))/W,B.Y(y)/H,a]),'fire',.15);if(calm)return;if(m.environment==='built'&&/day|eve|fire/.test(m.tone))particles(g,W,H,t,'motes',13,.17);if(m.environment==='landscape'&&profile.name==='action')particles(g,W,H,t,'dust',22,.18);if(m.environment==='vision')particles(g,W,H,t,'motes',20,.18)}
 // Covenant rainbow is an authored story effect in the original director, not a generic sky filter.
 function rainbow(g,W,H,B,r,t){const h=clamp(H*.40,H*.60,B.Y(r.meta.horizon)+H*.075),cx=W*.50,R=Math.max(W*.66,H*.34),bands=['#c991ff','#7aa2ff','#64c7ef','#8ee3a0','#f2dc7b','#f2a565','#ed6c65'];g.save();g.globalCompositeOperation='screen';g.globalAlpha=.50+.035*Math.sin(t*.25);g.lineWidth=Math.max(2,H*.0041);for(let i=0;i<bands.length;i++){g.strokeStyle=bands[i];g.beginPath();g.arc(cx,h,R+i*H*.0038,Math.PI,2*Math.PI);g.stroke()}g.restore()}
 function finish(g,W,H,level=.18){const v=g.createRadialGradient(W*.5,H*.43,H*.27,W*.5,H*.43,Math.hypot(W,H)*.59);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(0,0,0,${level})`);g.fillStyle=v;g.fillRect(0,0,W,H)}
 // Semantic motion applies only to reviewed actor-atlas families and existing
 // authored keyframes. Do not rewind a discrete event or put a speech gesture
 // on a mechanical 2-second metronome. True loops and one-way authored clips
 // keep their original clock; reduced motion uses the exact original first pose.
 const heldActions=new Set(['abelgift','caingift','coatgift','cupraise','stript']);
 const spokenGestures=new Set(['saymoses','sayisaiah','sayjeremiah','saywarn','sayezekiel','saywide','saykush','sayyoung','sayold','peterspeaks','jpilate','jnico','jyoung','jpeter','jcent','solomon','kingrage','kingold','dadboy','eliboy','askfather','elijahcall','letgo','pharno','ruthvow','josegypt','psalmist','caincry']);
 function motionPolicy(actor,clip){const q=new URLSearchParams(location.search);if(clip.way!=='P'||clip.hard||['photoActor','photoBread','framing','grounding'].some(k=>q.get(k)==='1'))return 'authored';if(heldActions.has(actor))return 'one-way-hold';if(spokenGestures.has(actor))return 'speech-gesture-with-rest';return 'authored'}
 function sceneMotion(actor,id,A,elapsed,sampleMotion,calm){
  if(calm)return sampleMotion(A,0);
  const policy=motionPolicy(actor,A),last=Math.max(0,A.N-1);
  if(!last||policy==='authored')return sampleMotion(A,elapsed);
  if(policy==='one-way-hold')return sampleMotion({N:A.N,fps:A.fps,smooth:A.smooth,hard:A.hard,way:'O'},elapsed);
  // Deterministic scene-specific pauses; no random motion, no change to voice
  // timing or mouth overlays. The peak stroke rate is no faster than the
  // original authored frame rate, and each turnaround has zero velocity.
  let seed=2166136261;for(const c of String(id||actor)){seed^=c.charCodeAt(0);seed=Math.imul(seed,16777619)>>>0}
  const jitter=seed/4294967295,leg=last/(A.fps*(A.smooth?1:.8));
  if(!Number.isFinite(leg)||leg<=0)return sampleMotion(A,elapsed);
  const start=.35+.35*jitter,stroke=Math.max(1.65,1.5*leg)*(1+.12*jitter),apex=.9+.65*(1-jitter),back=1.18*stroke,rest=1.25+.75*jitter,period=start+stroke+apex+back+rest;
  const phase=Math.max(0,elapsed)%period;let pos=0;
  if(phase<start)pos=0;
  else if(phase<start+stroke)pos=last*ease((phase-start)/stroke);
  else if(phase<start+stroke+apex)pos=last;
  else if(phase<start+stroke+apex+back)pos=last*(1-ease((phase-start-stroke-apex)/back));
  const i=Math.min(last,Math.floor(pos));return[i,Math.min(last,i+1),pos-i]
 }
 function drawComposite({g,W,H,c,t,bare,calm,sampleMotion,blendPose,mouthNow}){
  const r=c.r16,s=c.shot,A=c.A,p=profiles[r.profileId]||profiles.narrative,meta=r.meta,[l,b,rr,tt]=A.box,wd=rr-l,ht=tt-b,flip=!!s.f;
  const elapsed=calm?0:Math.max(0,t),e=ease(clamp(0,1,elapsed/p.duration)),zoom=1+p.zoom*(s.z?.5-e:e-.5),targetHeight=(A.close?p.close:p.body),baseK=Math.min(H*targetHeight/Math.max(.01,ht),W*p.width/Math.max(.01,wd));let K=baseK*zoom;
  const cropFrame=A.close&&s.s==='sayyoung'&&new URLSearchParams(location.search).get('framing')==='1';
  const legacyBottom=H*(bare?.90:.85),frameBottom=H+Math.max(1,H*.004);
  // Close atlas subjects are authored with a cut waist. An internal horizontal
  // cut makes them float above the plate. Extend the shot to the frame edge
  // only when the whole subject still fits and its head stays in the upper half.
  // Very wide groups retain their original framing; avoid cropping their faces.
  let edgeClose=false;
  if(A.close&&!cropFrame&&!A.photoBread&&b>=.22&&ht>0&&wd>0){
    const lower=baseK*(1-p.zoom/2),upper=baseK*(1+p.zoom/2),limit=W*.97/wd;
    const shifted=k=>Math.min(k+(frameBottom-legacyBottom)/ht,limit);
    // Evaluate the complete authored zoom range, preventing mid-shot mode jumps.
    const maxTop=frameBottom-ht*shifted(lower),maxShift=frameBottom-ht*shifted(upper)-(legacyBottom-ht*upper);
    if(limit>=upper&&maxTop<=H*.51&&maxShift<=H*.12){K=shifted(K);edgeClose=true}
  }
  // Actor framing preserves the original atlas aspect and direction. Lead room
  // follows dialogue orientation; travel gets wider lateral movement.
  const aDir=flip?-1:1,room=p.name==='dialogue'?.042:p.name==='travel'?.059:0,offset=clamp(-.10,.10,(s.o||0)*.021)+aDir*room,drift=calm?0:p.drift*(e-.5)*(flip?-1:1),cx=W*(.5+offset+drift),w=wd*K,h=ht*K,x=clamp(.015*W,W-w-.015*W,cx-w/2),floor=clamp(.75,.91,p.foot+(bare?.035:0)),[i0,i1,f]=sceneMotion(s.s,r.id,A,elapsed,sampleMotion,calm),im0=A.get(i0),im1=A.get(i1),im=blendPose(im0,im1,f,'actor',w,h);
  let foot=1,groups=[[.5,.18]];if(A.SH){const a=feet(A,i0),b1=feet(A,i1);if(a||b1){foot=lerp(a?.bottom??b1.bottom,b1?.bottom??a.bottom,f);groups=(f<.5?a||b1:b1||a).groups}}
  const precise=new URLSearchParams(location.search).get('grounding')==='1'&&s.s==='sayold'&&!A.close;let soles=null;if(precise){const a=preciseSoles(A,i0),b1=preciseSoles(A,i1);if(a&&b1&&a.groups.length===b1.groups.length&&a.groups.length===2){foot=lerp(a.bottom,b1.bottom,f);soles=a.groups.map((q,i)=>({u:lerp(q.u,b1.groups[i].u,f),width:lerp(q.width,b1.groups[i].width,f),bottom:lerp(q.bottom,b1.groups[i].bottom,f)}))}}
  const y=A.close?((cropFrame||A.photoBread||edgeClose)?frameBottom:legacyBottom)-h:floor*H-h*foot;
  // Use normalized old ground geometry as the plate's default anchor; metadata can refine individual assets.
  const B=projection(r,W,H,1.024+p.zoom*.44*e,floor,drift*.25,cx,!!s.m,W>H);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.imageSmoothingQuality='high';g.fillStyle='#080b10';g.fillRect(0,0,W,H);drawPlate(g,r,B,A.close);ambient(g,r,B,W,H,elapsed,p,calm);if(s.s==='noahrainbow')rainbow(g,W,H,B,r,elapsed);const light=B.mirror&&meta.light!=='b'?(meta.light==='l'?'r':'l'):meta.light;
  if(A.SH&&meta.environment!=='vision'){const sh=blendPose(A.SH[i0],A.SH[i1],f,'shadow',w,h);(soles&&groundedShadow(g,sh,x,y,w,h,foot,soles,flip,light,meta.tone,p.shadow))||drawFootShadow(g,sh,x,y,w,h,foot,groups,flip,light,meta.tone,p.shadow)}
  const u=clamp(0,1,(cx-B.x)/B.w),v=clamp(0,1,(y+h*foot-B.y)/B.h),bounce=samplePlate(r,B.mirror?1-u:u,v),lit=toned(im,meta.tone,bounce,light,meta.tone==='fire'?.13:.075);
  if(lit){g.save();if(flip){g.translate(x+w,y);g.scale(-1,1);g.drawImage(lit,0,0,w,h)}else g.drawImage(lit,x,y,w,h);g.restore()}
  // Preserve the original language-independent mouth overlay at exactly the actor transform.
  if(A.M&&!calm){const open=mouthNow(),j=f>.5?i1:i0,P=A.M[j]||A.M[i0];for(const pp of P||[])for(let z=0;z<2;z++){const a=z?open:1;if(a<.03)continue;const q=pp[z],X=flip?x+w-(q.x+q.w)*w:x+q.x*w,Y=y+q.y*h;g.globalAlpha=a;g.save();if(flip){g.translate(X+q.w*w,Y);g.scale(-1,1);g.drawImage(q.c,0,0,q.w*w,q.h*h)}else g.drawImage(q.c,X,Y,q.w*w,q.h*h);g.restore()}g.globalAlpha=1}
  foreground(g,r,B);finish(g,W,H,A.close?.16:.13);c.r16.lastFrame={actorRect:[Math.round(x),Math.round(y),Math.round(w),Math.round(h)],foot:Math.round(y+h*foot),ground:Math.round(floor*H),profile:p.name,cropFraming:cropFrame?'waist-exits-frame':null,edgeCloseFraming:edgeClose?'waist-exits-frame':null,motionPolicy:motionPolicy(s.s,A),poseSample:[i0,i1,f],grounding:soles?{mode:'exact-sole',groups:soles.map(q=>({x:x+(flip?1-q.u:q.u)*w,y:y+q.bottom*h,width:q.width*w}))}:null,semanticEffects:s.s==='noahrainbow'?['covenant-rainbow']:[]};
 }
 function drawBespoke({g,W,H,c,t,calm}){const r=c.r16,p=r.profile,m=r.meta,elapsed=calm?0:Math.max(0,t),e=ease(clamp(0,1,elapsed/(p.duration||12))),im=r.im,q=Math.max(W/im.width,H/im.height)*(1.025+(p.zoom||.035)*e),w=im.width*q,h=im.height*q,x=clamp(W-w,0,(W-w)*.5+(p.drift||.02)*(e-.5)*W),y=(H-h)*.5,B={w,h,x,y,q,mirror:false,X:u=>x+u*w,Y:v=>y+v*h};g.globalAlpha=1;g.globalCompositeOperation='source-over';g.imageSmoothingQuality='high';g.fillStyle='#080b10';g.fillRect(0,0,W,H);drawPlate(g,r,B,false);
  // For full scene matte only reviewed water masks warp. Default protected masks keep all subjects intact.
  if(!calm){const calmPower=p.calm?1-.87*e:1;const ws=m.water.length?m.water:[];if(ws.length&&!(p.protect?.length&&!m.water.length))water(g,r,B,elapsed,ws,calmPower*1.3);if(p.rain)particles(g,W,H,elapsed,'rain',38,p.rain*calmPower);if(p.fire){const fp=m.fire.length?m.fire:[];if(fp.length)glow(g,W,H,elapsed,fp.map(([x,y,a])=>[B.X(x)/W,B.Y(y)/H,a]),'fire',.24);particles(g,W,H,elapsed,'embers',21,.30)}if(p.dust)particles(g,W,H,elapsed,'dust',30,p.dust);if(p.motes)particles(g,W,H,elapsed,'motes',17,p.motes);if(p.bubbles)particles(g,W,H,elapsed,'bubbles',20,p.bubbles);if(p.warm)glow(g,W,H,elapsed,m.fire.length?m.fire.map(([x,y,a])=>[B.X(x)/W,B.Y(y)/H,a]):[[.5,.27,.68]],m.fire.length?'fire':'warm',m.fire.length?.12:.065);if(p.mist){const z=g.createLinearGradient(0,H*.52,0,H*.85);z.addColorStop(0,'rgba(205,222,228,0)');z.addColorStop(.54,`rgba(205,222,228,${p.mist*.13*(.8+.2*Math.sin(elapsed*.31))})`);z.addColorStop(1,'rgba(205,222,228,0)');g.fillStyle=z;g.fillRect(0,H*.52,W,H*.33)}}finish(g,W,H,.14);r.lastFrame={profile:p.motion,zoom:q,asset:[im.width,im.height]}
 }
 return {enabled,root,IDS,profiles,bespokeProfiles,classify,environment,composite,bespoke,actorFlow,waterPlan,motionPolicy,sceneMotion,drawComposite,drawBespoke};
})();
