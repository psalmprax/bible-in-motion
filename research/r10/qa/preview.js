'use strict';
(async()=>{
 const $=id=>document.getElementById(id);
 const choice=$('study'),image=$('image'),video=$('video'),caption=$('caption'),status=$('status'),play=$('play'),still=$('still');
 const root=new URL('../../../',location.href);
 const maxBytes=32*1024*1024;
 let selected=0, controller=null, objectURL=null, records=[], studyIndex=new Map();
 function report(message){status.textContent=message;}
 function validPath(p){
    return typeof p==='string' && /^research\/r(?:9|10)\/(?:[A-Za-z0-9_-]+\/)*[A-Za-z0-9_.-]+$/.test(p)&&p.split('/').every(s=>s!=='.'&&s!=='..');
 }
 function assert(condition,message){if(!condition)throw Error(message);}
 const validResolution=r=>Array.isArray(r)&&r.length===2&&r.every(n=>Number.isSafeInteger(n)&&n>0&&n<=8192);
 function getURL(path){assert(validPath(path),'invalid research asset path');const u=new URL(path,root);assert(u.origin===location.origin&&(u.href.startsWith(root.href+'research/r9/')||u.href.startsWith(root.href+'research/r10/')),'external asset not permitted');return u;}
 async function hash(bytes){return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))).map(x=>x.toString(16).padStart(2,'0')).join('');}
 async function fetchBounded(url,signal,limit){
   const response=await fetch(url,{signal,redirect:'error',cache:'no-store'});
   assert(response.ok,'asset unavailable');
   const reader=response.body?.getReader();assert(reader,'response lacks readable bytes');
   const chunks=[];let total=0;
   try{
    while(true){const {done,value}=await reader.read();if(done)break;total+=value.byteLength;assert(total<=limit,'asset exceeds preview byte limit');chunks.push(value);}
   }catch(e){try{await reader.cancel();}catch{}throw e;}
   const b=new Uint8Array(total);let offset=0;for(const c of chunks){b.set(c,offset);offset+=c.byteLength;}return b;
 }
 async function verified(entry,signal,expectedBytes=null,limit=maxBytes){
   assert(entry&&/^[a-f0-9]{64}$/.test(entry.sha256||''),'invalid hash');
   const b=await fetchBounded(getURL(entry.path),signal,limit);
   if(expectedBytes!==null)assert(b.byteLength===expectedBytes,'media size mismatch');
   assert(await hash(b)===entry.sha256,'integrity mismatch');
   return b;
 }
 function clean(){
   if(controller)controller.abort();
   controller=null;
   image.hidden=true;image.removeAttribute('src');video.hidden=true;video.pause();video.removeAttribute('src');video.load();
   if(objectURL)URL.revokeObjectURL(objectURL);objectURL=null;
   play.hidden=true;still.hidden=true;
 }
 function mediaReady(signal){
   return new Promise((resolve,reject)=>{
    const done=()=>finish(null),error=()=>finish(Error('video decode error')),abort=()=>finish(Error('aborted'));
    const timer=setTimeout(()=>finish(Error('video decode timeout')),10000);
    function finish(err){clearTimeout(timer);video.removeEventListener('loadeddata',done);video.removeEventListener('error',error);signal.removeEventListener('abort',abort);if(err)reject(err);else resolve();}
    video.addEventListener('loadeddata',done,{once:true});video.addEventListener('error',error,{once:true});signal.addEventListener('abort',abort,{once:true});
   });
 }
 function validateRecord(r){
  assert(r&&r.status==='RESEARCH_NOT_APPROVED'&&r.exact_scene_render===false&&typeof r.study_id==='string'&&typeof r.title==='string'&&typeof r.note==='string'&&validResolution(r.resolution)&&Number.isSafeInteger(r.bytes)&&r.bytes>0&&r.bytes<=maxBytes,'invalid research study record');
  assert(r.kind==='image'||r.kind==='video','invalid study kind');
  if(r.kind==='video')assert(Number.isFinite(r.fps)&&r.fps>0&&Number.isFinite(r.duration_seconds)&&r.duration_seconds>0&&Number.isSafeInteger(r.frames)&&r.frames>0&&r.audio_stream_count===0&&Math.abs(r.frames/r.fps-r.duration_seconds)<.001,'invalid motion manifest');
 }
 async function select(index){
   const generation=++selected;clean();const signal=(controller=new AbortController()).signal;
   const r=records[index];
   const related=studyIndex.get(r?.related_still_id);
   caption.textContent=r? r.title+' · '+r.reference+'. '+r.note:'No study selected.';
   report('Checking asset and receipt integrity…');
   let fallbackPossible=false;
   try{
     validateRecord(r);fallbackPossible=r.kind==='video'&&related!==undefined;
     const receiptBytes=await verified(r.receipt,signal,null,1024*1024);
     assert(JSON.parse(new TextDecoder().decode(receiptBytes)),'invalid receipt');
     const bytes=await verified(r,signal,r.bytes);
     if(generation!==selected)return;
     const mime=r.kind==='video'?'video/mp4':r.path.toLowerCase().endsWith('.jpg')?'image/jpeg':'image/png';
     objectURL=URL.createObjectURL(new Blob([bytes],{type:mime}));
     if(r.kind==='image'){
       image.src=objectURL;image.alt=r.title;await image.decode();
       if(generation!==selected)return;
       assert(image.naturalWidth===r.resolution[0]&&image.naturalHeight===r.resolution[1],'image dimensions differ');
       image.hidden=false;
       report('Verified still · '+r.resolution.join(' × '));
     }else{
       video.muted=true;const ready=mediaReady(signal);video.src=objectURL;video.load();await ready;
       if(generation!==selected)return;
       assert(video.videoWidth===r.resolution[0]&&video.videoHeight===r.resolution[1],'video dimensions differ');
       assert(Number.isFinite(video.duration)&&Math.abs(video.duration-r.duration_seconds)<=.05,'video duration differs');
       video.pause();video.currentTime=0;video.hidden=false;play.hidden=false;still.hidden=!fallbackPossible;
       report('Verified silent motion · '+r.resolution.join(' × ')+' · '+r.duration_seconds+'s · '+r.fps+'fps (receipt)');
       play.onclick=()=>{if(generation!==selected)return;video.play().catch(()=>report('Playback unavailable; use native video controls or return to the still.'));};
       if(fallbackPossible)still.onclick=()=>{choice.value=String(related);select(related);choice.focus();};
     }
   }catch(e){
     if(generation!==selected)return;
     clean();
     report('Research output unavailable: '+(e.message||'verification failed')+'. Existing app unchanged.');
     if(fallbackPossible){still.hidden=false;still.onclick=()=>{choice.value=String(related);select(related);choice.focus();};}
   }
 }
 try{
   const url=new URL('study-manifest.json',location.href);
   const manifest=JSON.parse(new TextDecoder().decode(await fetchBounded(url,null,1024*1024)));
   assert(manifest.version===1&&manifest.status==='RESEARCH_NOT_APPROVED'&&Array.isArray(manifest.records)&&manifest.records.length>0&&manifest.records.length<=100,'missing research manifest');
   records=manifest.records;
   assert(new Set(records.map(r=>r?.study_id)).size===records.length,'duplicate study IDs');
   choice.replaceChildren();
   records.forEach((r,i)=>{
     validateRecord(r);
     studyIndex.set(r.study_id,i);
     const o=document.createElement('option');o.value=String(i);o.textContent=r.title;choice.appendChild(o);
   });
   records.forEach(r=>{if(r.kind==='video'){const related=records[studyIndex.get(r.related_still_id)];assert(related&&related.kind==='image'&&related.reference===r.reference&&related.existing_scene_id===r.existing_scene_id,'invalid explicit related still');}});
   choice.disabled=false;choice.addEventListener('change',()=>select(Number(choice.value)));
   await select(0);
 }catch(e){clean();report('Research preview unavailable: '+(e.message||'manifest error')+'. Existing app unchanged.');}
 addEventListener('pagehide',clean);
})();
