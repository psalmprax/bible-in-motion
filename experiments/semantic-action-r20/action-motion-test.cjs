/* Source-stage cinematic renderer over real shipped actor atlases and WebP plates,
   using native Skia Canvas2D; no browser, narration, or audio are loaded. */
const {createCanvas,loadImage}=require('@napi-rs/canvas');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=process.env.BIBLE_WEB||'/tmp/mag-bible-r17-verify/bible/assets/web';
const out=__dirname, json=JSON.parse(fs.readFileSync(path.join(root,'moments.json')));
const html=fs.readFileSync(path.join(root,'moments.html'),'utf8');
function section(start,end){const a=html.indexOf(start),b=html.indexOf(end,a);assert(a>=0&&b>a);return html.slice(a,b)}
const makeContext=mode=>{
 const c=vm.createContext({console,URLSearchParams,location:{search:'',hash:''},
   MT:Promise.resolve(json),performance,setTimeout:()=>0,clearTimeout:()=>{},
   fetch:async p=>{const b=fs.readFileSync(path.join(root,p));return {ok:true,json:async()=>JSON.parse(b),blob:async()=>b}},
   createImageBitmap:loadImage,document:{createElement:()=>createCanvas(1,1)}});
 vm.runInContext(fs.readFileSync(path.join(out,'../'+mode+'/real-view/cinema-r16.js'),'utf8'),c);
 vm.runInContext(section('const K2=new Map()','\n')+'\n'+section('const LT=','const ease=x=>')+'\n'+section('const poseScratch=','function cameraProfile('),c);
 return {renderer:vm.runInContext('CinemaR16',c),loadShot:vm.runInContext('loadShot',c),blendPose:vm.runInContext('blendPose',c),sampleMotion:vm.runInContext('sampleMotion',c)};
};
function shot(row){return {p:row[3],s:row[4],f:row[5]&1,m:row[5]>>1&1,z:row[5]>>2&1,x:row[6],o:row[7],d:row[9]}}
const rid=r=>r.slice(0,3).join('-');
const viewports=[[390,844],[430,764],[1000,700]];
function sha(png){return crypto.createHash('sha256').update(png).digest('hex')}


const old=makeContext('old'),neo=makeContext('new');
const overlay=JSON.parse(fs.readFileSync(path.join(root,'cinema-r16/actor-flow-overlay.json')));
const fsExists=p=>!!p&&fs.existsSync(path.join(root,p));
function metaClip(actor){
 const h=json.hd[actor];let fi=h[13],ext=overlay[actor];
 if(ext&&fi?.b&&!fi.mo&&!fi.x&&h[2]!=='L'&&fsExists(ext.file))fi={...fi,r13:ext};
 const flow=fsExists(fi?.r13?.file),N=flow?2*fi.n-1:fi?fi.n:h[0],fps=flow?2*fi.fps:fi?fi.fps:h[3];
 return {N,fps,way:h[2],hard:!!fi?.x,smooth:!!fi}
}
const pos=q=>q[0]+(q[1]-q[0])*q[2];
function countReversals(positions){let last=0,count=0;for(let i=1;i<positions.length;i++){const d=positions[i]-positions[i-1],s=Math.abs(d)<1e-7?0:Math.sign(d);if(s&&last&&s!==last)count++;if(s)last=s}return count}
function audit(){
 const counts={},records=[];
 for(const row of json.shots){
  const actor=row[4],id=rid(row),A=metaClip(actor),policy=neo.renderer.motionPolicy(actor,A),last=A.N-1,oldPos=[],newPos=[];
  counts[policy]=(counts[policy]||0)+1;
  for(let f=0;f<=900;f++){
   const t=f/60,a=old.sampleMotion(A,t),b=neo.renderer.sceneMotion(actor,id,A,t,old.sampleMotion,false),calm=neo.renderer.sceneMotion(actor,id,A,t,old.sampleMotion,true);
   assert.deepEqual(Array.from(calm),Array.from(old.sampleMotion(A,0)));
   assert(b[0]>=0&&b[1]<=last&&b[2]>=0&&b[2]<=1,{id,b});
   if(policy==='authored')assert.deepEqual(Array.from(a),Array.from(b),id);
   if(policy==='one-way-hold'&&f)assert(pos(b)>=newPos[f-1]-1e-9,id);
   if(policy==='speech-gesture-with-rest'&&f)assert(Math.abs(pos(b)-newPos[f-1])<=A.fps*(A.smooth?1:.8)/60+1e-7,id);
   oldPos.push(pos(a));newPos.push(pos(b));
  }
  if(policy==='one-way-hold'){assert.equal(newPos.at(-1),last);assert(countReversals(newPos)===0)}
  if(policy==='speech-gesture-with-rest'){assert(Math.max(...newPos)>last*.9);assert(newPos.some((v,i)=>i>0&&i<900&&v===last&&newPos[i-1]===last));assert(countReversals(newPos)<countReversals(oldPos),id)}
  records.push({id,actor,policy,N:A.N,fps:A.fps,oldReversals:countReversals(oldPos),newReversals:countReversals(newPos)});
 }
 assert.deepEqual(counts,{'authored':228,'one-way-hold':11,'speech-gesture-with-rest':305});
 return {counts,records,poseSamples:json.shots.length*901,reducedMotionSamples:json.shots.length*901}
}
function render(o,c,W,H,t,mouth=0,calm=false){
 const cv=createCanvas(W,H);o.renderer.drawComposite({g:cv.getContext('2d'),W,H,c,t,bare:true,calm,sampleMotion:old.sampleMotion,blendPose:old.blendPose,mouthNow:()=>mouth});
 return {cv,frame:JSON.parse(JSON.stringify(c.r16.lastFrame)),hash:crypto.createHash('sha256').update(cv.toBuffer('image/png')).digest('hex')};
}
async function main(){
 const clock=audit(),frames=[],names=['abelgift','caingift','coatgift','cupraise','stript','sayyoung','saymoses','peterspeaks','kingrage','ruthvow','davidrun','abisaac','pourwater','manger','samaritan'];
 console.log('CLOCK',clock.counts,clock.poseSamples,'trajectory/reduced-motion samples');
 for(const actor of names){
  const row=json.shots.find(r=>r[4]===actor),id=rid(row),c=await old.loadShot(shot(row),id,row[8]);
  assert(c.r16&&c.A);
  const policy=neo.renderer.motionPolicy(actor,c.A),samples=[];
  for(const [W,H] of [[390,844],[430,764]])for(const t of [0,.9,2.7,4.3,6.2]){
   const a=render(old,c,W,H,t),b=render(neo,c,W,H,t);
   const p=Array.from(neo.renderer.sceneMotion(actor,id,c.A,t,old.sampleMotion,false));
   assert.deepEqual(b.frame.poseSample,p);
   if(policy==='authored'||t===0)assert.equal(a.hash,b.hash,{actor,t,W});
   const oldPose=Array.from(old.sampleMotion(c.A,t));
   if(policy!=='authored'&&Math.abs(pos(p)-pos(oldPose))>.1)assert.notEqual(a.hash,b.hash,{actor,t,W});
   frames.push({id,actor,policy,W,H,t,oldPose,newPose:p,oldHash:a.hash,newHash:b.hash});
   if(W===390&&t===4.3&&['abelgift','cupraise','stript','saymoses','peterspeaks'].includes(actor)){
    fs.writeFileSync(path.join(out,actor+'-baseline.png'),a.cv.toBuffer('image/png'));
    fs.writeFileSync(path.join(out,actor+'-candidate.png'),b.cv.toBuffer('image/png'));
   }
  }
  // Existing reduced motion at a nonzero elapsed time remains first-frame,
  // and a speech rest still supports its independent authored mouth overlay.
  const a=render(old,c,390,844,5,0,true),b=render(neo,c,390,844,5,0,true);
  assert.equal(a.hash,b.hash,actor);
  if(policy==='speech-gesture-with-rest'&&c.A.M?.[0]?.length){
   const closed=render(neo,c,390,844,.1,0),open=render(neo,c,390,844,.1,1);
   assert.deepEqual(closed.frame.poseSample,open.frame.poseSample);
   assert.notEqual(closed.hash,open.hash,actor+' mouth did not move during body rest');
   samples.push({mouthRestRetained:true,closed:closed.hash,open:open.hash});
  }
  frames.push({id,actor,policy,calmIdentical:true,mouthChecks:samples});
  c.A.dispose?.();console.log('PASS raster',actor,policy);
 }
 const receipt={clock,frames,scope:'Native Skia raster; source loadShot, sampleMotion, blendPose, drawComposite using actual atlas assets; no browser/device performance claim.'};
 fs.writeFileSync(path.join(out,'action-motion-receipt.json'),JSON.stringify(receipt,null,2));
 console.log('PASS',frames.filter(x=>x.t!==undefined).length,'matched actual raster frames,',frames.filter(x=>x.calmIdentical).length,'calm controls,',frames.filter(x=>x.mouthChecks?.length).length,'mouth-at-rest controls');
}
main().catch(e=>{console.error(e);process.exit(1)});
