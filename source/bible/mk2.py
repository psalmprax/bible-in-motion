s=open('../seven/engine.js').read()
def r(a,b,n=1):
    global s
    assert a in s,a[:80];s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
r("quake:0,walk:0,s:{}","quake:0,walk:0,inl:0,dry:0,room:0,gold:0,part:0,bow:0,s:{}")
cut("const TREE=0","/* sprite:","")
cut("const LAMB=10","const MOODS","""/* every figure: which layer it stands in, how it moves, and a natural place and size for it */
const FAR=0,SEA=1,GND=2;
const FIG={tree:[GND,1,.16,-.06,.43],flock:[GND,9,.05,-.095,.2],shepherd:[GND,2,-.07,-.085,.225],animals:[GND,9,0,-.10,.34],table:[GND,0,0,-.125,.22],lamb:[GND,9,.05,-.10,.10],carry:[GND,2,-.02,-.09,.25],elijah:[GND,2,-.04,-.095,.205],
 woman:[GND,2,.07,-.092,.205],king:[GND,2,-.05,-.092,.225],soldiers:[GND,2,.04,-.095,.26],soldier:[GND,2,.09,-.092,.25],angel:[GND,2,.04,-.075,.225],kneel:[GND,0,-.06,-.105,.125],teacher:[GND,2,-.05,-.092,.235],crowd:[GND,0,.02,-.115,.36],family:[GND,2,0,-.10,.21],heal:[GND,0,0,-.105,.235],lying:[GND,0,.02,-.11,.21],donkey:[GND,9,.05,-.10,.185],camel:[GND,9,.04,-.09,.26],lion:[GND,9,.04,-.10,.2],horse:[GND,9,.03,-.09,.25],chariot:[GND,9,.02,-.10,.31],snake:[GND,0,.07,-.105,.085],pair:[GND,0,-.03,-.10,.19],altar:[GND,0,.05,-.105,.145],throne:[GND,0,.03,-.085,.30],manger:[GND,0,.02,-.12,.135],bush:[GND,1,.07,-.085,.19],well:[GND,0,.07,-.105,.19],scroll:[GND,0,0,-.13,.25],tablets:[GND,0,.03,-.115,.16],wheat:[GND,1,.05,-.105,.34],vine:[GND,1,.05,-.10,.30],
 tent:[FAR,6,.07,-.085,.36],house:[FAR,6,.05,-.075,.30],cave:[FAR,8,.05,-.10,.62],temple:[FAR,6,.0,-.08,.40],city:[FAR,6,.0,-.085,.60],crosses:[FAR,8,.0,-.11,.56],tomb:[FAR,6,.02,-.10,.56],
 ship:[SEA,3,0,-.05,.36],boat:[SEA,3,0,-.05,.27],ark:[SEA,3,0,-.06,.44],fish:[SEA,4,0,-.12,.45],man:[SEA,5,0,.06,.2],
 dove:[GND,10,.05,.16,.10],fire:[GND,7,.05,-.10,.2],pillar:[FAR,11,.06,-.08,.75],star:[FAR,12,.06,.33,.16],glory:[FAR,13,0,.05,.6]};
const NAMES=Object.keys(FIG),LIVE={fire:1,pillar:1,star:1,glory:1};
""")
r("const full=z=>{const s={};for(const k in z.s||{})s[NAMES.indexOf(k)]=z.s[k];return","const full=z=>{const s={};for(const k in z.s||{})if(FIG[k])s[k]=z.s[k];return")
# shader
r("uniform sampler2D N,A,NM;","uniform sampler2D N,A,NM; uniform int KD[16],OR[8]; uniform vec4 LT[3]; uniform vec3 LC[3];")
r("bloom,seed,cam,walk;","bloom,seed,cam,walk,inl,dry,room,gold,part,bow;")
r("""if(i==0)q.x+=(sin(T*1.1""","""int kd=KD[i];
 if(kd==7){float n=fb(vec2(q.x*4.+s.x*9.,q.y*2.7-T*1.35)),n2=ns(vec2(q.x*11.,q.y*6.-T*2.6));float hy=q.y/(.50+.62*ns(vec2(q.x*8.+s.x*5.,T*.8)));if(hy>1.)return vec4(0);float w=.44*pow(1.-hy,.45)*smoothstep(-.02,.10,q.y+.05);float f=1.-abs(q.x+(n-.5)*.22*hy)/max(w,.01)+(n-.5)*1.3*hy+(n2-.5)*.35-hy*.38;float a=smoothstep(0.,.42,f);
  vec3 k=mix(vec3(.85,.13,.02),vec3(1.,.50,.08),smoothstep(.1,.55,f));k=mix(k,vec3(1.15,.93,.50),smoothstep(.5,1.05,f));return vec4(k*1.12*a,a*.97)*s.w;}
 if(kd==11){float n=fb(vec2(q.x*5.,q.y*4.-T*.5)),w=.105+.05*q.y+(n-.5)*.12;float a=smoothstep(w,w*.25,abs(q.x+.03*sin(q.y*7.+T*.7)))*smoothstep(0.,.06,q.y)*smoothstep(1.,.7,q.y);float hot=M[i].y;vec3 k=mix(mix(skyH,vec3(1.),.5)*(.60+n*.55),mix(vec3(.95,.30,.05),vec3(1.2,.85,.40),n*1.3-.1),hot);return vec4(k*a,a*.95)*s.w;}
 if(kd==12){vec2 e=q-vec2(0,.5);float d=length(e);float a=exp(-d*26.)*1.3+exp(-d*7.)*.35+.55*exp(-abs(e.x)*110.)*exp(-abs(e.y)*7.)+.45*exp(-abs(e.y)*130.)*exp(-abs(e.x)*9.);a*=smoothstep(.49,.25,d)*(.9+.1*sin(T*2.1));return vec4(vec3(1.,.96,.82)*a,a*.6)*s.w;}
 if(kd==13){vec2 e=q-vec2(0,.55);float d=length(e);vec2 dn=e/(d+.001);float ry=ns(dn*5.+T*.05)*.6+ns(dn*13.-T*.07)*.4;float a=(exp(-d*5.5)*.95+ry*exp(-d*4.)*.55)*smoothstep(.49,.15,d);return vec4(vec3(1.,.93,.74)*a*1.1,a*.75)*s.w;}
 if(kd==1)q.x+=(sin(T*1.1""")
r("else if(i==2||i==12||i==15)q.x+=","else if(kd==2)q.x+=");r("else if(i==3||i==14){float k","else if(kd==3){float k")
r("else if(i==4)q.y+=","else if(kd==4)q.y+=");r("else if(i==1)q.y*=","else if(kd==9)q.y*=");r("else if(i==8)q.x+=sin(T*1.1","else if(kd==5)q.x+=sin(T*1.1")
cut(" else if(i==11)q.x+=(sin(T*5."," vec2 cell=",""" else if(kd==10&&q.y>.32){float fl=.80+.20*sin(T*7.);q.y=.32+(q.y-.32)/fl;if(q.y>.99)return vec4(0);}
""")
r("if(i==0||i==13)t*=","if(kd==1||kd==8)t*=");r("if(i!=4&&i!=8)r*=","if(kd!=4&&kd!=5&&kd!=10)r*=")
cut(" vec2 e=vec2(.050,0);vec2 gr="," float ao="," vec3 nn=normalize(textureLod(NM,uv,l).rgb*2.-1.),L=normalize(vec3(sunX-s.x,max(hz+sunY-s.y-s.z*.5,.06),.17));float df=clamp(dot(nn,L),0.,1.);\n")
cut(" float ao=","vec3 above(",""" float ao=(kd==3||kd==4||kd==5||kd==10)?1.:mix(.78,1.,smoothstep(0.,.20,q.y));
 vec3 col=t.rgb*(amb*(.66+.10*nn.y)*ao+max(M[i].y,0.)+mix(sunC,vec3(dot(sunC,vec3(.34))),.35)*(.12+min(glow,1.1)*.72)*df)+sunC*r*glow*.70*(1.-room);
 for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=LT[j].xy-p;float d=length(v);col+=t.rgb*LC[j]*LT[j].w*exp(-d*7.)*(.35+.9*clamp(dot(nn,normalize(vec3(v,.12))),0.,1.));}
 if(kd==6){vec3 w=t.rgb/t.a;col+=t.a*smoothstep(.26,.40,w.r-w.b)*smoothstep(.86,.97,w.r)*vec3(1.,.62,.26)*(1.1-.7*min(1.,dot(amb,vec3(.3))));}
 return vec4(max(col,0.),t.a)*s.w;}
void put(inout vec3 c,int i,vec2 p){vec4 b=spr(i,p);c=c*(1.-b.a)+b.rgb;}
""")
r(" if(birds>.01)for("," if(bow>.01){float r=(length(p-vec2(cx+.02,hz-.10))-.44)/.055;if(r>0.&&r<1.){vec3 k=clamp(vec3(1.6-abs(r-1.)*3.4,1.35-abs(r-.52)*3.2,1.5-abs(r-.12)*3.2),0.,1.);c+=k*bow*.34*smoothstep(0.,.2,r)*smoothstep(1.,.8,r)*smoothstep(0.,.05,y);}}\n if(birds>.01)for(")
r("+ns(vec2(p.x*230.,1.))*.007:-1.;","+ns(vec2(p.x*230.,1.))*.007*(1.-dry)+inl*.064:-1.;")
r(" else if(p.y>=hz)c=above(p);"," else if(room>.995)c=vec3(0);\n else if(p.y>=hz)c=above(p);")
cut("  vec4 r=spr(3,vec2(p.x+of*.5"," if(hover>.01&&p.y>=hz)","  for(int i=3;i<6;i++)if(KD[i]==3){vec4 r=spr(i,vec2(p.x+of*.5,2.*S[i].y-p.y+S[i].z*.1+of));c=mix(c,r.rgb/max(r.a,.01)*.55,r.a*.42*(1.-wave));}}\n")
cut("  if(i==2){vec4 b=spr(14,p)","  if(wa>.0)","  if(i==2)for(int j=3;j<6;j++)if(KD[j]==3||under<.5)put(c,j,p);\n")
cut(" vec4 b=spr(13,p);"," if(ground>.01){"," for(int i=0;i<3;i++)put(c,i,p);\n")
r("vec3 g=land*(.38+n*.75+bl*.34)*(amb*.62+.36);g+=","vec3 g=land*mix(.38+n*.75+bl*.34,.80+n*.34+.10*sin((d*90.+n*7.)*(1.-d))*smoothstep(.0,.05,d),dry)*(amb*.62+.36);g+=")
cut("   for(int i=0;i<16;i++){if(i==3","   c=mix(c,g,a);","   for(int i=6;i<14;i++){vec4 q=S[i];if(q.w>.01&&KD[i]!=7&&KD[i]!=10){vec2 e=(p-vec2(cx-cam+q.x,q.y+.004));float sn=q.x-sunX;e.x-=clamp(sn*3.,-1.,1.)*max(0.,-e.y)*2.6;e/=vec2(q.z*.34,e.y>0.?q.z*.03:q.z*.17);g*=1.-.62*q.w*exp(-dot(e,e)*1.3);}}\n   for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=(p-LT[j].xy+vec2(0,LT[j].z*.4))*vec2(1.,2.2);g+=land*LC[j]*LT[j].w*exp(-length(v)*7.)*1.1;}\n")
cut(" b=spr(0,p);c=mix("," if(ground>.3&&","""
 if(part>.01){float ax=abs(p.x-cx+cam),sd=sign(p.x-cx+cam),dn=max(0.,hz-p.y);float e=.105+dn*.62+.02*sin(p.y*23.+T*.8+sd)+.02*ns(vec2(p.y*14.,sd*4.+T*.3));float H=hz+(.10+ax*.95)*part+.03*ns(vec2(p.x*12.,T*.5))+.012*ns(vec2(p.x*46.,T));
  float a=smoothstep(e,e+.006,ax)*smoothstep(H,H-.006,p.y)*part;if(a>0.){float dp=ax-e;float n=fb(vec2(dp*9.+3.*sd,p.y*5.-T*.35+dp*3.)),n2=ns(vec2(dp*60.,p.y*7.-T*1.3));vec3 k=mix(vec3(.03,.24,.30),vec3(.10,.55,.60),n)*(amb*.7+.3);k+=vec3(.35,.8,.8)*pow(n2*n,2.)*.9;k=mix(k,vec3(.85,.95,.97)*(amb*.6+.4),max(smoothstep(.03,0.,dp-.004)*.75,smoothstep(.028,0.,H-p.y)*.85)*(.45+.55*n2));k+=sunC*glow*.22*exp(-dp*9.);c=mix(c,k,a);}}
 if(room>.01){vec2 w=vec2(p.x-cx+cam*.6,p.y);float fl=hz-.045,ax=abs(w.x);vec3 st=mt,k;float win=0.;vec2 W=vec2(-.155,hz+.30);vec2 wq=w-W;float ar=max(abs(wq.x)-.042,wq.y-.05-sqrt(max(0.,.042*.042-wq.x*wq.x)));ar=max(ar,-wq.y-.075);win=smoothstep(px*2.,-px,ar);
  if(w.y>fl){vec2 b=vec2(w.x*8.5,(w.y-fl)*19.);b.x+=.5*mod(floor(b.y),2.);vec2 f=fract(b),i=floor(b);float m=smoothstep(0.,.045,min(f.x,1.-f.x))*smoothstep(0.,.09,min(f.y,1.-f.y));float n=fb(w*26.),h=h1(i);k=st*(.55+.18*h+.45*n)*(.62+.38*m);float lit=exp(-length((w-vec2(.02,fl+.10))*vec2(1.6,1.))*2.4);k*=.42+.75*lit;
   k=mix(k,min(skyH*1.15+.12,1.25),win);k*=1.-.45*smoothstep(.012,.0,abs(ar))*(1.-win);float cor=smoothstep(.0,.05,w.y-fl);k*=.6+.4*cor;}
  else{float d=fl-w.y,z=1./(d+.055);vec2 b=vec2(w.x*z*.62,z*1.1);vec2 f=fract(b);float m=smoothstep(0.,.05,min(f.x,1.-f.x))*smoothstep(0.,.05,min(f.y,1.-f.y));float n=fb(vec2(w.x*z*2.,z*4.));float ck=mod(floor(b.x)+floor(b.y),2.);k=mix(st*.8,mix(st,vec3(.62,.44,.20),.35),gold*ck*.8)*(.50+.45*n)*(.72+.28*m);k*=.50+.6*exp(-length((w-vec2(.05,fl-.06))*vec2(1.3,2.6))*2.3);
   k+=skyH*glow*.32*smoothstep(.06,.0,abs(w.x-.035-d*.35)-.035-d*.10)*smoothstep(.02,.05,d)*smoothstep(.22,.08,d);}
  if(gold>.01){for(int q=0;q<2;q++){float f=float(q),X=q==0?.265:.44,rw=q==0?.030:.024;float u=(ax-X)/rw;float bt=fl-.02+f*.012;if(abs(u)<1.45&&w.y>bt){float cap=smoothstep(.03,.0,w.y-bt)+smoothstep(hz+.42,hz+.45,w.y);float ww=1.+.38*min(cap,1.);if(abs(u)<ww){float nz=sqrt(max(0.,1.-u*u/(ww*ww)));float fu=.82+.18*cos(u*16.);vec3 cc=mix(st*1.35,vec3(.80,.55,.20),clamp(cap,0.,1.)*.9)*(.22+.85*nz*fu)*(.8+.3*sin(u*1.3-.7*sign(w.x)));k=mix(k,cc,gold);}}}
   float dr=smoothstep(0.,.006,w.y-hz-.445-.03*cos(w.x*26.));k=mix(k,vec3(.34,.035,.06)*(.55+.45*sin(w.x*85.)*.5+.3),dr*gold);}
  vec2 bd=w-W;float t=(bd.x*.62-bd.y*1.)/1.18,off=abs(bd.x*1.+bd.y*.62)/1.18;float beam=smoothstep(.055+t*.13,.01,off)*smoothstep(0.,.05,t)*exp(-t*2.6);k+=skyH*(sunC*.7+.3)*beam*(.10+.42*glow)*(.75+.4*fb(vec2(w.x*7.-T*.03,w.y*7.+T*.02)));
  k*=amb*.55+.45;for(int j=0;j<3;j++)if(LT[j].w>.01)k+=st*LC[j]*LT[j].w*exp(-length(p-LT[j].xy)*4.5)*.8;
  for(int i=6;i<14;i++){vec4 q=S[i];if(q.w>.01&&KD[i]!=7&&KD[i]!=10&&p.y<q.y+.03){vec2 e=(p-vec2(cx-cam+q.x+.02,q.y))/vec2(q.z*.36,q.z*.045);k*=1.-.55*q.w*exp(-dot(e,e)*1.4);}}
  c=mix(c,k,smoothstep(0.,1.,room));for(int i=0;i<3;i++)if(KD[i]==13)put(c,i,p);}
 for(int j=0;j<8;j++){int i=OR[j];if(S[i].w>.01)put(c,i,p);}
""")
r("if(ground>.3&&bloom+valley>.05){","if(ground>.3&&bloom+valley>.05&&dry+room<.5){")
cut(" float lamp=max("," if(rain>.01)"," for(int j=0;j<3;j++)if(LT[j].w>.01){float d=length((p-LT[j].xy)*vec2(1.,.85)),sz=max(LT[j].z,.02);c+=LT[j].w*LC[j]*(exp(-d*4.2/min(1.,sz*5.))*.34+exp(-d*5./sz)*.30)*(.93+.07*sin(T*9.+float(j))*sin(T*5.3));}\n")
r("   vec4 k=spr(4,p);vec3 kc=k.rgb/max(k.a,.01);kc=mix(kc,u,.22);","   for(int j=3;j<6;j++){vec4 k=spr(j,p);if(k.a<.01||KD[j]==3)continue;if(KD[j]==5){u=mix(u,k.rgb/max(k.a,.01),k.a);continue;}vec3 kc=k.rgb/max(k.a,.01);kc=mix(kc,u,.22);")
r("smoothstep(S[4].y+S[4].z*.35,S[4].y+S[4].z*.75,p.y);u=mix(u,kc,k.a);\n   k=spr(8,p);u=mix(u,k.rgb/max(k.a,.01),k.a);","smoothstep(S[j].y+S[j].z*.35,S[j].y+S[j].z*.75,p.y);u=mix(u,kc,k.a);}\n   ")
r("deep=mix(deep,vec3(.006,.04,.065),under);","deep=mix(deep,vec3(.006,.04,.065),under);deep=mix(deep,mt*.05+.018,room);")
# drawn art out, loader in
cut("const AT=document","/* ---------- Renderer","")
r("/* ---------- Renderer ---------- */\ngl=","/* ---------- Renderer ---------- */\nconst gl=")
r("o.S=[];for(let i=0;i<16;i++){const q=s.s[i];o.S.push(q?[q[0],q[1],q[2],1,q[4]||0,q[3]||0]:null)}return o","o.F={};for(const n in s.s){const q=s.s[n];if(q)o.F[n]=[q[0],q[1],q[2],1,q[4]||0,q[3]||0]}return o")
cut(" tex(1,()=>","function size()",""" for(const u of[1,2])tex(u,()=>{gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texStorage2D(gl.TEXTURE_2D,9,gl.RGBA8,2048,2048);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)},gl.CLAMP_TO_EDGE);
 gl.uniform1i(U.N,0);gl.uniform1i(U.A,1);gl.uniform1i(U.NM,2);for(const s of slots)if(s.n&&pic[s.n]?.ok)fill(s)}
/* The stage has 14 places: 3 far away, 3 on the water, 8 on the ground. A figure's picture is fetched the first time it is
   needed and painted into its place, so memory stays the same however many figures the Bible calls for.
   Each picture is two halves: its colours, and which way every point faces, so the live light can fall on it. */
const LAY=[[0,3],[3,6],[6,14]],slots=[...Array(16)].map((_,i)=>({i,n:null,v:null,on:0}));
const pic={},half=document.createElement('canvas');half.width=half.height=512;const hx=half.getContext('2d',{willReadFrequently:false});
function want(n){if(LIVE[n]||pic[n])return;const p=pic[n]={ok:false},i=new Image();i.onload=()=>{p.ok=true;p.i=i;for(const s of slots)if(s.n==n&&pr)fill(s);dirty=1};i.onerror=()=>{delete pic[n]};i.src='art/'+n+'.webp'}
function fill(s){const im=pic[s.n].i;for(const h of[0,1]){hx.clearRect(0,0,512,512);hx.drawImage(im,h*512,0,512,512,0,0,512,512);gl.activeTexture(gl.TEXTURE1+h);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,h==0);gl.texSubImage2D(gl.TEXTURE_2D,0,s.i%4*512,(s.i/4|0)*512,gl.RGBA,gl.UNSIGNED_BYTE,half);gl.generateMipmap(gl.TEXTURE_2D)}s.on=1;dirty=1}
function cast(){for(const n in goal.F){want(n);if(slots.some(s=>s.n==n))continue;const[a,b]=LAY[FIG[n][0]],c=slots.slice(a,b).filter(s=>!goal.F[s.n]).sort((x,y)=>(x.v?x.v[3]:0)-(y.v?y.v[3]:0))[0];if(!c)continue;c.n=n;c.v=null;c.on=0;if(LIVE[n])c.on=1;else if(pic[n]?.ok&&pr)fill(c)}}
""")
cut(" for(let i=0;i<16;i++){const g=goal.S[i];"," const th=story"," for(const s of slots){if(!s.n)continue;const g=goal.F[s.n];if(g){if(!s.on)continue;if(!s.v||s.v[3]<.02)s.v=[...g.slice(0,3),s.v?s.v[3]:0,g[4],g[5]];for(let j=0;j<6;j++)s.v[j]+=(g[j]-s.v[j])*k}else if(s.v){s.v[3]*=Math.max(0,1-k*1.6);if(s.v[3]<.004){s.n=null;s.v=null}}else s.n=null}\n")
cut(" const S=new Float32Array(64)"," gl.uniform4fv(U.S,S)",""" const S=new Float32Array(64),M=new Float32Array(32),Q=new Int32Array(16),asp=cv.clientWidth/cv.clientHeight,sq=asp<.6?Math.max(.8,asp/.5):1,lt=[];
 for(const s of slots){if(!s.v)continue;let[x,y,z,a,r,l]=s.v;const n=s.n,k=FIG[n][1];y+=hz;Q[s.i]=k;
  if(k==3){const w=c.wave;y+=w*.03*sw(x,1.5)-.012*w;r+=w*.075*(sw(x+.05,1.5)-sw(x-.05,1.5))+.012*Math.sin(T*.8)}
  if(k==2&&c.walk>.01&&!calm.matches){const t=T*2.7+s.i;y+=c.walk*.0045*Math.abs(Math.sin(t))*(z/.2);r+=c.walk*.022*Math.sin(t);x+=c.walk*.012*Math.sin(T*.21)}
  if(k==4){y+=.012*Math.sin(T*.7);r+=.02*Math.sin(T*.5);if(c.under>.5)x+=.012*Math.sin(T*.35)}
  if(k==5){y+=.01*Math.sin(T*.6);r+=.08*Math.sin(T*.4)}
  if(k==9)y+=.0008*Math.sin(T*1.3);if(k==10){y+=.014*Math.sin(T*.9);x+=.02*Math.sin(T*.45)}
  S.set([x*sq,y,z*sq,a],s.i*4);M.set([r,l],s.i*2);
  const L={fire:[0,.38,.30,.72,1,.46,.14],pillar:[0,.45,.5,l>.4?.8:0,1,.5,.18],table:[.123,.485,.06,.8*(1.15-Math.min(1,(c.amb[0]+c.amb[1]+c.amb[2])/3)),1,.62,.26],scroll:[.36,.36,.06,.6,1,.62,.26],angel:[0,.6,.35,.75,1,.93,.74],glory:[0,.55,.6,.45,1,.92,.72],manger:[-.08,.7,.18,.55,1,.80,.46],tent:[.11,.36,.06,.5,1,.6,.25],tomb:[-.03,.35,.2,.45,1,.86,.55],star:[0,.5,.1,.25,.9,.95,1]}[n];
  if(L&&L[3]*a>.02)lt.push([cxv-cam_+(x+L[0]*z)*sq,y+L[1]*z*sq,L[2]*Math.min(1,z*3),L[3]*a,L[4],L[5],L[6]]);else if(n=='shepherd'&&c.valley>.05)lt.push([cxv-cam_+(x+.18*z)*sq,y+.66*z*sq,.06,c.valley*a,1,.62,.26])}
 const LT=new Float32Array(12),LC=new Float32Array(9);lt.sort((a,b)=>b[3]-a[3]).slice(0,3).forEach((q,i)=>{LT.set(q.slice(0,4),i*4);LC.set(q.slice(4),i*3)});
 gl.uniform1iv(U.KD,Q);gl.uniform1iv(U.OR,new Int32Array([6,7,8,9,10,11,12,13].sort((a,b)=>S[b*4+1]-S[a*4+1])));gl.uniform4fv(U.LT,LT);gl.uniform3fv(U.LC,LC);
""")
r(" for(const[k,v]of[['T',T]"," cam_=calm.matches?0:.014*Math.sin(T*.16)+(px_+=(mx_-px_)*.05)+c.quake*.007*(Math.sin(T*41)+Math.sin(T*67));\n for(const[k,v]of[['T',T]")
i=s.index("['cam',calm.matches");j=s.index("]])gl.uniform1f",i);s=s[:i]+"['cam',cam_"+s[j:]
r("let mx_=0,px_=0;","let mx_=0,px_=0,cam_=0;")
r("const show=(z,snap)=>{goal=flat(full(z));if(cur)cur.seed=goal.seed;if(snap||!cur)cur=structuredClone(goal);dirty=1;tune()};","const show=(z,snap)=>{goal=flat(full(z));if(cur)cur.seed=goal.seed;if(snap||!cur){cur=structuredClone(goal);if(snap)for(const s of slots)if(!goal.F[s.n]){s.n=null;s.v=null}}cast();dirty=1;tune()};")
r("return{NAMES,","return{NAMES,FIG,soon(z){for(const n in z.s||{})if(FIG[n])want(n)},get ready(){return Object.keys(goal.F).every(n=>LIVE[n]||pic[n]?.ok)},slots,")
r("if(!dirty)return;step(1);draw();dirty=0;return","if(!dirty)return;dirty=0;step(1);draw();return")
r("Math.max(0,1-k*1.6)*(1","Math.max(0,1-k*1.6)*(1") if False else None
r("set('sea',(s.ground>.5?.05:.16)","set('sea',(s.room>.5?.0:s.inl>.5?.012:s.ground>.5?.05:.16)")
open('engine.js','w').write(s);print(len(s))
