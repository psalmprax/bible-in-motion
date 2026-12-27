/* ---- shots: a place rendered like a film set, the actors of a story relit to match it, one camera ---- */
const LT={day:{k:[1.55,1.36,1.10],a:[.46,.50,.58],b:[.55,.52,.45]},eve:{k:[1.45,.88,.52],a:[.44,.36,.37],b:[1.9,1.05,.50]},night:{k:[.95,1.12,1.45],a:[.27,.32,.44],b:[.42,.55,.85]},fire:{k:[1.75,.98,.46],a:[.17,.155,.20],b:[.70,.42,.24]},storm:{k:[.60,.68,.80],a:[.34,.38,.44],b:[.40,.46,.56]},heaven:{k:[1.15,1.04,.86],a:[.72,.70,.70],b:[1.7,1.45,1.05]}};
for(const k in LT)LT[k].n=k;const TINT={day:['#fff8ec'],eve:['#fff0da'],night:['#a6b3d2'],fire:['#ffe3bd'],storm:['#b9c6d6'],heaven:['#fff6e4','#94908a']};
const G22=new Float32Array(256).map((_,i)=>Math.pow(i/255,2.2)),D22=new Uint8ClampedArray(2049);for(let i=0;i<2049;i++){const v=i/2048*2;D22[i]=255*Math.pow(v/(v*.34+.80),1/2.2)}
const TC=new Float32Array(2048).map((_,i)=>{const y=i/1024;const g=Math.pow((y+.004)/.20,.38)*.98;return g>1?1+(g-1)*.42/(1+(g-1)*.9):g});/* deeper shadows, same middle */
/* every frame of the sheet is lit once */
/* dyes of the ancient world: linen, sand, ochre, madder, olive, indigo, plum, walnut ... */
const DYE=[[190,176,150],[168,140,104],[150,108,64],[132,78,56],[112,56,50],[98,98,66],[112,118,98],[62,92,90],[60,72,98],[104,122,138],[90,68,80],[86,68,54],[122,116,108],[150,122,108],[74,86,70],[140,92,78]];
/* highlights keep their folds, middles gain a little depth */
const FILMC=new Uint8ClampedArray(256).map((_,i)=>{const x=i/255;return 255*Math.min(1,x*1.0+.17*x*(1-x)*(1-x)*2.2-.17*Math.pow(x,3.2))});
/* the grade of the whole picture, worked out once per tone and given to place and people when they load */
const GDG={day:42,eve:56,night:48,fire:44,storm:32,heaven:16},GRD={day:['#fffaf0','#1c2c40'],eve:['#ffecd4','#2c1e38'],night:['#e8f0ff','#0c1c3c'],fire:['#ffecd2','#181833'],storm:['#e6eef6','#1c2834'],heaven:['#fff3dc','#4a3c50']},GLT={};
const gradeOf=n=>GLT[n]??=[1,3,5].map(q=>{const a=parseInt(GRD[n][0].slice(q,q+2),16)/255,z=parseInt(GRD[n][1].slice(q,q+2),16),k=255/(255-GDG[n]);return new Uint8ClampedArray(256).map((_,i)=>{const v=Math.min(255,i*k)*a;return v+.10*(Math.max(v,z)-v)})});
const grade=(c,n)=>{const G=gradeOf(n),x=c.getContext('2d'),I=x.getImageData(0,0,c.width,c.height),d=I.data;for(let i=0;i<d.length;i+=4){d[i]=G[0][d[i]];d[i+1]=G[1][d[i+1]];d[i+2]=G[2][d[i+2]]}const o=cn(c.width,c.height);o.getContext('2d').putImageData(I,0,0);return o};
/* grain and the dark corners of the lens in one sheet; three of them take turns */
let VG={};const vig=(W,H,j)=>{const k=W+'x'+H;if(VG.k!=k)VG={k,a:[]};return VG.a[j]??=(()=>{const c=cn(W,H),x=c.getContext('2d'),D=x.createImageData(W,H),d=D.data,R0=H*.30,R1=Math.hypot(W,H)*.62;let r=j*7919+17;for(let y=0,i=0;y<H;y++)for(let X=0;X<W;X++,i+=4){const e=X-W/2,f=y-H*.46,t=Math.min(1,Math.max(0,(Math.sqrt(e*e+f*f)-R0)/(R1-R0))),v=t<.35?t*.2:t<.7?.07+(t-.35)*.7143:.32+(t-.7)*1.3333;r=(r*1103515245+12345)&0x7fffffff;const n=((r>>8&255)+(r>>16&255)-255)/255*.034;if(n>0){const a=1-(1-v)*(1-n);d[i]=d[i+1]=d[i+2]=255*n/a;d[i+3]=a*255+.5}else d[i+3]=(1-(1-v)*(1+n))*255+.5}x.putImageData(D,0,0);return c})()};
/* cloth: folds a little deeper than the lens saw them, highlights held */
const FOLD=new Float32Array(512).map((_,i)=>{const l=i/256;return l<1?Math.pow(l,1.38):1+(l-1)*.62});
const castOf=async(n,L,ld,flip,dy)=>{const h=(await MT).hd[n],[N0,C0,way,fps0,close,l,b,r,t]=h,fi=h[13],N=fi?fi.n:N0,C=fi?fi.c:C0,rw=fi?fi.r:2,fps=fi?fi.fps:fps0,im=await bmp('art/h_'+n+'.webp'),cw=im.width/C,ch=fi?h[9]:h[9]*(im.height/(h[9]*2+(h[9]>>1))),q=Math.min(1,(fi?720:900)/ch),w=Math.round(cw*q),H_=Math.round(ch*q),F=[],SH=close?null:[],kl=(flip?ld=='r':ld=='l')?1:ld=='b'?.30:.16,kr=(flip?ld=='l':ld=='r')?1:ld=='b'?.30:.16,rb=ld=='b'?1:.45,A={F,SH,N,way,fps,close,box:[l,b,r,t],smooth:!!fi};
 A.film=!!fi?.b;A.hard=!!fi?.x;const w_=Math.round(cw),h_=Math.round(ch),GT=gradeOf(L.n),TN=TINT[L.n]||TINT.day,TI=[1,3,5].map(i=>parseInt(TN[0].slice(i,i+2),16)/255);
 /* filmed actors only take the colour of the place */
 if(A.film)A.get=f=>{if(F[f])return F[f];if(!A.im)return F.find(x=>x);const c=cn(w_,h_),x=c.getContext('2d'),wk=(A.wk??=cn(w_,h_)),wx=wk.getContext('2d',{willReadFrequently:true}),X=f%C*cw,Y=(f/C|0)*ch;wx.clearRect(0,0,w_,h_);wx.drawImage(im,X,Y,cw,ch,0,0,w_,h_);
  {const I=wx.getImageData(0,0,w_,h_),d=I.data,Q=fi.rc?[0,1,2].map(z=>fi.rc[z]?{t:dy&&dy[z]>=0?DYE[dy[z]]:null,m:Math.max(26,fi.rc[z][0]*.3+fi.rc[z][1]*.59+fi.rc[z][2]*.11)}:0):[],k=Q.some(q=>q)?px(im,f%(2*C)*cw/2,fi.my+(f/(2*C)|0)*(ch>>1),cw/2,ch>>1,w_,h_).data:0;
   for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;let r=d[i],g=d[i+1],b=d[i+2];if(k)for(let z=0;z<3;z++)if(Q[z]&&k[i+z]>10){const m=Math.min(1,k[i+z]/150),q=Q[z],y=r*.3+g*.59+b*.11,l0=y/q.m,l=FOLD[Math.min(511,l0*256|0)];if(!q.t){let u=y*l/Math.max(l0,.02);if(u>.62*255)u=(.62+(u/255-.62)*.62)*255;if(u>150)u-=(1-Math.min(1,l0))*60;r+=(u+(r-y)*.60-r)*m;g+=(u+(g-y)*.60-g)*m;b+=(u+(b-y)*.60-b)*m;continue}const e=l;r+=(q.t[0]*e-r)*m;g+=(q.t[1]*e-g)*m;b+=(q.t[2]*e-b)*m}d[i]=GT[0][FILMC[r>255?255:r|0]*TI[0]|0];d[i+1]=GT[1][FILMC[g>255?255:g|0]*TI[1]|0];d[i+2]=GT[2][FILMC[b>255?255:b|0]*TI[2]|0]}x.putImageData(I,0,0)}
  x.globalCompositeOperation='destination-in';if(0){const e=x.createLinearGradient(0,0,w_,0);e.addColorStop(0,'#0000');e.addColorStop(.16,'#000');e.addColorStop(.84,'#000');e.addColorStop(1,'#0000');x.fillStyle=e;x.fillRect(0,0,w_,h_)}if(fi.mo){const[my,mw,mh,pr]=fi.mo;(A.M??=[])[f]=fi.at[f].map(([ax,ay,q])=>[0,1].map(z=>{const u=cn(mw,mh),wm=(A.wm??=cn(mw,mh)),y=wm.getContext('2d',{willReadFrequently:true});y.clearRect(0,0,mw,mh);y.drawImage(im,(q+z)%pr*mw,my+((q+z)/pr|0)*mh,mw,mh,0,0,mw,mh);const I=y.getImageData(0,0,mw,mh),d=I.data;for(let i=0;i<d.length;i+=4){d[i]=GT[0][FILMC[d[i]]*TI[0]|0];d[i+1]=GT[1][FILMC[d[i+1]]*TI[1]|0];d[i+2]=GT[2][FILMC[d[i+2]]*TI[2]|0]}u.getContext('2d').putImageData(I,0,0);return{c:u,x:ax/w_,y:ay/h_,w:mw/w_,h:mh/h_}}))}F[f]=c;if(SH){const s=cn(Math.max(8,w_/9|0),Math.max(8,h_/9|0)),y=s.getContext('2d');y.drawImage(c,0,0,s.width,s.height);y.globalCompositeOperation='source-in';y.fillStyle='#000';y.fillRect(0,0,s.width,s.height);SH[f]=s}return c};else
 /* a picture is lit when it is first needed; the rest follow a few at a time */
 A.get=f=>{if(F[f])return F[f];if(!A.im)return F.find(x=>x);const D=px(im,f%C*cw,(f/C|0)*ch,cw,ch,w,H_),d=D.data,g=px(im,f%(2*C)*cw/2,rw*ch+(f/(2*C)|0)*(fi?ch>>1:0),cw/2,ch/2,w,H_).data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const a=G22[g[i]]*kl*1.25+G22[g[i+1]]*kr*1.25,z=G22[g[i+2]]*rb;const r=d[i],q1=d[i+1],q2=d[i+2],mx=Math.max(r,q1,q2)||1,sa=1-Math.min(r,q1,q2)/mx,sk=r>=q1&&q1>=q2-2&&sa>.12&&sa<.62&&mx>46?Math.min(1,(sa-.12)*7)*Math.min(1,(.62-sa)*9):0;let v0=G22[r]*(L.a[0]+L.k[0]*a+L.b[0]*z)+L.b[0]*z*.035,v1=G22[q1]*(L.a[1]+L.k[1]*a+L.b[1]*z)+L.b[1]*z*.035,v2=G22[q2]*(L.a[2]+L.k[2]*a+L.b[2]*z)+L.b[2]*z*.035;const y=v0*.27+v1*.63+v2*.1,m=TC[Math.min(2047,y*1024|0)],S_=1.16+.30*sk;v0=(y+(v0-y)*S_)*m*(1+.10*sk);v1=(y+(v1-y)*S_)*m*(1+.005*sk);v2=(y+(v2-y)*S_)*m*(1-.12*sk);d[i]=D22[Math.min(2048,Math.max(0,v0)*1024|0)];d[i+1]=D22[Math.min(2048,Math.max(0,v1)*1024|0)];d[i+2]=D22[Math.min(2048,Math.max(0,v2)*1024|0)]}
  for(let i=0;i<d.length;i+=4){d[i]=GT[0][d[i]];d[i+1]=GT[1][d[i+1]];d[i+2]=GT[2][d[i+2]]}const c=cn(w,H_),x=c.getContext('2d');x.putImageData(D,0,0);F[f]=c;if(SH){const s=cn(Math.max(8,w/9|0),Math.max(8,H_/9|0)),y=s.getContext('2d');y.drawImage(c,0,0,s.width,s.height);y.globalCompositeOperation='source-in';y.fillStyle='#000';y.fillRect(0,0,s.width,s.height);SH[f]=s}return c};
 A.im=im;A.get(0);if(N>1)A.get(1);let k=2,timer=0,disposed=false;A.dispose=()=>{if(disposed)return;disposed=true;clearTimeout(timer);A.im?.close?.();A.im=null;F.length=0;if(SH)SH.length=0;if(A.M)A.M.length=0;A.wk=A.wm=null};const more=()=>{if(disposed)return;if(k>=N){A.im?.close?.();A.im=null;return}const z=performance.now();A.get(k++);timer=setTimeout(more,Math.max(8,(performance.now()-z)*1.2))};timer=setTimeout(more,60);return A};
const bmp=async u=>{const r=await fetch(u);if(!r.ok)throw Error(u);return createImageBitmap(await r.blob())};
const loadShot=async s=>{const j=await(MT??=fetch('moments.json').then(r=>r.json())),m=j.plates[s.p],L=LT[m.lt],ld_=s.m&&m.ld!='b'?(m.ld=='l'?'r':'l'):m.ld;if(j.hd[s.s]?.[13]?.b&&ld_!='b')s.f=ld_=='r'?1:0;/* the light on the actors comes from where the place has it */const[P,A]=await Promise.all([bmp('pl/c_'+s.p+'.webp'),castOf(s.s,L,m.ld,s.f,s.d)]);
 const sm=cn(P.width/2|0,P.height/2|0),x=sm.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(P,0,0,sm.width,sm.height);const s2=cn(sm.width/2.2|0,sm.height/2.2|0);s2.getContext('2d').drawImage(sm,0,0,s2.width,s2.height);x.globalAlpha=.75;x.drawImage(s2,0,0,sm.width,sm.height);A.solo=/^(say|elijahcall|kingrage|kingold|psalmist|josegypt|peterspeaks|pharno|estherking)/.test(s.s);let pc=sm;if(!A.close){pc=cn(P.width,P.height);pc.getContext('2d').drawImage(P,0,0)}P.close?.();return{shot:s,m,P:grade(pc,m.lt),PW:1440,PH:1280,A,L}};
const ease=x=>x*x*(3-2*x),U=514;/* pixels of the place for one body height */
/* a slow device draws a smaller picture rather than a jerky one */
let RBW,QL=1,qn=0,qs=0,ql=0;const pace=()=>{const n=performance.now(),d=n-ql;ql=n;if(d>1500||T-cur.t0<2.5){qn=qs=0;return}qn++;qs+=d;if(qn<14)return;const a=qs/qn;qn=qs=0;if(a>46&&QL>.61){QL=Math.max(.6,QL*Math.max(.75,Math.min(.9,Math.sqrt(38/a))));size();if(!D2){c3.width=cv.width;c3.height=cv.height}}};
// Mix premultiplied RGBA in a bounded scratch surface, then composite once.
// Drawing the first pose opaque and the second translucent leaves a ghost
// silhouette wherever the incoming pose is transparent (hands, feet, hair).
const poseScratch={actor:null,shadow:null};
function blendPose(a,b,f,key,w,h){
 if(!a)return b;if(!b||a===b||!(f>0))return a;if(f>=1)return b;
 const W=Math.max(1,Math.min(a.width,32*Math.ceil(w/32))),H=Math.max(1,Math.min(a.height,32*Math.ceil(h/32)));
 const c=poseScratch[key]??=(cn(W,H));if(c.width!==W)c.width=W;if(c.height!==H)c.height=H;
 const x=c.getContext('2d');x.globalAlpha=1;x.globalCompositeOperation='source-over';x.clearRect(0,0,W,H);
 x.imageSmoothingQuality='high';x.globalAlpha=1-f;x.drawImage(a,0,0,W,H);
 x.globalCompositeOperation='lighter';x.globalAlpha=f;x.drawImage(b,0,0,W,H);
 x.globalAlpha=1;x.globalCompositeOperation='source-over';return c;
}
// A shot clock rather than an independently stuttering sprite oscillator.
// Keep authored one-shots one-way, slow down at ping-pong turns, and retain
// explicitly hard cuts and authored loops.
function sampleMotion(clip,elapsed){
 const N=clip.N,last=Math.max(0,N-1),fps=clip.fps*(clip.smooth?1:.8),t=Math.max(0,elapsed);
 if(last===0)return [0,0,0];
 let pos=0;
 if(clip.way==='L')pos=(t*fps)%N;
 else if(clip.way==='O'){
  const duration=last/fps, u=Math.min(1,t/Math.max(.001,duration));
  // Smooth acceleration/deceleration at the endpoints, not within every frame.
  pos=last*(u*u*(3-2*u));
 }else{
  const leg=last/fps,hold=Math.min(.32,leg*.18),cycle=2*(leg+hold);
  const phase=t%cycle,back=phase>=leg+hold,along=Math.min(1,(phase%(leg+hold))/leg);
  // Ease only the ends; maintain almost constant speed through the core.
  const edge=Math.min(.20,Math.max(.06,1.5/last));
  const e=along<edge?along*along*(2*edge-along)/(edge*edge):
   along>1-edge?1-(1-along)*(1-along)*(2*edge-(1-along))/(edge*edge):along;
  pos=last*(back?1-e:e);
 }
 const i0=Math.min(last,Math.floor(pos)),i1=clip.way==='L'?(i0+1)%N:Math.min(last,i0+1);
 return [i0,i1,clip.hard?0:pos-i0];
}
function cameraProfile(actor,close,solo,elapsed,reverse){
 const action=/^(davidrun|cainstrike|fall|baaldance|strip|liondens|noahrainbow|runembrace)/.test(actor);
 const sacred=/^(manger|emptytomb|noahpray|abraise|breadbreak|supper|psalmist|elijahpray)/.test(actor);
 const duration=sacred?14:action?8:close?12:11;
 const amount=sacred?.028:action?.065:solo?.040:close?.048:.060;
 const e=ease(Math.min(1,Math.max(0,elapsed/duration)));
 return {e,zoom:1+(reverse?1:-1)*amount*(.5-e),drift:action?.005:.0025};
}
function draw3(){if(!film.off)pace();const g=cx2,W=cv.width,H=cv.height,c=cur,s=c.shot,m=c.m,A=c.A,[l,b,r,t]=A.box,mid=(l+r)/2,wd=r-l,as=W/H,fl=s.f?-1:1;
 const prf=cameraProfile(s.s,A.close,A.solo,T-c.t0,s.z),e=prf.e,need=(Math.min(wd,A.close?(A.solo?.36:.56):1.12)+.07)/as;let h=A.close?Math.max(A.solo?.62:.66,need,(t-b)*(A.solo?1.30:1.38)):b>.03?Math.max(.98,(t-b)*1.35):Math.max(1.42,need,(t-b)*1.35);h=Math.min(2.3,h)*prf.zoom;
 const over=A.solo?0:Math.max(0,wd+.05-h*as)/2,pan=over*(s.f?1-2*e:2*e-1),sx=prf.drift*Math.sin((T-c.t0)*.31)*h,sy=prf.drift*.6*Math.sin((T-c.t0)*.24)*h,X=fl*mid+(A.close?s.o*.022:s.o*.045)*h*(over?0:1)+pan+sx,by=A.close?(s.s=='manger'?b-(bare?.10:.20)*h:bare?b+.012:b-.085*h):b>.03?b-(bare?.02:.13)*h:-.235*h;/* bottom of the view, body heights */
 const k=H/h,V=y=>H-(y-by-sy)*k,ux=x=>W/2+(x-X)*k;
 /* the place: horizon stays at eye height */
 const zf=k*c.PH/(U*H)*H/c.PH,q=A.close?Math.max(H/c.PH*1.12,W/c.PW*1.1,k/U*.42):Math.max(k/U,H/c.PH*1.02,W/c.PW*1.04);let py=V(1.45/1.95)-m.hy*c.PH*q,pxx=W/2-(c.PW/2+(s.x*150+X*U*.8)*(1))*q;py=Math.min(0,Math.max(H-c.PH*q,py));if(!A.close)py=Math.min(0,V(0)-m.foot*c.PH*q);pxx=Math.min(0,Math.max(W-c.PW*q,pxx));
 g.globalAlpha=1;g.globalCompositeOperation='source-over';g.imageSmoothingQuality=QL<1?'low':'medium';g.fillStyle='#05070a';g.fillRect(0,0,W,H);
 g.save();if(s.m){g.translate(W,0);g.scale(-1,1)}g.drawImage(c.P,pxx,py,c.PW*q,c.PH*q);
 const QX=u=>pxx+u*c.PW*q,QY=v=>py+v*c.PH*q,QH=c.PH*q;
 for(const[i,f]of(m.fire||[]).entries()){g.globalCompositeOperation='lighter';const hh=f[2]*1.5*QH,ww=hh*.62,a=T*15+i*9,n=Math.floor(a),z=a-n,x0=QX(f[0])-ww/2,y0=QY(f[1])-hh*.96,G=g.createRadialGradient(QX(f[0]),QY(f[1])-hh*.4,0,QX(f[0]),QY(f[1])-hh*.4,hh*2.6);G.addColorStop(0,`rgba(255,150,60,${.33+.06*Math.sin(T*9+i*3)+.03*Math.sin(T*23+i)})`);G.addColorStop(1,'rgba(255,100,20,0)');g.fillStyle=G;g.fillRect(QX(f[0])-hh*2.6,QY(f[1])-hh*3,hh*5.2,hh*5.2);g.globalAlpha=(1-z)*.95;g.drawImage(flm(n%FN),x0,y0,ww,hh);g.globalAlpha=z*.95;g.drawImage(flm((n+1)%FN),x0,y0,ww,hh);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 if(m.fx?.includes('water')){const y0=m.wy||m.hy+.03;g.save();g.globalCompositeOperation='lighter';g.fillStyle='#fff';for(let i=0;i<46;i++){const u=(i*.618)%1,v=y0+(i*.377%1)**1.6*.10,a=Math.max(0,Math.sin(T*1.6+i*2.1))**6*.35;g.globalAlpha=a;g.fillRect(QX(u),QY(v),QH*.010*(1+v),Math.max(1,QH*.0009))}g.restore()}
 g.restore();
 if(s.s=='noahrainbow'){const n=(RBW??=(()=>{const c=cn(320,320),x=c.getContext('2d'),G=x.createRadialGradient(160,176,118,160,176,154);[[0,'120,60,190',0],[.14,'120,80,210',.30],[.28,'70,110,230',.42],[.42,'60,190,210',.44],[.55,'90,215,100',.44],[.68,'250,230,90',.48],[.80,'255,160,60',.48],[.90,'245,75,60',.42],[1,'230,50,60',0]].forEach(([o,c,z])=>G.addColorStop(o,`rgba(${c},${z})`));x.fillStyle=G;x.fillRect(0,0,320,320);x.globalCompositeOperation='destination-in';const F=x.createLinearGradient(0,20,0,215);F.addColorStop(0,'#000');F.addColorStop(.45,'#000c');F.addColorStop(1,'#0000');x.fillStyle=F;x.fillRect(0,0,320,320);return c})()),D=Math.max(W*1.45,Math.min(H*1.1,W*1.2));g.globalCompositeOperation='hard-light';g.globalAlpha=.56+.12*Math.sin(T*.35);g.drawImage(n,W*(s.f?.56:.44)-D/2,H*.07-D*.07,D,D);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 /* actors */
 const [i0,i1,f]=sampleMotion(A,T-c.t0);
 const x0=ux(fl*mid-wd/2),y0=V(t),w=wd*k,hh=(t-b)*k,put=(im)=>{if(s.f){g.save();g.translate(x0+w,y0);g.scale(-1,1);g.drawImage(im,0,0,w,hh);g.restore()}else g.drawImage(im,x0,y0,w,hh)};
 if(A.SH){A.get(i0);A.get(i1);const fy=V(0),lr=(m.ld=='l'?1:m.ld=='r'?-1:.12)*(s.m?-1:1);g.save();g.globalAlpha=m.lt=='day'?.42:m.lt=='night'||m.lt=='storm'?.30:.46;g.transform(1,0,-lr*1.1*(m.ld=='b'?.8:1),1,lr*1.1*(m.ld=='b'?.8:1)*fy,0);/* the shadow lies on the ground */const sh=m.ld=='b'?.34:-.20;g.translate(0,fy);g.scale(1,m.ld=='b'?-sh:.20);g.translate(0,-fy);const shIm=blendPose(A.SH[i0],A.SH[i1],f,'shadow',w,hh);if(shIm){if(s.f){g.save();g.translate(x0+w,y0);g.scale(-1,1);g.drawImage(shIm,0,0,w,hh);g.restore()}else g.drawImage(shIm,x0,y0,w,hh)}g.restore();
  const G=g.createRadialGradient(0,0,0,0,0,1);G.addColorStop(0,'rgba(0,0,0,.55)');G.addColorStop(1,'rgba(0,0,0,0)');g.save();g.translate(x0+w/2,fy);g.scale(w*.52,k*.045);g.fillStyle=G;g.beginPath();g.arc(0,0,1,0,7);g.fill();g.restore()}
 put(blendPose(A.get(i0),A.get(i1),f,'actor',w,hh));
 if(A.M){const o=mouthNow(),j=f>.5?i1:i0,P=A.M[j]||A.M[i0];for(const p of P||[])for(let z=0;z<2;z++){const a=z?o:1;if(a<.03)continue;const q=p[z],X=s.f?x0+w-(q.x+q.w)*w:x0+q.x*w,Y=y0+q.y*hh;g.globalAlpha=a;if(s.f){g.save();g.translate(X+q.w*w,Y);g.scale(-1,1);g.drawImage(q.c,0,0,q.w*w,q.h*hh);g.restore()}else g.drawImage(q.c,X,Y,q.w*w,q.h*hh)}g.globalAlpha=1}
 /* air */
 if(m.lt=='eve'||m.lt=='heaven'){g.globalCompositeOperation='screen';const G=g.createRadialGradient(W*(s.m?.75:.25),H*.25,0,W*(s.m?.75:.25),H*.25,H*.8);G.addColorStop(0,'rgba(255,170,90,.25)');G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over'}
 if(m.shaft){}
 g.fillStyle=m.lt=='night'?'#a9c0ea':'#ffe9c4';for(let i=0;i<18;i++){const u=((i*.618+.010*T*((i%5)-2))%1+1)%1,v=((i*.7548-T*.008*(1+i%3))%1+1)%1;g.globalAlpha=.16+.16*Math.sin(T*.8+i*3);g.beginPath();g.arc(u*W,v*H,H*(.0011+.0006*(i%3)),0,7);g.fill()}g.globalAlpha=1;
 if(m.lt=='storm'){g.strokeStyle='#c4d0de';g.lineWidth=Math.max(1,H/900);g.globalAlpha=.20;g.beginPath();for(let i=0;i<120;i++){const u=(i*.618)%1*W*1.25,v=((i*.7548+T*(1.7+i%5*.14))%1)*H*1.15-H*.08,x=u-v*.09;g.moveTo(x,v);g.lineTo(x-H*.007,v+H*.05)}g.stroke();g.globalAlpha=1}
 if(0){const c1=FGC(s),lw=W>H*.8?H*.62:W*.74,sd=s.f?1:-1,dx=(sd>0?W*.95:W*.05)-lw/2+sx*k*1.6,dy=H-lw*(bare?.66:1.0)+Math.sin(T*.5)*H*.003;g.globalAlpha=.97;g.drawImage(c1,dx,dy,lw,lw);g.globalAlpha=1}
 /* glow of the bright parts, then one grade over place and people */
 {const b=BL||(BL=cn(54,96)),x=b.getContext('2d');x.globalCompositeOperation='copy';x.imageSmoothingQuality='high';x.drawImage(cx2.canvas,0,0,54,96);x.globalCompositeOperation='multiply';x.drawImage(b,0,0);x.drawImage(b,0,0);x.globalCompositeOperation='source-over';g.globalCompositeOperation='screen';g.globalAlpha=.22;g.drawImage(b,0,0,W,H);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 g.drawImage(vig(W,H,(T*12|0)%3),0,0)}

let BL,GN_,FG_={};const GN=()=>GN_??=(()=>{const c=cn(256,256),x=c.getContext('2d'),D=x.createImageData(256,256);for(let i=0;i<D.data.length;i+=4){const v=128+(Math.random()+Math.random()-1)*120;D.data[i]=D.data[i+1]=D.data[i+2]=v;D.data[i+3]=255}x.putImageData(D,0,0);return c})();
/* someone listening, close to the camera and out of focus */
const FGC=s=>{const v=(s.x+s.o+20)%4,L=cur.L,k=[s.p,v,s.f].join();return FG_[k]??=(()=>{const n=44,c=cn(n,n),x=c.getContext('2d'),col=[[74,58,44],[46,54,66],[92,44,34],[70,66,54]][v],cl=(q,a)=>`rgb(${q.map((z,i)=>Math.min(255,z*(L.a[i]*1.1+L.k[i]*a))|0)})`;x.fillStyle=cl(col,.10);x.beginPath();x.moveTo(3,n);x.quadraticCurveTo(5,27,15,24);x.quadraticCurveTo(22,21,29,24);x.quadraticCurveTo(40,27,42,n);x.fill();const hair=v%2?col.map(z=>z*1.25):[40,28,22];x.fillStyle=cl(hair,.12);x.beginPath();x.ellipse(22,15,7.2,9,0,0,7);x.fill();if(v%2){x.beginPath();x.moveTo(14.5,14);x.quadraticCurveTo(13,25,11,28);x.lineTo(33,28);x.quadraticCurveTo(31,25,29.5,14);x.fill()}/* rim of light on the side of the light */x.globalCompositeOperation='source-atop';const sd=s.f?-1:1,G=x.createLinearGradient(sd>0?n:0,0,sd>0?n*.55:n*.45,0);G.addColorStop(0,cl([190,170,150],.7));G.addColorStop(1,'rgba(0,0,0,0)');x.globalAlpha=.55;x.fillStyle=G;x.fillRect(0,0,n,n);x.globalAlpha=1;x.globalCompositeOperation='source-over';const b=cn(n,n),y=b.getContext('2d');y.globalAlpha=1/9;y.globalCompositeOperation='lighter';for(let a=-1;a<2;a++)for(let e=-1;e<2;e++)y.drawImage(c,a*1.5,e*1.5);return b})()};

/* speech: each word opens the mouth for its vowels and closes it for m, b and p */
let VQ=[],vm=0,vt=0;const sayWord=(w,at=performance.now())=>{const L=(w||'').toLowerCase().replace(/[^\p{L}]/gu,'');if(!L)return at;const G=[];for(const c of L){const v=/[aàáâäåæạɔoóòôọ]/.test(c)?1:/[eéèêëɛẹiíìîïy]/.test(c)?.62:/[uúùûüw]/.test(c)?.42:/[mbpfv]/.test(c)?0:/[a-z]/.test(c)?.22:G.length%2?.2:.85;const p=G.at(-1);if(p&&Math.abs(p-v)<.12)continue;G.push(v)}const D=Math.min(620,Math.max(130,L.length*58)),k=D/G.length;G.forEach((v,i)=>VQ.push([at+i*k,v]));VQ.push([at+D,.06]);return at+D+50};
const mouthMotionPreference=matchMedia('(prefers-reduced-motion:reduce)');
const mouthNow=()=>{if(mouthMotionPreference.matches){VQ=[];vm=vt=mouthNow.v=0;return 0}const n=performance.now();while(VQ.length&&VQ[0][0]<=n){vm=VQ.shift()[1];vt=n}if(!VQ.length&&n-vt>160)vm=0;mouthNow.v=(mouthNow.v||0)+(vm-(mouthNow.v||0))*.42;return mouthNow.v};
/* without a voice the words on the screen set the pace */
const sayText=t=>{VQ=[];let at=performance.now()+900;for(const w of(t||'').split(/\s+/)){at=sayWord(w,at);if(/[,;:.?!]$/.test(w))at+=260}};
if(bare)addEventListener('message',e=>{if(e.data?.w!=null)sayWord(e.data.w)});
