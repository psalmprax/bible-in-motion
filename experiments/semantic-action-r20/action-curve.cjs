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

let rows=[];for(const actor of ['abelgift','saymoses']){const row=json.shots.find(r=>r[4]===actor),A=metaClip(actor),samples=[];for(let i=0;i<=600;i++){const t=i/60;samples.push([t,pos(old.sampleMotion(A,t))/(A.N-1),pos(neo.renderer.sceneMotion(actor,rid(row),A,t,old.sampleMotion,false))/(A.N-1)])}rows.push({actor,scene:rid(row),samples})}fs.writeFileSync(path.join(out,'trajectory-chart-data.json'),JSON.stringify(rows))
