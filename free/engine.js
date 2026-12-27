/* Living Scripture engine: skies, land, water and weather are drawn live in code; the figures are sculpted in 3D and lit by the live sun. */
const Engine=cv=>{
const calm=matchMedia('(prefers-reduced-motion:reduce)');
const H=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)/255);
/* sprite: [x, height above/below the horizon, size, extra light, tilt] */
const base={skyT:'#4a7fc0',skyH:'#cfe0ea',sunC:'#fff0cf',sea:'#1d5870',land:'#6f9a3c',mt:'#5d6f7c',amb:'#ffffff',sunX:.1,sunY:.24,disk:1,glow:.6,stars:0,moon:0,cloud:.45,storm:0,wave:0,mtn:0,ground:0,valley:0,fog:.15,under:0,rain:0,birds:0,hover:0,path:0,bloom:0,seed:0,quake:0,walk:0,inl:0,dry:0,room:0,gold:0,part:0,bow:0,s:{}};
const mk=(a,...b)=>b.reduce((x,y)=>({...x,...y,s:{...x.s,...(y.s||{})}}),{...base,...a});
const DAWN={skyT:'#3d5c94',skyH:'#ffc08c',sunC:'#ffc27a',sea:'#2b4a63',land:'#7c8f3a',mt:'#5b5876',amb:'#e8c9ae',sunX:.10,sunY:.075,glow:1.05,cloud:.5};
const DAY={skyT:'#2f74bd',skyH:'#c9e3ee',sunC:'#fff2cc',sea:'#13566f',land:'#6c9d38',mt:'#4f7060',amb:'#fbf6ea',sunX:.13,sunY:.27,glow:.62};
const NIGHT={skyT:'#070d26',skyH:'#28406e',sunC:'#8fa9dc',sea:'#0a1a30',land:'#33502f',mt:'#26344e',amb:'#8799c0',sunX:-.13,sunY:.3,disk:0,glow:.18,stars:1,moon:1,cloud:.22};
const EVE={skyT:'#33306a',skyH:'#f78f62',sunC:'#ff9a55',sea:'#2b2f52',land:'#6d7636',mt:'#51456b',amb:'#d7a48f',sunX:-.09,sunY:.045,glow:1.05,cloud:.55};

/* every figure: which layer it stands in, how it moves, and a natural place and size for it */
const FAR=0,SEA=1,GND=2;
const FIG={tree:[GND,1,.16,-.06,.43],flock:[GND,9,.05,-.095,.2],shepherd:[GND,2,-.07,-.085,.225],animals:[GND,9,0,-.10,.34],table:[GND,0,0,-.125,.22],lamb:[GND,9,.05,-.10,.10],carry:[GND,2,-.02,-.09,.25],elijah:[GND,2,-.04,-.095,.205],
 woman:[GND,2,.07,-.092,.205],king:[GND,2,-.05,-.092,.225],soldiers:[GND,14,.04,-.095,.26],soldier:[GND,2,.09,-.092,.25],angel:[GND,2,.04,-.075,.225],kneel:[GND,15,-.06,-.105,.125],teacher:[GND,2,-.05,-.092,.235],crowd:[GND,14,.02,-.115,.36],family:[GND,14,0,-.10,.21],heal:[GND,14,0,-.105,.235],lying:[GND,17,.02,-.11,.21],donkey:[GND,9,.05,-.10,.185],camel:[GND,9,.04,-.09,.26],lion:[GND,9,.04,-.10,.2],horse:[GND,9,.03,-.09,.25],chariot:[GND,9,.02,-.10,.31],snake:[GND,0,.07,-.105,.085],pair:[GND,0,-.03,-.10,.19],altar:[GND,0,.05,-.105,.145],throne:[GND,0,.03,-.085,.30],manger:[GND,0,.02,-.12,.135],bush:[GND,1,.07,-.085,.19],well:[GND,0,.07,-.105,.19],scroll:[GND,0,0,-.13,.25],tablets:[GND,0,.03,-.115,.16],wheat:[GND,1,.05,-.105,.34],vine:[GND,1,.05,-.10,.30],
 tent:[FAR,6,.07,-.085,.36],house:[FAR,6,.05,-.075,.30],cave:[FAR,8,.05,-.10,.62],temple:[FAR,6,.0,-.08,.40],city:[FAR,6,.0,-.085,.60],crosses:[FAR,8,.0,-.11,.56],tomb:[FAR,6,.02,-.10,.56],
 ship:[SEA,3,0,-.05,.36],boat:[SEA,3,0,-.05,.27],ark:[SEA,3,0,-.06,.44],fish:[SEA,4,0,-.12,.45],man:[SEA,5,0,.06,.2],
 jesus:[GND,2,-.05,-.092,.225],moses:[GND,2,-.05,-.092,.255],pharaoh:[GND,2,-.05,-.092,.225],priest:[GND,2,-.05,-.092,.225],paul:[GND,2,-.05,-.092,.235],peter:[GND,2,-.05,-.092,.235],joseph:[GND,2,-.05,-.092,.235],prophet:[GND,2,-.05,-.092,.235],abraham:[GND,2,-.07,-.085,.225],joshua:[GND,2,.09,-.092,.25],david:[GND,2,-.05,-.092,.225],solomon:[GND,2,-.05,-.092,.225],babking:[GND,2,-.05,-.092,.235],persian:[GND,2,-.05,-.092,.23],herod:[GND,2,-.05,-.092,.225],mary:[GND,2,.07,-.092,.205],queen:[GND,2,.07,-.092,.215],ruth:[GND,2,.07,-.092,.205],
 egypt:[FAR,6,0,-.085,.62],babylon:[FAR,6,0,-.085,.62],nineveh:[FAR,6,0,-.085,.62],rome:[FAR,6,0,-.085,.62],jerusalem:[FAR,6,0,-.085,.62],ruins:[FAR,8,0,-.085,.60],
 dav1:[GND,2,-.12,-.10,.19],dav2:[GND,2,-.12,-.10,.23],dav3:[GND,2,-.12,-.10,.18],dav4:[GND,2,-.12,-.10,.26],gol1:[GND,2,.12,-.095,.36],gol2:[GND,2,.12,-.095,.31],israel:[GND,14,-.1,-.08,.26],guard:[GND,2,.09,-.092,.25],kneelm:[GND,15,-.06,-.105,.125],kneelr:[GND,15,-.06,-.105,.125],chariot2:[GND,9,.02,-.10,.31],chariot3:[GND,9,.02,-.10,.31],
 rollstone:[GND,18,.02,-.10,.16],pebble:[GND,19,0,0,.02],whirl:[GND,20,0,0,.14],tombdoor:[FAR,8,.02,-.10,.56],
 calf:[GND,0,.04,-.10,.23],goliath:[GND,2,.09,-.085,.40],statue:[GND,0,.06,-.085,.46],basket:[GND,0,.03,-.12,.23],covenant:[GND,0,.03,-.105,.21],oxen:[GND,9,.03,-.10,.27],lampstand:[GND,0,.03,-.105,.20],bones:[GND,0,.02,-.125,.38],harp:[GND,0,.05,-.115,.15],pots:[GND,0,.03,-.12,.20],loaves:[GND,0,.03,-.125,.19],coins:[GND,0,.04,-.125,.17],frogs:[GND,0,.03,-.13,.24],pigs:[GND,9,.04,-.11,.22],scales:[GND,0,.04,-.11,.165],crown:[GND,0,.04,-.12,.16],anchor:[GND,0,.04,-.11,.19],potter:[GND,0,.03,-.115,.21],stones:[GND,0,.04,-.115,.21],net:[GND,0,.03,-.125,.23],deer:[GND,9,.05,-.10,.22],wolf:[GND,9,.05,-.105,.18],dragon:[GND,16,.05,-.085,.46],horn:[GND,0,.04,-.12,.19],sword:[GND,0,.04,-.115,.15],
 ladder:[FAR,8,.05,-.10,.62],tower:[FAR,6,.0,-.085,.56],eagle:[GND,10,.05,.15,.15],angelL:[GND,2,-.15,.1,.17],angelR:[GND,2,.15,.1,.17],
 dove:[GND,10,.05,.16,.10],fire:[GND,7,.05,-.10,.2],pillar:[FAR,11,.06,-.08,.75],star:[FAR,12,.06,.33,.16],glory:[FAR,13,0,.05,.6]};
const NAMES=Object.keys(FIG),LIVE={pebble:1,whirl:1,fire:1,pillar:1,star:1,glory:1};
const MOODS={dawn:DAWN,day:DAY,evening:EVE,night:NIGHT,
 storm:{skyT:'#141c28',skyH:'#5f7680',sunC:'#b9d0d0',sea:'#123038',land:'#4f6340',mt:'#34414c',amb:'#8fa3ad',disk:0,glow:.28,sunX:.12,sunY:.13,cloud:.95,storm:1,wave:1,rain:.9,fog:.4},
 valley:{skyT:'#141d2f',skyH:'#5d7590',sunC:'#a9c4dd',sea:'#101a26',land:'#38443f',mt:'#1b2433',amb:'#7788a0',sunX:0,sunY:.16,disk:0,glow:.35,cloud:.65,storm:.35,mtn:.3,ground:1,valley:1,fog:.95},
 deep:{...DAWN,under:1,wave:.1,amb:'#7fb5bd',glow:.35,sunX:.06,sunY:.6},
 dark:{skyT:'#020308',skyH:'#05070f',sunC:'#aabbee',sea:'#02040a',land:'#101510',mt:'#0a0c12',amb:'#333344',disk:0,glow:0,cloud:0,fog:0,sunX:0,sunY:.02},
 light:{skyT:'#8a6a4a',skyH:'#ffe9bd',sunC:'#ffe2a0',sea:'#4a3a2c',disk:0,glow:1.35,cloud:.35,sunX:0,sunY:.03,fog:.4}};
/* a scene is {m: mood, x: changes to it, s: {figure: [across, up, size, light, tilt]}} */
const full=z=>{const s={};for(const k in z.s||{})if(FIG[k])s[k]=z.s[k];return mk(MOODS[z.m]||DAY,z.x||{},{s})};
let story=false,bn=null,fps=30;
const FS=String.raw`#version 300 es
precision highp float;
out vec4 o; uniform vec2 R; uniform float T,hz,cx,wide,scr,flash; uniform sampler2D N,A,NM; uniform int KD[16],OR[8]; uniform vec4 LT[3]; uniform vec3 LC[3];
uniform vec3 skyT,skyH,sunC,sea,land,mt,amb;
uniform float sunX,sunY,disk,glow,stars,moon,cloud,storm,wave,mtn,ground,valley,fog,under,rain,birds,hover,path,bloom,seed,cam,walk,inl,dry,room,gold,part,bow;
uniform vec4 W[16];uniform vec4 AR[16];uniform vec4 AF[16];uniform mediump sampler2DArray FA,FN;uniform float zm,lite;uniform vec2 pan;uniform vec4 S[16]; uniform vec2 M[16];
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return textureLod(N,(i+f+.5)/256.,0.).r;}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.7;a*=.5;}return s/.9375;}
float fd(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.7;a*=.54;}return s/1.06;}
float px;
/* one row of separate tapering blades; rgb = colour, a = cover */
vec4 blades(vec2 p,float base,float tall,float den,float soft,float sd){vec4 o=vec4(0);
 for(int k=0;k<3;k++){float f=float(k),x=p.x*den*(1.+f*.23)+f*7.3+sd,i=floor(x),h=h1(vec2(i,f+sd)),g=tall*(.45+.55*h),b=base-f*tall*.16;
  float t=(p.y-b)/g;if(t>1.)continue;float u=max(t,0.);
  float ln=((h1(vec2(i,f+9.))-.5)*.7+(.16+.14*sin(T*.31+p.x*1.7))*sin(T*1.5+p.x*6.+h*2.)*1.25)*u*u;float w=.30*(1.-u*u);
  float d=abs(fract(x)-.5-ln);float a=t<0.?0.:smoothstep(w+soft,w-soft*.4-.02,d);
  vec3 c=land*(.30+.75*u+.35*h)*(amb*.6+.3)+sunC*glow*u*u*.42*(.4+h);o=mix(o,vec4(c,1),a);}
 return o;}
vec4 spr(int i,vec2 p){vec4 s=S[i];if(s.w<.01)return vec4(0);
 vec2 q=(p-vec2(cx+s.x-cam,s.y))/s.z;float c=cos(M[i].x),n=sin(M[i].x);if(KD[i]==18)q.y-=.5;q=mat2(c,-n,n,c)*q;if(KD[i]==18)q.y+=.5;
 int kd=KD[i];bool an=AF[i].x>=0.;if(an){if(q.x*(AF[i].z)<AR[i].x||q.x*(AF[i].z)>AR[i].z||q.y<AR[i].y||q.y>AR[i].w)return vec4(0);}
 else if(abs(q.x)>(kd==2||kd==9||kd>13?.55:.50)||q.y<-.02||q.y>1.04)return vec4(0);
 float wk=W[i].x,ph=W[i].y,fl_=W[i].z<0.?-1.:1.;if(kd<7||kd>13||kd==9||kd==10)if(an)q.x*=AF[i].z;else q.x*=fl_;
 if(kd==19){vec2 e=q-vec2(0,.5);float a=smoothstep(.40,.30,length(e*vec2(1.,1.25)));return vec4(vec3(.62,.57,.50)*(amb*.7+.35)*(1.+e.y*1.2)*a,a)*s.w;}
 if(kd==20){vec2 e=(q-vec2(0,.5))/vec2(.45,.15);float d=length(e),w=T*17.,g=fract((w-atan(e.y,e.x))/6.2832);float a=smoothstep(.16,.03,abs(d-.92))*exp(-g*4.2)*.75,b=smoothstep(.10,.05,length((q-vec2(0,.5))-vec2(.45*cos(w),.15*sin(w))*.92));return vec4(vec3(.13,.08,.04)*(amb+.3)*a+vec3(.55,.50,.44)*(amb+.3)*b,max(a,b))*s.w;}
 if(kd==7){float n=fb(vec2(q.x*4.+s.x*9.,q.y*2.7-T*1.35)),n2=ns(vec2(q.x*11.,q.y*6.-T*2.6));float hy=q.y/(.50+.62*ns(vec2(q.x*8.+s.x*5.,T*.8)));if(hy>1.)return vec4(0);float w=.44*pow(1.-hy,.45)*smoothstep(-.02,.10,q.y+.05);float f=1.-abs(q.x+(n-.5)*.22*hy)/max(w,.01)+(n-.5)*1.3*hy+(n2-.5)*.35-hy*.38;float a=smoothstep(0.,.42,f);
  vec3 k=mix(vec3(.85,.13,.02),vec3(1.,.50,.08),smoothstep(.1,.55,f));k=mix(k,vec3(1.15,.93,.50),smoothstep(.5,1.05,f));return vec4(k*1.12*a,a*.97)*s.w;}
 if(kd==11){float n=fb(vec2(q.x*5.,q.y*4.-T*.5)),w=.105+.05*q.y+(n-.5)*.12;float a=smoothstep(w,w*.25,abs(q.x+.03*sin(q.y*7.+T*.7)))*smoothstep(0.,.06,q.y)*smoothstep(1.,.7,q.y);float hot=M[i].y;vec3 k=mix(mix(skyH,vec3(1.),.5)*(.60+n*.55),mix(vec3(.95,.30,.05),vec3(1.2,.85,.40),n*1.3-.1),hot);return vec4(k*a,a*.95)*s.w;}
 if(kd==12){vec2 e=q-vec2(0,.5);float d=length(e);float a=exp(-d*26.)*1.3+exp(-d*7.)*.35+.55*exp(-abs(e.x)*110.)*exp(-abs(e.y)*7.)+.45*exp(-abs(e.y)*130.)*exp(-abs(e.x)*9.);a*=smoothstep(.49,.25,d)*(.9+.1*sin(T*2.1));return vec4(vec3(1.,.96,.82)*a,a*.6)*s.w;}
 if(kd==13){vec2 e=q-vec2(0,.55);float d=length(e);vec2 dn=e/(d+.001);float ry=ns(dn*5.+T*.05)*.6+ns(dn*13.-T*.07)*.4;float a=(exp(-d*5.5)*.95+ry*exp(-d*4.)*.55)*smoothstep(.49,.15,d);return vec4(vec3(1.,.93,.74)*a*1.1,a*.75)*s.w;}
 if(an);
 else if(kd==1)q.x+=(sin(T*1.1+q.y*5.)*.008+sin(T*2.3+q.x*22.+q.y*17.)*.0035)*smoothstep(.32,.8,q.y);
 else if(kd==2){float y=q.y,sd=sign(q.x),t=T*6.2+ph;          /* a person: breath, weight, head, arms, hem, steps */
  q.y*=1.-.007*sin(T*1.7+ph)*smoothstep(.25,.8,y);
  q.x+=.016*sin(T*.83+ph)*y*y+.011*sin(T*.57+ph*2.)*smoothstep(.80,.90,y);
  q.y+=W[i].w*(.034*sin(T*1.25+ph)+.020*sin(T*2.9+ph*3.))*smoothstep(.09,.34,abs(q.x))*smoothstep(.45,.62,y);
  q.x+=sin(T*1.5+y*9.+q.x*5.)*.012*smoothstep(.55,.05,y);
  q.x-=wk*.055*sin(t+y*2.)*smoothstep(.48,.0,y);q.y-=wk*.060*max(0.,sin(t+(sd>0.?0.:3.14)))*smoothstep(.17,.02,y);}
 else if(kd==14){float y=q.y,g=floor(q.x*9.)*1.7;                /* a group: everyone on their own beat */
  q.y+=(.012+.016*wk)*sin(T*(1.6+wk*4.4)+q.x*26.+ph)*smoothstep(.05,.5,y);q.x+=.007*sin(T*1.15+q.x*17.+ph)*smoothstep(.15,.9,y)-wk*.012*sin(T*6.2+q.x*34.)*smoothstep(.45,0.,y);}
 else if(kd==15){float y=q.y,b=.5+.5*sin(T*.75+ph);q.x+=.085*b*y*y;q.y*=1.+.050*b*smoothstep(.1,.9,y);q.y+=.018*sin(T*1.6+ph)*smoothstep(.12,.38,q.x)*smoothstep(.4,.7,y);}
 else if(kd==17)q.y*=1.-.035*sin(T*1.5+ph)*smoothstep(-.1,.3,q.x);
 else if(kd==16){float y=q.y;q.y+=.075*sin(T*2.1)*smoothstep(.02,-.38,q.x)*smoothstep(.42,.75,y);q.x+=(.030*sin(T*1.7+y*8.+q.x*7.)+.014*sin(T*3.1+q.x*21.))*smoothstep(.45,.85,y)*smoothstep(-.02,.2,q.x);q.y+=.03*sin(T*1.6-q.x*7.)*smoothstep(-.25,-.5,q.x)*smoothstep(.5,.2,y);}
 else if(kd==3){float k=smoothstep(.36,.5,q.y)*smoothstep(.98,.85,q.y);q.x+=k*(.010+.012*storm)*sin(T*(1.5+storm*2.)+q.y*7.+q.x*6.);}
 else if(kd==4)q.y+=sin(T*1.7-q.x*5.)*.055*smoothstep(-.15,.5,q.x);
 else if(kd==9){float y=q.y,t=T*5.4+ph;                          /* an animal: legs in pairs, a nodding head, a tail */
  q.y*=1.-.010*sin(T*1.5+ph)*smoothstep(.15,.5,y);
  q.y+=(.026*sin(T*.95+ph)+.012*sin(T*2.3+ph*2.))*smoothstep(.10,.42,q.x)*smoothstep(.34,.62,y);
  q.x+=.030*sin(T*2.2+ph+y*3.)*smoothstep(-.34,-.48,q.x)*smoothstep(.85,.45,y);
  q.x-=wk*.042*sin(t+q.x*15.)*smoothstep(.40,.0,y)*(W[i].w>.8?smoothstep(-.06,.08,q.x):1.);}
 else if(kd==5)q.x+=sin(T*1.1+q.y*6.)*.022*abs(q.y-.5)*2.;
 else if(kd==10&&q.y>.32){float fl=.80+.20*sin(T*7.);q.y=.32+(q.y-.32)/fl;}
 if(!an&&(abs(q.x)>.49||q.y<.01||q.y>.99))return vec4(0);
 vec2 cell=vec2(float(i%4),float(i/4)),k=vec2(.25);
 vec2 uv=(cell+vec2(q.x+.5,1.-q.y))*k;float l=max(0.,log2(512.*px/s.z));
 vec2 fu=vec2(0);vec2 fs=vec2(1);if(an){vec2 e=vec2(q.x-AR[i].x,AR[i].w-q.y)/(AR[i].zw-AR[i].xy);fu=AF[i].y>.5?e.yx:e;fs=1./(AR[i].zw-AR[i].xy);vec2 cs=AF[i].y>.5?vec2(512.,256.):vec2(256.,512.);l=max(0.,log2(max(cs.x*fs.x,cs.y*fs.y)*.8*px/s.z));}
 vec4 t=an?textureLod(FA,vec3(fu,AF[i].x),l):textureLod(A,uv,l);if(t.a<.01)return vec4(0);
 vec2 d=normalize(vec2(sunX-s.x,hz+sunY-s.y-s.z*.5)+.001)*vec2(1,-1)*.014;
 if(kd==1||kd==8)t*=smoothstep(.012,.05,q.y+.012*sin(q.x*90.)*sin(q.x*37.));vec2 fd_=d*vec2(AF[i].z,1.)*fs;float r=t.a*(1.-(an?textureLod(FA,vec3(fu+(AF[i].y>.5?fd_.yx:fd_),AF[i].x),l+.7).a:textureLod(A,uv+d*k,l+.7).a));if(kd!=4&&kd!=5&&kd!=10)r*=smoothstep(.02,.10,q.y);
 vec3 nn=normalize((an?textureLod(FN,vec3(fu,AF[i].x),max(0.,l-1.)).rgb:textureLod(NM,uv,l).rgb)*2.-1.);nn.x*=an?AF[i].z:(kd<7||kd>13||kd==9||kd==10)?fl_:1.;vec3 L=normalize(vec3(sunX-s.x,max(hz+sunY-s.y-s.z*.5,.06),.17));float df=clamp(dot(nn,L),0.,1.);
 float ao=(kd==3||kd==4||kd==5||kd==10)?1.:mix(.78,1.,smoothstep(0.,.20,q.y));
 vec3 col=t.rgb*(amb*(.66+.10*nn.y)*ao+max(M[i].y,0.)+mix(sunC,vec3(dot(sunC,vec3(.34))),.35)*(.12+min(glow,1.1)*.72)*df)+sunC*r*glow*.70*(1.-room);
 for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=LT[j].xy-p;float d=length(v);col+=t.rgb*LC[j]*LT[j].w*exp(-d*7.)*(.35+.9*clamp(dot(nn,normalize(vec3(v,.12))),0.,1.));}
 if(kd==6){vec3 w=t.rgb/t.a;col+=t.a*smoothstep(.26,.40,w.r-w.b)*smoothstep(.86,.97,w.r)*vec3(1.,.62,.26)*(1.1-.7*min(1.,dot(amb,vec3(.3))));}
 return vec4(max(col,0.),t.a)*s.w;}
void put(inout vec3 c,int i,vec2 p){vec4 b=spr(i,p);c=c*(1.-b.a)+b.rgb;}
vec3 above(vec2 p){
 float y=clamp((p.y-hz)/(1.-hz),0.,1.2);vec2 s=vec2(cx+sunX,hz+sunY);float d=length(p-s),ax=abs(p.x-s.x);
 vec3 c=mix(skyH,skyT,pow(y,.58));
 c+=sunC*glow*(exp(-d*3.4)*.42+exp(-d*13.)*.5+.22*exp(-y*7.-ax*1.8));
 if(stars>.01){vec2 g=p*62.,i=floor(g),f=fract(g)-.5;float h=h1(i);vec2 j=vec2(h1(i+7.),h1(i+13.))-.5;
  float m=smoothstep(.09+.1*fract(h*77.),.0,length(f-j*.6))*step(.74,h)*(.55+.45*sin(T*1.7+h*90.));
  float b=fb(vec2(p.x*2.2+p.y*1.6,p.y*2.-p.x)*1.6);float mw=exp(-pow((p.x-cx)*.8-(p.y-.8)*.7,2.)*16.);
  c+=stars*(m*(.35+.9*fract(h*31.))*vec3(.9,.95,1.1)+mw*b*b*vec3(.34,.30,.44))*smoothstep(0.,.25,y);}
 if(moon>.01){vec2 q=p-vec2(cx-.13,.86);float r=length(q),a=smoothstep(.034,.034-px*2.,r);
  float cr=a*smoothstep(.026,.033,length(q-vec2(.014,.007)));
  c+=moon*(cr*vec3(1.,.97,.86)*(.75+.35*ns(q*90.))+exp(-r*15.)*.2*vec3(.7,.8,1.));}
 c=mix(c,min(sunC*1.25+.18,1.3),disk*smoothstep(.041,.041-px*3.,d));
 if(cloud>.01){float pz=1./(y*.95+.2);vec2 q=vec2((p.x-cx)*pz*1.7,pz*1.35)+vec2(T*.021*(1.+storm*5.),storm*T*.02);
  float w=ns(q*.7+9.);float n=fd(q*1.15+w*.9),n2=fd(q*1.15+w*.9+normalize(vec2(s.x-p.x,.35))*.17);
  float th=.70-cloud*.36;float a=smoothstep(th,th+.24,n)*smoothstep(0.,.12,y+.03)*min(1.,cloud*3.)*mix(.55,1.,storm);
  float li=clamp(.48+(n-n2)*3.4,0.,1.);
  vec3 dk=mix(skyT*.62+skyH*.22,vec3(.055,.07,.09),storm*.85),lt=mix(skyH*.55+sunC*.62*glow+.10,vec3(.25,.30,.35),storm);
  c=mix(c,mix(dk,lt,li)+sunC*glow*exp(-d*5.)*.3*(1.-storm*.6),a*.93);c+=flash*(.25+n)*vec3(.55,.62,.8)*exp(-abs(p.x-cx-.12)*3.);}
if(cloud>.05&&storm<.7&&lite<.5){vec2 q=vec2(p.x*2.7+cam*.2+T*.013+seed,y*4.6);float b=ns(vec2(q.x*.9,seed+2.))*.5+ns(vec2(q.x*2.1,5.))*.22;
  float n=fd(q+vec2(0,-T*.004)),den=n+b*.75-.36-abs(y-.27)*.95-.44+cloud*.40;float a=smoothstep(0.,.085,den)*smoothstep(.0,.10,y);
  if(a>0.){vec2 ld=(s-p+vec2(0,.12))/(length(s-p+vec2(0,.12))+.09)*.14;float n2=fd(q+ld*vec2(1.,1.5)),n3=fd(q+ld*2.2);float li=clamp(.50+(n-n2)*2.6+(n-n3)*1.3+y*.5-den*.5,0.,1.);
   vec3 k=mix(skyT*.45+skyH*.38,min(skyH*.52+sunC*(.22+.50*min(glow,1.2)),1.25),li);k+=sunC*glow*(1.-smoothstep(0.,.13,den))*exp(-d*3.)*.55;c=mix(c,k,a*.92*(1.-storm));}}
 if(mtn>.003||valley>.003)for(int i=0;i<3;i++){float f=float(i);
  vec2 P=p;p.x+=cam*(.10+f*.17)+seed;
  float r=fb(vec2(p.x*(2.6+f*1.5)+f*17.3+4.,f*5.)),r2=1.-abs(ns(vec2(p.x*(7.+f*4.)+f*9.,2.))*2.-1.);
  float r3=ns(vec2(p.x*(31.+f*9.),f+5.))*.6+ns(vec2(p.x*(83.+f*20.),f))*.4;float H=hz+mtn*(.42-f*.10)*(r*.95+r2*.16-.18+(r3-.5)*(.07+.02*f))+valley*(pow(abs(P.x-cx-.015*f)*(2.1-f*.15),1.45)*(.85-f*.1)+.02)*(.45+r*.85+r3*.25)-.004;
  float a=smoothstep(-px,px*1.5,H-p.y);if(a>0.){
   float sg=sunX<0.?-1.:1.;vec2 e=vec2(p.x*(11.+f*4.)+(ns(p*9.+f)-.5)*1.6,(p.y-H)*9.+f*4.);
   float t=1.-abs(fd(e)*2.-1.),t2=1.-abs(fd(e+vec2(.22*sg,-.13))*2.-1.);
   float l=clamp(.44+(t-t2)*3.1+(r-fb(vec2((p.x+.03*sg)*(2.6+f*1.5)+f*17.3+4.,f*5.)))*2.4,0.,1.);float hzy=clamp(.60-f*.20+fog*.3*(1.-valley*.6),0.,.94);
   vec3 m=mt*(.42+l*.75)+sunC*glow*l*.24;m=mix(m,vec3(.93,.93,.98)*(amb*.42+.12)+sunC*glow*l*.42,(1.-min(f,1.))*smoothstep(.13,.21,p.y-hz+(t-.6)*.16)*(1.-valley));
   vec3 hc=skyH*.86+sunC*glow*.16*exp(-ax*2.5);
   m=mix(m,hc,clamp(hzy+(1.-smoothstep(0.,.10,p.y-hz))*.22*(1.-f*.35),0.,.95));c=mix(c,m,a);}p=P;}
 float wd=min(1.,bloom*2.)*ground*(1.-valley);
 if(wd>.05&&p.y<hz+.07)for(int k=0;k<2;k++){float f=float(k),x=(p.x+cam*(.55+f*.1)+seed)*(46.-f*13.)+f*5.,i=floor(x),h=h1(vec2(i,f+3.)),u=fract(x)-.5;
  float sl=step(.62,h),g=wd*(.012+.026*h+.016*sl)*(.55+.9*ns(vec2(x*.16,f+8.)))*(1.+f*.3);float t=(p.y-hz)/g;
  float w=sl>.5?.20*sqrt(max(0.,1.-t))*min(1.,t*5.+.4):.52*sqrt(max(0.,1.-t*t));float a=t<0.||t>1.?0.:smoothstep(w+.05,w-.05,abs(u))*smoothstep(1.,.93,t);
  a=max(a,smoothstep(px,-px,p.y-hz-wd*(.006+.006*ns(vec2(x*1.7,f)))));
  vec3 k2=land*(.30+.22*f)*(amb*.7+.1)+sunC*glow*.20*smoothstep(-.2,.3,u*sign(sunX+.001))*t;k2=mix(k2,skyH*.8+sunC*glow*.12,.42-f*.2+fog*.15);c=mix(c,k2,a);}
 {vec2 dv=p-s;float dl=length(dv)+.001;vec2 dn=dv/dl;float ry=ns(dn*5.5+vec2(T*.03,3.))*ns(dn*13.-T*.04+20.);c+=sunC*glow*glow*(1.-storm*.6)*smoothstep(.05,.75,ry)*exp(-dl*3.)*smoothstep(.03,.2,dl)*.24;}
 if(fog>.01)c=mix(c,skyH*.92+sunC*glow*.12,fog*exp(-y*9.)*(.45+.6*fb(vec2(p.x*3.+T*.03,y*9.))));
 if(bow>.01){float r=(length(p-vec2(cx+.02,hz-.10))-.44)/.055;if(r>0.&&r<1.){vec3 k=clamp(vec3(1.6-abs(r-1.)*3.4,1.35-abs(r-.52)*3.2,1.5-abs(r-.12)*3.2),0.,1.);c+=k*bow*.34*smoothstep(0.,.2,r)*smoothstep(1.,.8,r)*smoothstep(0.,.05,y);}}
 if(birds>.01)for(int i=0;i<9;i++){float f=float(i);vec2 b=vec2(cx-.20+f*.045+.03*sin(f*5.)+.05*sin(T*.05+1.),hz+.30-abs(f-3.)*.018+.012*sin(T*.6+f*2.));
  vec2 q=(p-b)/(.017+.003*sin(f*9.));if(abs(q.x)<1.2){float k=abs(q.x),w=.55*sin(T*5.+f*1.7);float e=abs(q.y-(k*w+k*(1.-k)*.55));
  c=mix(c,skyT*.22,birds*smoothstep(.17*(1.15-k)+px*50.,.02,e)*step(k,1.05));}}
 return c;}
float swell(float x,float f){return sin(x*7.+T*.9+f*2.1)+.45*sin(x*16.-T*1.2+f*4.)+.2*sin(x*31.+T*2.1+f);}
void main(){vec2 p=gl_FragCoord.xy/R.y;p.x-=.5*R.x/R.y;vec2 sp=p;p=(p-vec2(cx,hz))/zm+vec2(cx,hz)+pan;px=1./(R.y*zm);vec3 c;vec2 s=vec2(cx+sunX,hz+sunY);
 float gt=ground>.01?mix(-.12,hz-.055,ground)+.018*sin(p.x*4.3+1.2)+.02*(ns(vec2(p.x*5.,3.))-.5)+ns(vec2(p.x*230.,1.))*.007*(1.-dry)+inl*.064:-1.;
 if(p.y<gt-.012)c=vec3(0);
 else if(room>.995)c=vec3(0);
 else if(p.y>=hz)c=above(p);
 else{float d=hz-p.y,z=1./(d+.018);vec2 q=vec2((p.x-cx)*z*.9,z*2.6+T*.35);float n=mix(.5,ns(q)*.6+ns(q*2.3+T*.4)*.4,smoothstep(0.,.035,d));
  float of=(n-.5)*(.03+wave*.09)*min(1.,d*7.+.12);
  c=above(vec2(p.x+of*.7,hz+max(d*.92+of,0.)));c=mix(c*.86,sea,clamp(.16+d*1.5+wave*.25,0.,.86));
  float gl=mix(.10,pow(ns(q*vec2(2.2,1.2)+T*.25),4.),smoothstep(.002,.03,d));c+=sunC*glow*gl*exp(-abs(p.x-s.x)*(5.+d*4.))*(1.-storm*.8)*1.9;
  c+=moon*gl*.5*exp(-abs(p.x-cx+.13)*14.)*vec3(.7,.8,1.);
  if(hover>.01){float hx=cx+.1*sin(T*.23);c+=hover*vec3(.55,.68,.85)*(.28*exp(-length((p-vec2(hx,hz-.02))*vec2(2.6,9.)))*(.4+n));}
  for(int i=3;i<6;i++)if(KD[i]==3){vec4 r=spr(i,vec2(p.x+of*.5,2.*S[i].y-p.y+S[i].z*.1+of));c=mix(c,r.rgb/max(r.a,.01)*.55,r.a*.42*(1.-wave));}}
 if(hover>.01&&p.y>=hz){float hx=cx+.1*sin(T*.23);c+=hover*vec3(.5,.62,.8)*exp(-length((p-vec2(hx,hz+.05))*vec2(3.2,8.)))*(.1+.5*fb(p*vec2(5.,11.)+vec2(T*.12,-T*.05)));}
 float wa=smoothstep(.02,.3,wave);
 for(int i=0;i<4;i++){float f=float(i);
  if(i==2)for(int j=3;j<6;j++)if(KD[j]==3||under<.5)put(c,j,p);
  if(wa>.0){float w=hz-.012-f*.055+wave*(.018+f*.012)*swell(p.x-cx,f)+wave*.012*ns(vec2(p.x*40.+T,f+T*.5));
   float a=smoothstep(-px,px*2.,w-p.y);if(a>0.){float dd=w-p.y;float n=fb(vec2(p.x*9.+f*3.+T*.3,dd*26.-T*.25));
    vec3 k=mix(skyH*.55+sea*.5,sea*.55,clamp(dd*11.+.12,0.,1.));k+=(n-.45)*.28*(skyH+.1);
    float fo=smoothstep(.50,.72,ns(vec2(p.x*60.-T*.8,dd*150.))*.55+n*.5+.12-dd*13.)*storm;k=mix(k,vec3(.72,.79,.82)*(amb*.6+.35),fo*.8);
    k+=sunC*glow*.45*pow(n,3.)*exp(-abs(p.x-s.x)*4.);c=mix(c,k,a*wa);}}}
 for(int i=0;i<3;i++)put(c,i,p);
 if(ground>.01){float a=smoothstep(-px,px*1.5,gt-p.y);if(a>0.){float d=max(gt-p.y,0.),z=1./(d+.06);
   float n=fb(vec2((p.x+cam)*9.+2.,d*34.)),bl=ns(vec2((p.x+cam)*190.+d*30.,d*46.))*.6+ns(vec2(p.x*90.-d*20.,d*30.))*.4;
   vec3 g=land*mix(.38+n*.75+bl*.34,.80+n*.34+.10*sin((d*90.+n*7.)*(1.-d))*smoothstep(.0,.05,d),dry)*(amb*.62+.36);g+=sunC*glow*.34*bl*exp(-d*13.)*exp(-abs(p.x-s.x)*1.1);
   float pc=cx-cam+.05*sin(d*17.+.6)+.08*d,pw=.008+d*.24;g=mix(g,vec3(.80,.66,.47)*(amb*.62+.3)*(.75+n*.4),path*smoothstep(pw,pw*.62,abs(p.x-pc)+(bl-.5)*.012));
   if(bloom>.01){vec2 q=vec2((p.x+cam)*44.,d*58.),i=floor(q),f=fract(q)-.5;float h=h1(i);float m=smoothstep(.17,.08,length(f-.4*(vec2(h1(i+3.),h1(i+5.))-.5)))*step(.92-.12*min(bloom,2.),h);g=mix(g,mix(vec3(1.,.95,.86),vec3(.98,.42,.32),step(.93,h))*(amb*.7+.3),m*bloom*smoothstep(.0,.03,d));}
   for(int i=6;i<14;i++){vec4 q=S[i];if(q.w>.01&&KD[i]!=7&&KD[i]!=10&&KD[i]<19){vec2 e=(p-vec2(cx-cam+q.x,q.y+.004));float sn=q.x-sunX;e.x-=clamp(sn*3.,-1.,1.)*max(0.,-e.y)*2.6;e/=vec2(q.z*.34,e.y>0.?q.z*.03:q.z*.17);g*=1.-.62*q.w*exp(-dot(e,e)*1.3);}}
   for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=(p-LT[j].xy+vec2(0,LT[j].z*.4))*vec2(1.,2.2);g+=land*LC[j]*LT[j].w*exp(-length(v)*7.)*1.1;}
   c=mix(c,g,a);}}

 if(part>.01){float ax=abs(p.x-cx+cam),sd=sign(p.x-cx+cam),dn=max(0.,hz-p.y);float op=smoothstep(.12,.95,part);float e=(.105+dn*.62+.02*sin(p.y*23.+T*.8+sd)+.02*ns(vec2(p.y*14.,sd*4.+T*.3)))*op+(op-1.)*.012;float H=hz+(.10+ax*.95)*part+.03*ns(vec2(p.x*12.,T*.5))+.012*ns(vec2(p.x*46.,T));
  float a=smoothstep(e,e+.006,ax)*smoothstep(H,H-.006,p.y)*smoothstep(0.,.12,part);if(a>0.){float dp=ax-e;float n=fb(vec2(dp*9.+3.*sd,p.y*5.-T*.35+dp*3.)),n2=ns(vec2(dp*60.,p.y*7.-T*1.3));vec3 k=mix(vec3(.03,.24,.30),vec3(.10,.55,.60),n)*(amb*.7+.3);k+=vec3(.35,.8,.8)*pow(n2*n,2.)*.9;k=mix(k,vec3(.85,.95,.97)*(amb*.6+.4),max(smoothstep(.03,0.,dp-.004)*.75*op,smoothstep(.028,0.,H-p.y)*.85)*(.45+.55*n2));k+=sunC*glow*.22*exp(-dp*9.);c=mix(c,k,a);}}
 if(room>.01){vec2 w=vec2(p.x-cx+cam*.6,p.y);float fl=hz-.045,ax=abs(w.x);vec3 st=mt,k;float win=0.;vec2 W=vec2(-.155,hz+.30);vec2 wq=w-W;float ar=max(abs(wq.x)-.042,wq.y-.05-sqrt(max(0.,.042*.042-wq.x*wq.x)));ar=max(ar,-wq.y-.075);win=smoothstep(px*2.,-px,ar);
  if(w.y>fl){vec2 b=vec2(w.x*8.5,(w.y-fl)*19.);b.x+=.5*mod(floor(b.y),2.);vec2 f=fract(b),i=floor(b);float m=smoothstep(0.,.045,min(f.x,1.-f.x))*smoothstep(0.,.09,min(f.y,1.-f.y));float n=fb(w*26.),h=h1(i);k=st*(.55+.18*h+.45*n)*(.62+.38*m);float lit=exp(-length((w-vec2(.02,fl+.10))*vec2(1.6,1.))*2.4);k*=.42+.75*lit;
   k=mix(k,min(skyH*1.15+.12,1.25),win);k*=1.-.45*smoothstep(.012,.0,abs(ar))*(1.-win);float cor=smoothstep(.0,.05,w.y-fl);k*=.6+.4*cor;}
  else{float d=fl-w.y,z=1./(d+.055);vec2 b=vec2(w.x*z*.62,z*1.1);vec2 f=fract(b);float m=smoothstep(0.,.05,min(f.x,1.-f.x))*smoothstep(0.,.05,min(f.y,1.-f.y));float n=fb(vec2(w.x*z*2.,z*4.));float ck=mod(floor(b.x)+floor(b.y),2.);k=mix(st*.8,mix(st,vec3(.62,.44,.20),.35),gold*ck*.8)*(.50+.45*n)*(.72+.28*m);k*=.50+.6*exp(-length((w-vec2(.05,fl-.06))*vec2(1.3,2.6))*2.3);
   k+=skyH*glow*.32*smoothstep(.06,.0,abs(w.x-.035-d*.35)-.035-d*.10)*smoothstep(.02,.05,d)*smoothstep(.22,.08,d);}
  if(gold>.01){for(int q=0;q<2;q++){float f=float(q),X=q==0?.265:.44,rw=q==0?.030:.024;float u=(ax-X)/rw;float bt=fl-.02+f*.012;if(abs(u)<1.45&&w.y>bt){float cap=smoothstep(.03,.0,w.y-bt)+smoothstep(hz+.42,hz+.45,w.y);float ww=1.+.38*min(cap,1.);if(abs(u)<ww){float nz=sqrt(max(0.,1.-u*u/(ww*ww)));float fu=.82+.18*cos(u*16.);vec3 cc=mix(st*1.35,vec3(.80,.55,.20),clamp(cap,0.,1.)*.9)*(.22+.85*nz*fu)*(.8+.3*sin(u*1.3-.7*sign(w.x)));k=mix(k,cc,gold);}}}
   float dr=smoothstep(0.,.006,w.y-hz-.445-.03*cos(w.x*26.));k=mix(k,vec3(.34,.035,.06)*(.55+.45*sin(w.x*85.)*.5+.3),dr*gold);}
  vec2 bd=w-W;float t=(bd.x*.62-bd.y*1.)/1.18,off=abs(bd.x*1.+bd.y*.62)/1.18;float beam=smoothstep(.055+t*.13,.01,off)*smoothstep(0.,.05,t)*exp(-t*2.6);k+=skyH*(sunC*.7+.3)*beam*(.10+.42*glow)*(.75+.4*fb(vec2(w.x*7.-T*.03,w.y*7.+T*.02)));
  k*=amb*.55+.45;for(int j=0;j<3;j++)if(LT[j].w>.01)k+=st*LC[j]*LT[j].w*exp(-length(p-LT[j].xy)*4.5)*.8;
  for(int i=6;i<14;i++){vec4 q=S[i];if(q.w>.01&&KD[i]!=7&&KD[i]!=10&&KD[i]<19&&p.y<q.y+.03){vec2 e=(p-vec2(cx-cam+q.x+.02,q.y))/vec2(q.z*.36,q.z*.045);k*=1.-.55*q.w*exp(-dot(e,e)*1.4);}}
  c=mix(c,k,smoothstep(0.,1.,room));for(int i=0;i<3;i++)if(KD[i]==13)put(c,i,p);}
 for(int j=0;j<8;j++){int i=OR[j];if(S[i].w>.01)put(c,i,p);}
 if(ground>.3&&bloom+valley>.05&&dry+room<.5){float y0=hz-.128;if(p.y<y0+.035){vec4 k=blades(p+vec2(cam*1.4,0),y0+.006*sin(p.x*9.),.034*ground,95.,.10,2.);c=mix(c,k.rgb*.9,k.a*smoothstep(y0-.014,y0+.012,p.y)*(1.-.9*path*smoothstep(.09,.03,abs(p.x-cx+cam-.06))));}}
 for(int j=0;j<3;j++)if(LT[j].w>.01){float d=length((p-LT[j].xy)*vec2(1.,.85)),sz=max(LT[j].z,.02);c+=LT[j].w*LC[j]*(exp(-d*4.2/min(1.,sz*5.))*.34+exp(-d*5./sz)*.30)*(.93+.07*sin(T*9.+float(j))*sin(T*5.3));}
 if(under<.5){if(p.y<hz+.34&&storm<.9&&lite<.5)for(int i=0;i<2;i++){float f=float(i);vec2 g=p*(9.+f*7.)+vec2(-T*(.16+f*.09)+sin(T*.4+f*2.+p.y*4.)*.35,-T*.05+sin(T*.6+p.x*6.)*.22),j=floor(g);float h=h1(j+f*31.);if(h<.66)continue;vec2 e=fract(g)-.5-.55*(vec2(h1(j+3.),h1(j+8.))-.5);float m=step(.66,h)*smoothstep(.075,.0,length(e))*(.5+.5*sin(T*1.6+h*60.));
   c+=m*(1.-storm)*(sunC*min(glow,1.)*.20*smoothstep(hz+.34,hz-.02,p.y)+vec3(.75,.95,.30)*stars*min(bloom,1.)*(1.-room)*.9*smoothstep(hz+.12,hz-.06,p.y));}
  for(int j=0;j<3;j++)if(LT[j].w>.2&&LC[j].z<.3&&abs(p.x-LT[j].x)<.09&&p.y>LT[j].y-.12){for(int k=0;k<6;k++){float f=float(k),u=fract(T*(.22+.05*f)+f*.37);vec2 e=p-LT[j].xy-vec2(.05*sin(f*4.+u*7.)*(.4+u),-LT[j].z*.35+u*.34);c+=LT[j].w*vec3(1.2,.55,.15)*exp(-dot(e,e)*9e4)*(1.-u)*1.6;}}}
 if(rain>.01){float a=0.;for(int i=0;i<2;i++){float f=float(i);vec2 q=vec2(p.x*(150.+f*90.)+p.y*(32.+f*17.),p.y*(5.-f*1.4)+T*(9.+f*2.));a+=pow(ns(q),8.)*(.42-f*.14);}c+=rain*a*vec3(.5,.56,.62)*(.5+storm*.5);}
 if(under>.01){float sl=mix(-.2,1.25,under)+.012*sin(p.x*14.+T*1.4)+.006*sin(p.x*37.-T*2.);float a=smoothstep(-.002,.004,sl-p.y);
  if(a>0.){float y=clamp(p.y,0.,1.);vec3 u=mix(vec3(.004,.035,.075),vec3(.05,.47,.54),pow(y,1.9));
   vec2 q=p-vec2(cx+.06,1.5);float an=q.x/-q.y;float sh=ns(vec2(an*13.+T*.10,T*.13))*ns(vec2(an*29.-T*.14,4.));u+=vec3(.35,.85,.80)*pow(sh,1.3)*pow(y,1.6)*1.5;
   for(int i=0;i<2;i++){float f=float(i);vec2 g=p*(16.+f*13.)+vec2(sin(T*.2+f)*.6,-T*.22),j=floor(g);float h=h1(j+f*50.);u+=vec3(.4,.75,.75)*step(.7,h)*smoothstep(.12,.0,length(fract(g)-.5-.3*(vec2(h1(j+2.),h)-.5)))*.28*(y+.2);}
   for(int j=3;j<6;j++){vec4 k=spr(j,p);if(k.a<.01||KD[j]==3)continue;if(KD[j]==5){u=mix(u,k.rgb/max(k.a,.01),k.a);continue;}vec3 kc=k.rgb/max(k.a,.01);kc=mix(kc,u,.22);kc+=vec3(.3,.7,.7)*pow(ns(p*30.+T*.5)*ns(p*22.-T*.4),2.)*.9*smoothstep(S[j].y+S[j].z*.35,S[j].y+S[j].z*.75,p.y);u=mix(u,kc,k.a);}
   u+=exp(-abs(sl-p.y)*60.)*.35*vec3(.7,1.,1.);c=mix(c,u,a);}}
 float vx=sp.x/(.5*R.x/R.y);
 vec3 deep=mix(sea,land*.6,ground)*.10+vec3(.018,.026,.036);deep=mix(deep,vec3(.006,.04,.065),under);deep=mix(deep,mt*.05+.018,room);
 float dn=wide>.5?max(smoothstep(.12,-.52,vx)*.90*scr,smoothstep(.17,-.02,sp.y)*.75):smoothstep(hz-.055,hz-.20,sp.y)*mix(.42,.93,scr);
 c=mix(c,deep,dn);c*=1.-.16*pow(abs(vx),3.)-.14*smoothstep(.86,1.05,sp.y);
 c=c*(1.+c*.12)/(1.+c*.24)*1.10;c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.10);
 c+=(h1(gl_FragCoord.xy+fract(T)*61.)-.5)*.020;o=vec4(c,1);}`;
/* ---------- Renderer ---------- */
const gl=cv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'low-power'});
const K=Object.keys(base).filter(k=>k!='s'),COL=new Set(['skyT','skyH','sunC','sea','land','mt','amb']);
const flat=s=>{const o={};for(const k of K)o[k]=COL.has(k)?(s[k].length<7?H('#'+[...s[k].slice(1)].map(c=>c+c).join('')):H(s[k])):s[k];o.F={};for(const n in s.s){const q=s.s[n];if(q)o.F[n]=[q[0],q[1],q[2],1,q[4]||0,q[3]||0]}return o};
let mx_=0,px_=0,cam_=0;addEventListener('pointermove',e=>{mx_=(e.clientX/innerWidth-.5)*.045},{passive:true});
let lite=0,cur,goal,pr,U={},t0=performance.now(),T=8,last=0,q=1,slow=0,scr=1,hz=.56,cxv=0,wide=0,dirty=1;
function setup(){const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(x));return x};
 pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'#version 300 es\nvoid main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.;gl_Position=vec4(p,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
 U=new Proxy({},{get:(o,k)=>k in o?o[k]:o[k]=gl.getUniformLocation(pr,k)});gl.bindVertexArray(gl.createVertexArray());
 const n=new Uint8Array(65536);let s=11;for(let i=0;i<65536;i++){s=(s*16807)%2147483647;n[i]=s>>8&255}
 const tex=(u,f,w)=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());f();gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w)};
 tex(0,()=>{gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,256,256,0,gl.RED,gl.UNSIGNED_BYTE,n);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)},gl.REPEAT);
 for(const u of[1,2])tex(u,()=>{gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texStorage2D(gl.TEXTURE_2D,9,gl.RGBA8,2048,2048);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)},gl.CLAMP_TO_EDGE);
 gl.uniform1i(U.N,0);gl.uniform1i(U.A,1);gl.uniform1i(U.NM,2);gl.uniform1i(U.FA,3);gl.uniform1i(U.FN,4);for(const k of banks){k.key=null;k.n=0}abig=false;arrays(1);for(const s of slots)if(s.n&&pic[s.n]?.ok)fill(s)}
/* The stage has 14 places: 3 far away, 3 on the water, 8 on the ground. A figure's picture is fetched the first time it is
   needed and painted into its place, so memory stays the same however many figures the Bible calls for.
   Each picture is two halves: its colours, and which way every point faces, so the live light can fall on it. */
const LAY=[[0,3],[3,6],[6,14]],slots=[...Array(16)].map((_,i)=>({i,n:null,v:null,on:0}));
/* Moving figures are played from short strips of frames. Four strips can be on stage at once; the one unused longest makes room. */
const BF=14,banks=[0,1,2,3].map(i=>({i,key:null,n:0,used:0})),strip={},cell=document.createElement('canvas'),cx2=cell.getContext('2d');let abig=false;
function arrays(tiny){for(const[u,w,h]of[[3,256,512],[4,128,256]]){gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D_ARRAY,gl.createTexture());gl.texStorage3D(gl.TEXTURE_2D_ARRAY,tiny?1:u==3?7:6,gl.RGBA8,tiny?1:w,tiny?1:h,tiny?1:BF*4);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,tiny?gl.LINEAR:gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)}}
const PART={sling_a:['sling',0,8],sling_b:['sling',8,14],fall_a:['fall',0,8],fall_b:['fall',7,14]},whole=c=>PART[c]?PART[c][0]:c;
const clipOf=(n,c)=>{c=whole(c);return ANIM[n]?.[c]||ANIM[ALIAS[n]]?.[c]};
function getStrip(n,c){c=whole(c);if(!clipOf(n,c))return null;const f=(ANIM[n]?.[c]?n:ALIAS[n])+'_'+c;if(strip[f])return strip[f];const o=strip[f]={ok:0,f},a=o.a=new Image(),b=o.b=new Image();a.fetchPriority=b.fetchPriority='low';a.onload=b.onload=()=>{o.ok++;dirty=1};a.onerror=b.onerror=()=>{delete strip[f]};a.src='art/'+f+'.webp';b.src='art/'+f+'_n.webp';return o}
/* give a clip a bank, copying a few frames each tick so nothing stutters */
function bank(n,c){if(fl2)return null;const o=getStrip(n,c);if(!o||o.ok<2||!pr)return null;let k=banks.find(k=>k.key==o.f);if(!k){k=[...banks].sort((x,y)=>x.used-y.used)[0];if(k.used>T-.5&&k.key)return null;k.key=o.f;k.n=0}k.used=T;if(!abig){abig=true;arrays(0)}
 const N=clipOf(n,c)[0];if(k.n<N){for(let j=0;j<(goal.cam?5:3)&&k.n<N;j++,k.n++)for(const[u,im,w,h]of[[3,o.a,256,512],[4,o.b,128,256]]){cell.width=w;cell.height=h;cx2.drawImage(im,k.n%7*w,(k.n/7|0)*h,w,h,0,0,w,h);gl.activeTexture(gl.TEXTURE0+u);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,u==3);gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,k.i*BF+k.n,w,h,1,gl.RGBA,gl.UNSIGNED_BYTE,cell)}
  if(k.n>=N)for(const u of[3,4]){gl.activeTexture(gl.TEXTURE0+u);gl.generateMipmap(gl.TEXTURE_2D_ARRAY)}return null}return k}
const pic={},half=document.createElement('canvas');half.width=half.height=512;const hx=half.getContext('2d',{willReadFrequently:false});
function want(n){if(LIVE[n]||pic[n])return;const p=pic[n]={ok:false},i=new Image();i.onload=()=>{p.ok=true;p.i=i;for(const s of slots)if(s.n==n&&pr)fill(s);dirty=1};i.onerror=()=>{delete pic[n]};i.src='art/'+(ALIAS[n]||n)+'.webp'}
function fill(s){if(fl2){s.on=1;dirty=1;return}const im=pic[s.n].i;for(const h of[0,1]){hx.clearRect(0,0,512,512);hx.drawImage(im,h*512,0,512,512,0,0,512,512);gl.activeTexture(gl.TEXTURE1+h);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,h==0);gl.texSubImage2D(gl.TEXTURE_2D,0,s.i%4*512,(s.i/4|0)*512,gl.RGBA,gl.UNSIGNED_BYTE,half);gl.generateMipmap(gl.TEXTURE_2D)}s.on=1;dirty=1}
function cast(){for(const n in goal.F){want(n);if(slots.some(s=>s.n==n))continue;const[a,b]=LAY[FIG[n][0]],c=slots.slice(a,b).filter(s=>!goal.F[s.n]).sort((x,y)=>(x.v?x.v[3]:0)-(y.v?y.v[3]:0))[0];if(!c)continue;c.n=n;c.v=null;c.on=0;if(LIVE[n])c.on=1;else if(pic[n]?.ok&&pr)fill(c)}}
let fixed=null,after=null;function size(){if(fixed){cv.width=fixed[0];cv.height=fixed[1];wide=fixed[0]/fixed[1]>=1.1?1:0;dirty=1;return}const w=cv.clientWidth,h=cv.clientHeight;wide=w>=900&&w/h>=1.1?1:0;const d=Math.min(devicePixelRatio||1,1.6)*q,m=Math.min(1,Math.sqrt(1.25e6/(w*h*d*d)));cv.width=Math.max(2,w*d*m|0);cv.height=Math.max(2,h*d*m|0);dirty=1}
function step(k){for(const n of K)if(COL.has(n))for(let i=0;i<3;i++)cur[n][i]+=(goal[n][i]-cur[n][i])*k;else{const w=goal.ramp?.[n];cur[n]+=(goal[n]-cur[n])*(w&&k<.9?1-Math.pow(1-k,1.6/w):k)}
 for(const s of slots){if(!s.n)continue;const g=goal.F[s.n],kd=FIG[s.n][1];if(g){if(!s.on)continue;if(!s.v||s.v[3]<.02){s.v=[...g.slice(0,3),s.v?s.v[3]:0,g[4],g[5]];
   /* newcomers walk on from the nearer side, facing the way they go */
   const side=g[0]<0?-1:1,go=MOVES.has(kd)&&k<.5;s.en=go?T:-99;s.from=side;s.ph=s.i*1.9+(goal.seed*3)%6;s.fl=goal.face[s.n]?goal.face[s.n]:FACE.has(s.n)?1:go?-side:(Math.floor(goal.seed*7)+s.i)%2?1:-1}
   s.go=(s.go||0)*.9+Math.min(1,Math.abs(g[0]-s.v[0])*14)*.1;for(let j=0;j<6;j++)s.v[j]+=(g[j]-s.v[j])*(j==3?Math.min(1,k*(goal.cam?4:2.2)):k)}
  else if(s.v){if(MOVES.has(kd)&&!goal.cam){s.v[0]+=(s.v[0]<0?-1:1)*k*.22;s.go=1}s.v[3]*=Math.max(0,1-k*(goal.cam?3.4:1.6));if(s.v[3]<.004){s.n=null;s.v=null}}else s.n=null}
 const th=story?.50:.56,z=wide?(story?.40:.36):th,x=wide&&!story?.26*Math.min(cv.clientWidth/cv.clientHeight,1.9)/1.6:0;hz+=(z-hz)*k;cxv+=(x-cxv)*k;scr+=((story?0:1)-scr)*k}
/* who can walk, and who must not be mirrored (a lamp or a light sits on one side of them) */
const CITY=new Set(['egypt','babylon','nineveh','rome','jerusalem','ruins','city']);
const ALIAS={guard:'soldier',chariot2:'chariot',chariot3:'chariot',angelL:'angel',angelR:'angel'};
const MOVES=new Set([2,9,14,16]),FACE=new Set(['shepherd','ladder']),POINT=new Set(['teacher','jesus','moses','paul','peter','priest','prophet','joseph','angel','elijah']);
/* The camera: every verse gets its own shot. Slow pushes, a drift across, a tilt down from the sky, a close look at one figure. */
const shot={z:1,x:0,y:0,t:0,k:0,who:null,cz:1,cx:0,cy:0};
const RANK=n=>({2:4,15:3,16:5,9:2,14:1})[FIG[n][1]]||1.5;
function frameShot(i){shot.i=i;const G=Object.keys(goal.F).filter(n=>FIG[n][0]==GND&&!LIVE[n]&&n!='dove'&&n!='eagle').sort((a,b)=>RANK(b)-RANK(a)).slice(0,2);
 const order=G.length?['wide','close','drift','near','tilt','close']:['wide','tilt','drift'];shot.k=order[i%order.length];shot.who=G.length?G[(i>>1)%G.length]:null;shot.t=T;shot.d=i%2?1:-1}
function camera(dt){if(story&&T-shot.t>10)frameShot((shot.i||0)+1);const u=Math.min(1,(T-shot.t)/9),e=u*u*(3-2*u),g=goal.F[shot.who],on=(1-scr)*(calm.matches?0:1);let z=1,x=0,y=0;
 const fit=g?Math.max(1.12,Math.min(1.95,.40/g[2])):1.2;
 if(shot.k=='wide')z=1.02+.13*e;else if(shot.k=='close'&&g){z=fit*(.90+.16*e);x=g[0]*.92}else if(shot.k=='near'&&g){z=1+(fit-1)*.55*(1.15-.35*e);x=g[0]*.6}
 else if(shot.k=='drift'){z=1.20;x=shot.d*.075*(2*e-1)}else if(shot.k=='tilt'){z=1.16+.06*e;y=.17*(1-Math.min(1,e*1.6))}
 if(goal.cam&&!wide){const m=goal.cam,w=ez(Math.max(0,Math.min(1,(T-goal.t0)/(m[6]||6))));z=m[0]+(m[3]-m[0])*w;x=m[1]+(m[4]-m[1])*w;y=m[2]+(m[5]-m[2])*w}else if(goal.F.star||goal.F.ladder||goal.F.tower||goal.F.pillar){z=Math.min(z,1.08);x*=.3;y=0}if(goal.room>.5&&!goal.cam){y*=.4;z=1+(z-1)*.85}if(goal.under>.5){x*=.4;y=0}if(wide)z=1+(z-1)*.7;
 z=1+(z-1)*on+(calm.matches?0:.05*scr*(.5+.5*Math.sin(T*.11)));x*=on;y*=on;const k=1-Math.exp(-dt*(goal.cam?2.2:1.25));shot.cz+=(z-shot.cz)*k;shot.cx+=(x-shot.cx)*k;shot.cy+=(y-shot.cy)*k}
const sw=(x,f)=>Math.sin(x*7+T*.9+f*2.1)+.45*Math.sin(x*16-T*1.2+f*4)+.2*Math.sin(x*31+T*2.1+f);
const ez=u=>u*u*(3-2*u);
function acted(n,o){for(const a of goal.A?.[n]||[]){const[k,d,t,p=0,q=1,w=0]=a,u=calm.matches?1:Math.max(0,Math.min(1,(T-goal.t0-d)/t)),e=ez(u),on=u>0&&u<1;
 if(k=='play'){if(u>0||w){o.clip=p;o.u=u}}
 else if(k=='go'){o.dir=p<0?1:-1;o.gait=a[6];o.x+=p*(1-u);o.z*=q+(1-q)*u;o.y+=w*(1-u);if(on)o.wk=1}
 else if(k=='away'){o.dir=p?(p<0?-1:1):0;o.gait=a[6];o.x+=p*u;o.z*=1+(q-1)*u;o.y+=w*u;if(on)o.wk=1}
 else if(k=='fall'){const b=u<.72?(u/.72)**2.3:1-.05*Math.sin((u-.72)/.28*Math.PI);o.r+=p*1.50*b;o.y+=.012*b;o.still=1}
 else if(k=='down'){o.r+=p*1.50;o.y+=.012;o.still=1}
 else if(k=='reel'){o.r+=p*.16*Math.sin(u*Math.PI*.5);o.x-=p*.02*e}
 else if(k=='fly'){o.x+=p*(1-e);o.y+=q*(1-e)}
 else if(k=='roll'){const x=p*(1-e);o.x+=x;o.r-=x/(o.z*.49);if(on)o.y+=.0015*Math.sin(T*38)}
 else if(k=='toss'){o.x+=p*(1-u);o.y+=q*(1-u)+w*4*u*(1-u);if(!on)o.a=0}
 /* small gestures: leaning in to speak, a bow, a rising, a start back. The sprite keeps its own turn and eases through them. */
 else if(k=='say'&&on){const m=Math.sin(u*Math.PI)**.5;o.gz=.035*m;o.gr=.020*m*Math.sin(T*2.6)+.012*m*Math.sin(T*4.3)}
 else if(k=='bow'&&on){const m=Math.sin(Math.min(1,u*1.0)*Math.PI)**.6;o.gr=p*.20*m;o.gz=-.07*m}
 else if(k=='lift'&&on){const m=Math.sin(u*Math.PI);o.gy=.012*m;o.gz=.06*m}
 else if(k=='strike'&&on){const m=u<.35?-u/.35*.5:Math.sin((u-.35)/.65*Math.PI);o.gr=p*.22*m;o.gx=p*.035*m;o.gz=.05*m}
 else if(k=='start'&&on){const m=Math.exp(-u*3)*Math.sin(Math.min(1,u*8)*Math.PI/2);o.gr=p*.13*m;o.gx=-p*.03*m}
 else if(k=='show')o.a*=e;else if(k=='fade')o.a*=1-e;
 else if(k=='sink'){o.y-=p*e;o.a*=1-e**3;o.r+=.25*e*Math.sin(d*9+1)}
 else if(k=='shake'&&on){o.x+=.0035*Math.sin(T*51+o.x*90)*Math.sin(u*Math.PI);o.r+=.02*Math.sin(T*43+o.x*70)*Math.sin(u*Math.PI)}}return o}
let moving=0;
/* ---------- the painted scenes without the graphics card: the place is painted once per scene, pixel by pixel; figures are lit once and kept ---------- */
let fl2=0,c2=null,x2=null,li2=0;const BK2=new Map(),NZ=(()=>{const n=new Float32Array(65536);let s=11;for(let i=0;i<65536;i++){s=(s*16807)%2147483647;n[i]=(s>>8&255)/255}return n})();
const nz2=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const a=NZ[(j&255)<<8|i&255],b=NZ[(j&255)<<8|i+1&255],c=NZ[(j+1&255)<<8|i&255],d=NZ[(j+1&255)<<8|i+1&255];return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g},fb2=(x,y,o=4)=>{let s=0,a=.5,t=0;for(let i=0;i<o;i++){s+=a*nz2(x,y);t+=a;a*=.5;x=x*2.03+17.1;y=y*2.03+9.7}return s/t},sm2=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)};
const cn2=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},keep2=(k,f)=>{let v=BK2.get(k);if(v){BK2.delete(k);BK2.set(k,v);return v}v=f();BK2.set(k,v);while(BK2.size>14)BK2.delete(BK2.keys().next().value);return v},rgb2=a=>`rgb(${a.map(v=>Math.max(0,Math.min(255,v*255))|0)})`;
function goFlat(){if(fl2)return;fl2=1;pr=pr||1;c2=cv;x2=gl?null:cv.getContext('2d');if(!x2){c2=document.createElement('canvas');c2.style.cssText='position:fixed;inset:0;width:100%;height:100%';c2.setAttribute('aria-hidden','true');cv.after(c2);x2=c2.getContext('2d')}for(const s of slots)if(s.n&&(LIVE[s.n]||pic[s.n]?.ok))s.on=1;dirty=1}
function unFlat(){if(!fl2)return;fl2=0;if(c2!=cv)c2.remove();c2=null;BK2.clear()}
/* the place, in the space around the horizon: x -.8 to .8, y -.75 to .75 of the screen height */
function plate2(c){const W=560,H=525,cs=cn2(W,H),k=cs.getContext('2d'),D=k.createImageData(W,H),d=D.data,sd=(c.seed||0)*3.7,room=c.room>.5,o=[0,0,0],mix=(a,b,t)=>{for(let j=0;j<3;j++)o[j]=a[j]+(b[j]-a[j])*t},add=(b,t)=>{for(let j=0;j<3;j++)o[j]+=b[j]*t},mul=t=>{o[0]*=t;o[1]*=t;o[2]*=t};
 const land=c.dry>0?c.land.map((v,i)=>v+([.62,.50,.33][i]*(.35+.65*(c.amb[i]))-v)*Math.min(1,c.dry*.9)):c.land,R1=[],R2=[];for(let i=0;i<W;i++){const x=(i/W-.5)*1.6,r=Math.abs(fb2(x*3.1+sd,sd+2,5)-.5)*2,q=Math.abs(fb2(x*5.3+sd+40,sd+8,5)-.5)*2;R1[i]=c.mtn*(.05+.20*(1-r)*(1-r));R2[i]=c.mtn*(.02+.12*(1-q)*(1-q))}
 const sx=c.sunX,sy=c.sunY;for(let j=0,p=0;j<H;j++)for(let i=0;i<W;i++,p+=4){const x=(i/W-.5)*1.6,y=(.5-j/H)*1.5;
  if(room){const wall=y>-.10;if(wall){const row=Math.floor((y+.1)/.085),off=row&1?.09:0,bx=((x+off+9)/.18)%1,by=((y+.1)/.085)%1,m=Math.min(Math.min(bx,1-bx)*.18,Math.min(by,1-by)*.085),n=fb2(x*14+sd,y*14,4),b=nz2(Math.floor((x+off+9)/.18)*7.3,row*5.1);mix(c.mt,[.95,.72,.45],c.gold*.35);mul((.62+.35*n)*(.85+.25*b)*(.45+.55*sm2(.001,.007,m)))}else{const z=1/(-y-.06),u=x*z*.5,pl=Math.floor(z*1.3),n=fb2(u*6,z*9,3);mix(c.mt,[.45,.28,.15],.55);mul((.42+.35*n)*(.8+.3*nz2(pl*9.1,3))*(.6+.4*sm2(0,.05,Math.abs((z*1.3)%1-.5)*-1+.5)))}
   const l=Math.exp(-((x)*(x)+(y-.02)*(y-.02))*5);for(let q=0;q<3;q++)o[q]=o[q]*(.45+.75*c.amb[q])*(.55+.75*l)+[.16,.09,.03][q]*l}
  else if(y>=0){const v=Math.min(1,y/.62);mix(c.skyH,c.skyT,Math.pow(v,.72));const dx=x-sx,dy=y-sy,q=Math.sqrt(dx*dx+dy*dy),st=1-c.storm*.8;add(c.sunC,c.glow*st*(.55*Math.exp(-q*5.5)+.7*Math.exp(-q*17)));if(c.glow>.5){const a=Math.atan2(dy,dx),r=nz2(a*7+30,3)*nz2(a*17+60,8);add(c.sunC,c.glow*st*.5*r*Math.exp(-q*2.4)*sm2(.02,.12,q))}
   const cl=fb2(x*2.6+sd,y*7+sd*2,5),cv_=sm2(.62-c.cloud*.34,.86-c.cloud*.20,cl)*sm2(.02,.14,y);if(cv_>0){const u=sm2(-.05,.5,fb2(x*2.6+sd,(y+.03)*7+sd*2,4)-cl+.2),L=[0,1,2].map(j=>(c.skyH[j]*.55+c.sunC[j]*.55*(1-c.storm*.6))*(.55+.6*u));mix(o.slice(),L,cv_*(.62+.25*c.storm))}
   if(c.disk>.3&&c.moon<.3){const s=sm2(.030,.024,q)*c.disk*st;mix(o.slice(),[1,.97,.88],s)}
   const h1_=R1[i],h2_=R2[i];if(c.mtn>.03&&y<h1_+.003){const n=fb2(x*16+y*9+sd,y*26-x*7,4),f=.42+.25*c.fog,B=o.slice(),e_=sm2(.003,-.002,y-h1_);mix(c.mt.map((v,j)=>v*(.45+.95*n)+c.sunC[j]*.20*sm2(.5,.75,n)),c.skyH,f);if(e_<1)mix(B,o.slice(),e_)}if(c.mtn>.03&&y<h2_+.003){const n=fb2(x*22+y*13+sd+5,y*32-x*9,4),B=o.slice(),e_=sm2(.003,-.002,y-h2_);mix(c.mt.map((v,j)=>(v*.6+land[j]*.35)*(.4+.95*n)+c.sunC[j]*.16*sm2(.5,.75,n)),c.skyH,.16+.18*c.fog);if(e_<1)mix(B,o.slice(),e_)}}
  else{const e=-y;if(c.ground>.3&&(c.ground>.95||e>.05*(1.2-c.ground)*4)){const z=1/(e+.03),n=fb2(x*z*2.2+sd,z*5+sd,4),g=fb2(x*90,e*22+x*8,3),w=c.dry>.5?.10:.34;mix(land,c.skyH,.30*Math.exp(-e*16));mul((.62+.5*n)*(1-w+2*w*g)*(1.08-.95*Math.min(1,e*1.15)));add(c.sunC,.16*c.glow*Math.exp(-Math.abs(x-sx)*3-e*7));if(c.path>.3){const w_=.012+e*.13,px=.03*Math.sin(e*13+sd)+e*.10;const t=sm2(w_,w_*.6,Math.abs(x-px));mix(o.slice(),[.60,.48,.34].map((v,j)=>v*(.4+.6*c.amb[j])*(.75+.4*n)),t*.8)}if(c.bloom>.2&&e>.03){const Z=22/(e+.10),u=x*Z*2,v=e*Z*3,f=nz2(Math.floor(u)*13.7,Math.floor(v)*7.7),q=Math.hypot(u%1-(u<0?-.5:.5),(v%1-.5)*.8);if(f>.93-.03*c.bloom&&q<.26)mix(o.slice(),(f>.965?[.96,.92,.84]:[.93,.62,.42]).map((w,j)=>w*(.35+.65*c.amb[j])),sm2(.26,.12,q)*.9)}}
   else{const z=1/(e+.02),n=nz2(x*z*1.6+sd,z*3.2),v=Math.min(1,e*1.9);mix(c.skyH.map((s,j)=>s*.62+c.sea[j]*.5),c.sea,Math.pow(v,.6));mul(.82+.36*n);add(c.sunC,c.glow*(1-c.storm*.7)*.75*Math.exp(-Math.abs(x-sx)*(9-6*v))*sm2(.45,.72,nz2(x*z*3,z*9+3))*(1-v*.6))}}
  d[p]=o[0]*255;d[p+1]=o[1]*255;d[p+2]=o[2]*255;d[p+3]=255}
 k.putImageData(D,0,0);return cs}
/* a figure: left half its colours, right half the way each point faces */
function man2(im,c,fl){const S=im.height,cs=cn2(S,S),k=cs.getContext('2d',{willReadFrequently:true});k.drawImage(im,0,0,S,S,0,0,S,S);const D=k.getImageData(0,0,S,S),q=cn2(S,S).getContext('2d',{willReadFrequently:true});q.drawImage(im,S,0,S,S,0,0,S,S);const n=q.getImageData(0,0,S,S).data,d=D.data,sx=(c.sunX>=0?.62:-.62)*fl,room=c.room>.5;for(let i=0;i<d.length;i+=4){if(d[i+3]<3)continue;const nx=n[i]/127.5-1,ny=n[i+1]/127.5-1,nz=n[i+2]/127.5-1,l=Math.max(0,nx*sx+ny*.55+nz*.45),rim=Math.max(0,1-Math.abs(nz)*1.5)*Math.max(0,nx*sx*1.4+.15);for(let j=0;j<3;j++)d[i+j]=Math.min(255,d[i+j]*(c.amb[j]*(.50+.18*ny)+c.sunC[j]*l*(room?.55:.62)*(1-c.storm*.5))+255*c.sunC[j]*rim*.22*c.glow)}k.putImageData(D,0,0);return cs}
function draw2(){const now=performance.now();if(!fixed&&now-li2<58&&!dirty)return;li2=now;dirty=0;const W=cv.width,H=cv.height,c=cur,G=goal;if(c2!=cv&&(c2.width!=W||c2.height!=H)){c2.width=W;c2.height=H}
 const z=shot.cz,X=x=>((x-cxv-shot.cx)*z+cxv)*H+W/2,Y=y=>H-((y-hz-shot.cy)*z+hz)*H,g=x2,room=G.room>.5,key=K.map(k=>COL.has(k)?G[k].map(v=>v.toFixed(2)).join():typeof G[k]=='number'&&!/wave|rain|quake|birds|walk|hover/.test(k)?G[k].toFixed(2):'').join('|'),P=keep2('p'+key,()=>plate2(G)),lk='|'+G.amb+G.sunC+(G.sunX>=0)+room+G.storm;
 g.globalAlpha=1;g.globalCompositeOperation='source-over';g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.fillStyle='#0b1118';g.fillRect(0,0,W,H);
 const pk=(draw2.p&&draw2.p!=P)?Math.min(1,(now-draw2.t)/700):1;if(draw2.p!=P&&!draw2.n){draw2.n=P;draw2.t=now}const lay=q=>g.drawImage(q,X(cxv-.8),Y(hz+.75),1.6*z*H,1.5*z*H);if(!draw2.p||pk>=1||fixed){lay(P);draw2.p=P;draw2.n=null}else{lay(draw2.p);g.globalAlpha=pk;lay(P);g.globalAlpha=1;dirty=1}
 if(!room&&c.stars>.05){g.fillStyle='#fff';for(let i=0;i<120;i++){const u=(i*.6180339)%1,v=(i*.7548777)%1;g.globalAlpha=c.stars*(.3+.6*((i*37%11)/11))*(calm.matches?1:.75+.25*Math.sin(T*1.6+i));g.beginPath();g.arc(u*W,v*Y(hz)*.95,(.7+(i*13%7)/6)*H/1000,0,7);g.fill()}g.globalAlpha=1}
 if(!room&&c.moon>.05){const a=X(cxv-.13),b=Y(.86),r=.034*z*H,q=g.createRadialGradient(a,b,r*.5,a,b,r*7);q.addColorStop(0,'rgba(200,215,255,.34)');q.addColorStop(.35,'rgba(200,215,255,.09)');q.addColorStop(1,'rgba(200,215,255,0)');g.fillStyle=q;g.fillRect(a-r*7,b-r*7,r*14,r*14);const m=keep2('moon',()=>{const s=cn2(128,128),k=s.getContext('2d');k.fillStyle='#fdf6e4';k.beginPath();k.arc(64,64,56,0,7);k.fill();k.globalCompositeOperation='destination-out';k.beginPath();k.arc(88,50,52,0,7);k.fill();return s});g.globalAlpha=c.moon;g.drawImage(m,a-r,b-r,r*2,r*2);g.globalAlpha=1}
 if(!room&&c.ground<.3){const y=Y(hz);for(let i=0;i<8;i++){const d=(i+1)/8,yy=y+(H-y)*d**1.8*.92,A=H*(.0015+c.wave*.036)*(.25+d),f=9/(.4+d*2),top=x=>{const u=x/H*f;return yy-A*(Math.sin(u+T*(.5+.16*i)+i*2.1)+.5*Math.sin(u*2.3-T*.7+i)+.25*Math.sin(u*5.1+T*1.1+i*3))},s=c.sea,gr=g.createLinearGradient(0,yy-A*1.6,0,yy+(H-y)*.2);gr.addColorStop(0,rgb2(s.map((v,j)=>v*(1.5-.5*d)+c.skyH[j]*.12)));gr.addColorStop(.4,rgb2(s.map(v=>v*(1.05-.4*d))));gr.addColorStop(1,rgb2(s.map(v=>v*.6)));g.beginPath();g.moveTo(0,H);for(let x=0;x<=W+8;x+=8)g.lineTo(x,top(x));g.lineTo(W,H);g.fillStyle=gr;g.globalAlpha=.12+.75*Math.min(1,c.wave*1.6);g.fill();g.beginPath();for(let x=0;x<=W+8;x+=8)g[x?'lineTo':'moveTo'](x,top(x));g.strokeStyle=rgb2(c.skyH.map(v=>v*.6+.4));g.globalAlpha=(.05+.26*Math.min(1,c.wave))*(.5+d*.5);g.lineWidth=H/800*(1+d);g.stroke();g.globalAlpha=1}}
 const asp=W/H,sq=asp<.6?Math.max(.8,asp/.5):1,Q=slots.filter(s=>s.v&&s.n&&s.v[3]>.02).sort((a,b)=>FIG[a.n][0]-FIG[b.n][0]||b.v[1]-a.v[1]);
 for(const s of Q){const n=s.n;let[x,y,zz,a,r]=s.v;const q=acted(n,{x,y:y+hz,z:zz,r,a,wk:0});x=q.x*sq+cxv;y=q.y;zz=q.z*sq;r=q.r;a=Math.min(1,q.a);if(a<.02)continue;if(FIG[n][1]==3&&!calm.matches){y+=c.wave*.02*Math.sin(T*1.3)+.003*Math.sin(T*1.1);r+=.02*Math.sin(T*.8)+c.wave*.05*Math.sin(T*1.2)}const fl=(goal.face[n]||s.fl||1)<0?-1:1,u=zz*z*H;
  if(LIVE[n]){const fire=/fire|pillar/.test(n),px=X(x),py=Y(y+zz*(fire?.35:.5)),R_=Math.max(2,u*(fire?.6:.66)*(calm.matches?1:1+.05*Math.sin(T*8)));if(!fire&&!/glory|star/.test(n))continue;const G_=g.createRadialGradient(px,py,0,px,py,R_);G_.addColorStop(0,fire?'#fff0b0':'#fff6dcd8');G_.addColorStop(.3,fire?'#ff9a30b8':'#ffe9b860');G_.addColorStop(1,'#ff800000');g.globalCompositeOperation='screen';g.globalAlpha=a*.85;g.fillStyle=G_;g.fillRect(px-R_,py-R_,R_*2,R_*2);if(fire){g.globalAlpha=a;for(let i=0;i<9;i++){const t=(T*(.7+i*.07)+i*.37)%1,w=u*.16*(1-t),fx=px+u*.11*Math.sin(i*2.4+T*3),fy=Y(y)-u*.62*t;const e=g.createRadialGradient(fx,fy,0,fx,fy,Math.max(1,w));e.addColorStop(0,`rgba(255,${200-t*120|0},70,${.8*(1-t)})`);e.addColorStop(1,'rgba(255,90,0,0)');g.fillStyle=e;g.fillRect(fx-w,fy-w,w*2,w*2)}}g.globalAlpha=1;g.globalCompositeOperation='source-over';continue}
  const im=pic[n]?.i;if(!im||!im.width)continue;const M_=keep2(n+lk+fl,()=>man2(im,G,fl));if(FIG[n][0]==2&&y<hz+.02){const e=g.createRadialGradient(0,0,0,0,0,1);e.addColorStop(0,'#000a');e.addColorStop(1,'#0000');g.save();g.translate(X(x),Y(y));g.scale(u*.36,u*.05);g.fillStyle=e;g.globalAlpha=a*.8;g.fillRect(-1,-1,2,2);g.restore()}
  g.save();g.translate(X(x),Y(y));g.rotate(-r);g.scale(fl,1);g.globalAlpha=a;g.drawImage(M_,-u/2,-u,u,u);g.restore()}
 g.globalAlpha=1;if(c.rain>.05){g.strokeStyle='#cfdcea';g.globalAlpha=.22;g.lineWidth=H/800;g.beginPath();for(let i=0;i<110*Math.min(1,c.rain);i++){const u=(i*.618+T*.05)%1*W*1.2-W*.1,v=((i*.7548+T*(1.6+i%5*.12))%1)*H*1.1;g.moveTo(u,v);g.lineTo(u-H*.014,v+H*.06)}g.stroke();g.globalAlpha=1}
 if(c.under>.5){g.fillStyle='rgba(10,60,80,.45)';g.fillRect(0,0,W,H)}
 const D_=g.createLinearGradient(0,H*.5,0,H);D_.addColorStop(0,'#05080c00');D_.addColorStop(1,'#05080cb8');g.fillStyle=D_;g.fillRect(0,H*.5,W,H*.5)}
function draw(){if(fl2)return draw2();gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(U.R,cv.width,cv.height);
 const c=cur,fl=calm.matches?0:Math.max(0,1-Math.abs((T%11)-5)*3)*.55*c.storm*(c.rain>.5?1:0);
 cam_=calm.matches?0:.014*Math.sin(T*.16)+(px_+=(mx_-px_)*.05)+c.quake*.006*Math.max(0,1-(T-qT)/4)**1.5*(Math.sin(T*41)+Math.sin(T*67)) /* a tremor, then stillness */;
 for(const[k,v]of[['T',T],['hz',hz],['cx',cxv],['wide',wide],['scr',scr],['flash',fl],['cam',cam_],['zm',shot.cz],['lite',lite]])gl.uniform1f(U[k],v);
 gl.uniform2f(U.pan,shot.cx,shot.cy);
 for(const k of K)COL.has(k)?gl.uniform3fv(U[k],c[k]):gl.uniform1f(U[k],c[k]);
 const S=new Float32Array(64),M=new Float32Array(32),WW=new Float32Array(64),AF=new Float32Array(64).fill(-1),AR=new Float32Array(64),Q=new Int32Array(16),asp=fixed?fixed[0]/fixed[1]:cv.clientWidth/cv.clientHeight,sq=asp<.6?Math.max(.8,asp/.5):1,lt=[];
 for(const s of slots){if(!s.v)continue;let[x,y,z,a,r,l]=s.v;const n=s.n,k=FIG[n][1];y+=hz;if(CITY.has(n))y+=.052*c.inl*(1-c.room);Q[s.i]=k;let wk=0,fl=s.fl||1;const ph=s.ph||0,did=acted(n,{x,y,z,r,a,wk:0});x=did.x;y=did.y;z=did.z;r=did.r;a=did.a;if(calm.matches)did.wk=0;else{const g=s.gs??={r:0,x:0,y:0,z:0},m=.10;for(const q in g)g[q]+=((did['g'+q]||0)-g[q])*m;r+=g.r;x+=g.x;y+=g.y;z*=1+g.z}
  if(!calm.matches){if(MOVES.has(k)&&!did.still){const t=goal.A||goal.cam?9:(T-(s.en??-99))/3.4;if(t<1){const e=1-(1-t)**2.2;x+=s.from*(.42-Math.abs(x)*.5)*(1-e);wk=Math.min(1,(1-t)*2.2)}wk=Math.max(wk,s.go>.06?Math.min(1,s.go*1.5):0);
    if(k!=14){const p=T*.26+ph;x+=.020*Math.sin(p);wk=Math.max(wk,.42*Math.max(0,Math.abs(Math.cos(p))-.35))}
    if(k==2&&!clipOf(n,'walk')){y+=wk*.0050*Math.abs(Math.sin(T*6.2+ph))*(z/.2);r+=wk*.014*Math.sin(T*6.2+ph)}if(k==9&&!clipOf(n,'walk'))y+=wk*.0035*Math.abs(Math.sin(T*5.4+ph))*(z/.2)}}
  wk=Math.max(wk,did.wk);
  /* a real animation where there is one: walking, then a turn to face the scene, or a clip the scene asks for */
  AF.set([-1,0,1,0],s.i*4);{const base=n=='gol1'?-1:1;let clip=null,fr=0,dir=fl;
   if(did.clip){const c=clipOf(n,did.clip);if(c){clip=did.clip;const[p0,p1]=PART[clip]?PART[clip].slice(1):[0,c[0]];fr=Math.min(p1-1,p0+Math.floor(did.u*(p1-p0)))}}
   else if(k==10&&!calm.matches&&clipOf(n,'fly')){clip='fly';fr=Math.floor(T*(n=='eagle'?8:13))%8;dir=WW[s.i*4+2]||1}
   else if(!calm.matches){const g=did.gait||'walk',c=clipOf(n,g),mv=wk>.36;if(c){const cyc=c[6],tn=c[0]-cyc;if(mv){clip=g;fr=Math.floor(T*(g=='run'?13:cyc))%cyc;dir=(did.dir||(goal.cam?fl*base:fl))*base;s.wt=T;s.wd=dir;s.wg=g}else if(tn&&s.wg==g&&T-(s.wt||-9)<tn/11){clip=g;fr=cyc+Math.floor((T-s.wt)*11);dir=s.wd}}}
   if(clip){const c=clipOf(n,clip),b=bank(n,clip);if(b){AF.set([b.i*BF+fr,c[5],dir,0],s.i*4);AR.set(c.slice(1,5),s.i*4);wk=0;moving=1}}else moving=0}if(did.wk&&k==14&&!clipOf(n,'walk'))y+=.003*Math.abs(Math.sin(T*6));
  WW.set([wk,ph,fl,POINT.has(n)||ALIAS[n]=='chariot'||n=='chariot'?1:.35],s.i*4);if(calm.matches)WW.set([0,0,fl,0],s.i*4);
  if(goal.on&&k==2){const b=slots.find(o=>o.n==goal.on);if(b?.off){const[ox,oy,or,bx]=b.off;y+=oy+(x-bx)*or;x+=ox;r+=or*.6}}
  const x_=x,y_=y,r_=r;if(k==3){const w=c.wave;y+=w*.03*sw(x,1.5)-.012*w;r+=w*.10*(sw(x+.05,1.5)-sw(x-.05,1.5))+.022*Math.sin(T*.8);if(!calm.matches){x+=.055*Math.sin(T*.13+s.i);y+=.004*Math.sin(T*1.1)}}
  if(k==3)s.off=[x-x_,y-y_,r-r_,x_];
  if(k==4){y+=.012*Math.sin(T*.7);r+=.02*Math.sin(T*.5);if(c.under>.5&&!calm.matches){x+=.11*Math.sin(T*.21)}}
  if(k==5){y+=.01*Math.sin(T*.6);r+=.08*Math.sin(T*.4)}
  if(k==10&&!calm.matches){const p=T*.20+s.i;x+=.20*Math.sin(p);y+=.030*Math.sin(T*.47)+.012*Math.sin(T*1.3);WW[s.i*4+2]=Math.cos(p)>=0?1:-1;r+=.10*Math.sin(T*.47)}
  S.set([x*sq,y,z*sq,a],s.i*4);M.set([r,l],s.i*2);
  const L={fire:[0,.38,.30,.72,1,.46,.14],pillar:[0,.45,.5,l>.4?.8:0,1,.5,.18],table:[.123,.485,.06,.8*(1.15-Math.min(1,(c.amb[0]+c.amb[1]+c.amb[2])/3)),1,.62,.26],scroll:[.36,.36,.06,.6,1,.62,.26],lampstand:[0,.92,.12,.85,1,.66,.28],ladder:[0,.5,.4,.8,1,.86,.55],angel:[0,.6,.35,.42,1,.93,.74],glory:[0,.55,.6,.45,1,.92,.72],manger:[-.08,.7,.18,.55,1,.80,.46],tent:[.11,.36,.06,.5,1,.6,.25],tomb:[-.03,.35,.2,.45,1,.86,.55],star:[0,.5,.1,.25,.9,.95,1]}[n];
  if(L&&L[3]*a>.02)lt.push([cxv-cam_+(x+L[0]*z)*sq,y+L[1]*z*sq,L[2]*Math.min(1,z*3),L[3]*a,L[4],L[5],L[6]]);else if(n=='shepherd'&&c.valley>.05)lt.push([cxv-cam_+(x+.18*z)*sq,y+.66*z*sq,.06,c.valley*a,1,.62,.26])}
 const LT=new Float32Array(12),LC=new Float32Array(9);lt.sort((a,b)=>b[3]-a[3]).slice(0,3).forEach((q,i)=>{LT.set(q.slice(0,4),i*4);LC.set(q.slice(4),i*3)});
 gl.uniform1iv(U.KD,Q);gl.uniform1iv(U.OR,new Int32Array([6,7,8,9,10,11,12,13].sort((a,b)=>(S[b*4+1]-(goal.front==slots[b].n?1:0))-(S[a*4+1]-(goal.front==slots[a].n?1:0)))));gl.uniform4fv(U.LT,LT);gl.uniform3fv(U.LC,LC);
 gl.uniform4fv(U.S,S);gl.uniform4fv(U.W,WW);gl.uniform4fv(U.AF,AF);gl.uniform4fv(U.AR,AR);gl.uniform2fv(U.M,M);gl.drawArrays(gl.TRIANGLES,0,3)}
function frame(n){requestAnimationFrame(frame);if(document.hidden||frame.off)return;const dt=n-last;if(dt<30&&!bn)return;last=n;if(bn)bn.push(dt);else if(dt<400)fps+=(1000/dt-fps)*.02;
 if(calm.matches){if(!dirty&&!after)return;dirty=0;step(1);draw();after?.();return}
 const s=Math.min(dt,100)/1000;T+=s;step(1-Math.exp(-s*1.9));camera(s);draw();after?.();
 if(fixed)return;if(dt>46&&dt<400){if(++slow>24){if(q>.62)q*=.82;else if(!lite)lite=1;else if(q>.40)q*=.85;else slow=-1e9;slow=Math.min(slow,0);size()}}else slow=Math.max(0,slow-1)}
addEventListener('resize',size);

/* ---------- Sound: wind, water, rain and a low chord, synthesised ---------- */
let ac,G={},sndOn=false;
function sound(on){sndOn=on;if(on&&!ac){try{ac=new (self.AudioContext||self.webkitAudioContext)()}catch{return}
  const b=ac.createBuffer(1,ac.sampleRate*4,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;G.nb=b;G.m=ac.createGain();G.m.gain.value=0;G.m.connect(ac.destination);
  const ch=(k,type,f,Q,lf,dep)=>{const s=ac.createBufferSource();s.buffer=b;s.loop=true;const F=ac.createBiquadFilter();F.type=type;F.frequency.value=f;F.Q.value=Q;const a=ac.createGain(),g=ac.createGain();a.gain.value=1-dep;const o=ac.createOscillator(),og=ac.createGain();o.frequency.value=lf;og.gain.value=dep;o.connect(og).connect(a.gain);s.connect(F).connect(a).connect(g).connect(G.m);g.gain.value=0;s.start(0,Math.random()*3);o.start();G[k]=g};
  ch('wind','bandpass',320,.7,.09,.45);ch('sea','lowpass',520,.3,.13,.5);ch('rain','highpass',2600,.2,.05,.1);ch('deep','lowpass',120,.5,.07,.3);
  G.pad=ac.createGain();G.pad.gain.value=.02;G.pad.connect(G.m);[98,146.83,196,246.94].forEach((f,i)=>{const o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.value=f;o.detune.value=i*3-4;g.gain.value=.8/(i+1);o.connect(g).connect(G.pad);o.start()})}
 if(ac){on&&ac.resume();G.m.gain.setTargetAtTime(on?.55:0,ac.currentTime,.4);tune();clearTimeout(sc);if(on)sc=setTimeout(score,300)}}
function tune(){if(!ac||!G.sea)return;const s=goal,t=ac.currentTime,set=(k,x)=>G[k].gain.setTargetAtTime(x,t,.9),u=s.under;
 set('wind',(.05+s.storm*.5+s.valley*.18)*(1-u));set('sea',(s.room>.5?.0:s.inl>.5?.012:s.ground>.5?.05:.16)+s.wave*.32*(1-u));set('rain',s.rain*.10);set('deep',.1+u*1.6+s.storm*.7);set('pad',.022*(1-s.storm*.7))}



/* ---- a score composed as it plays: the scene's mood picks the scale and chords, and a plucked string answers now and then ---- */
let mus=true,sc=0,bar=0;const SCALES={light:[0,2,4,7,9],dusk:[0,2,3,7,9],dark:[0,3,5,7,10]},CH_={light:[[0,7,16],[-3,4,12],[5,12,21],[-5,2,14]],dusk:[[0,7,15],[-4,3,12],[3,10,19],[-2,5,14]],dark:[[0,7,12],[-4,3,8],[-5,2,7],[0,7,15]]};
function pluck(f,v,t){const n=Math.round(ac.sampleRate/f),len=ac.sampleRate*2.4|0,k='p'+Math.round(f);let b=(G.pl??={})[k];if(!b){b=ac.createBuffer(1,len,ac.sampleRate);const d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(.5+.5*Math.sin(i/n*Math.PI));for(let i=n;i<len;i++)d[i]=(d[i-n]+d[i-n+1>i-1?i-n:i-n+1])*.4985;for(let i=0;i<len;i++)d[i]*=1-i/len;G.pl[k]=b}
 const s=ac.createBufferSource(),g=ac.createGain(),F=ac.createBiquadFilter();s.buffer=b;F.type='lowpass';F.frequency.value=2600;g.gain.value=v;s.connect(F).connect(g).connect(G.m);s.connect(g);s.start(t)}
function score(){clearTimeout(sc);if(!sndOn||!mus||!ac)return;const s=goal,m=s.storm>.4||s.under>.5||s.valley>.3?'dark':s.stars>.5||s.room>.5||s.quake>0?'dusk':'light',t=ac.currentTime+.08,root=110*2**((((s.seed||0)*7|0)%5-2)/12),c=CH_[m][bar++%4],L=5.6;
 if(!document.hidden){c.forEach((n,i)=>{const o=ac.createOscillator(),o2=ac.createOscillator(),g=ac.createGain(),F=ac.createBiquadFilter();o.type='triangle';o2.type='sine';o.frequency.value=root*2**(n/12);o2.frequency.value=o.frequency.value*1.004*2;F.type='lowpass';F.frequency.value=m=='dark'?520:900;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime([.085,.05,.035][i],t+2.2);g.gain.setValueAtTime([.085,.05,.035][i],t+L-1);g.gain.linearRampToValueAtTime(0,t+L+1.8);const h=ac.createGain();h.gain.value=.22;o.connect(F);o2.connect(h).connect(F);F.connect(g).connect(G.m);o.start(t);o2.start(t);o.stop(t+L+2);o2.stop(t+L+2)});
  const S=SCALES[m];if(bar%4!=0||m!='dark'){let p=1+Math.random()*3|0,at=Math.random()<.5?0:.7;const N=2+Math.random()*4|0;for(let i=0;i<N;i++){pluck(root*4*2**((S[p%5]+12*(p/5|0))/12),(m=='dark'?.07:.11)*(1-.12*i),t+at);p=Math.max(0,p+[-1,1,1,2,-2][Math.random()*5|0]);at+=[.35,.7,.7,1.05][Math.random()*4|0]}}}
 sc=setTimeout(score,L*1000)}
/* What a figure does, as well as where it stands. Every action starts a moment after the scene does and lasts a set time. */
/* short sounds for things that happen: made from the same noise as the wind */
const FXV={};
function fx(n){if(!ac||!sndOn||document.hidden)return;let t=ac.currentTime;const b=G.nb,src=()=>{const s=ac.createBufferSource();s.buffer=b;s.loop=true;return s},env=(f,v,a,h,d,ty='lowpass',f2=f)=>{const s=src(),F=ac.createBiquadFilter(),g=ac.createGain();F.type=ty;F.frequency.setValueAtTime(f,t);F.frequency.exponentialRampToValueAtTime(f2,t+a+h+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.setValueAtTime(v,t+a+h);g.gain.exponentialRampToValueAtTime(.001,t+a+h+d);s.connect(F).connect(g).connect(G.m);s.start(t,Math.random()*2);s.stop(t+a+h+d+.1)};
 const tone=(f,f2,v,d)=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f2,t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(g).connect(G.m);o.start(t);o.stop(t+d+.05)};
 /* each sound has a deep part for headphones and a middle part that a phone's small speaker can carry */
 const g0=FXV[n]||1,E_=(f,v,...a)=>env(f,v*g0,...a),t_=(f,f2,v,d)=>tone(f,f2,v*g0,d);
 if(n=='thud'){t_(120,42,.9,.6);t_(330,120,.5,.28);E_(900,.9,.006,.05,.45,'lowpass',240)}else if(n=='hit'){t_(520,170,.6,.14);E_(2100,1,.003,.02,.13,'bandpass')}else if(n=='whirl'){const t0=t;for(let i=0;i<5;i++){t=t0+i*.36;env(700,1.1*g0,.12,.05,.20,'bandpass',1500)}}else if(n=='whoosh')E_(800,1,.05,.06,.35,'bandpass',2800);
 else if(n=='rumble'){E_(130,1,.5,2.4,1.6);E_(420,.55,.6,2.2,1.4,'bandpass',300);t_(58,34,.5,3)}else if(n=='stone'){E_(480,1,.35,2.1,.6,'bandpass',360);E_(1500,.22,.3,2,.6,'bandpass',1100)}else if(n=='rush')E_(520,.8,1.2,4,2.4,'lowpass',1500);else if(n=='crash'){E_(1500,1,.2,1.5,3.2,'lowpass',340);t_(90,38,.5,1.4)}
 else if(n=='light'){for(const f of[392,494,587,784,1175])t_(f,f*1.003,.10,3.2)}else if(n=='steps')for(let i=0;i<5;i++)setTimeout(()=>{const u=ac.currentTime,o=ac.createOscillator(),g=ac.createGain();o.frequency.setValueAtTime(260,u);o.frequency.exponentialRampToValueAtTime(90,u+.12);g.gain.setValueAtTime(.28*g0,u);g.gain.exponentialRampToValueAtTime(.001,u+.16);o.connect(g).connect(G.m);o.start(u);o.stop(u+.2)},i*620)}
let qT=-9;const show=(z,snap)=>{const q0=goal?.quake||0;goal=flat(full(z));if(goal.quake>0&&!q0)qT=T;goal.A=z.a||null;goal.face=z.f||{};goal.cam=z.c||null;goal.ramp=z.r||null;goal.front=z.h||null;goal.on=z.on||null;goal.t0=T;if(z.g)goal.glow=Math.min(1.7,goal.glow+z.g);if(z.k&&story){[shot.k,shot.who]=z.k;shot.t=T;shot.d=z.k[2]||1;shot.i=(shot.i||0)+1}for(const q of z.q||[])setTimeout(()=>fx(q[0]),(q[1]||0)*1000);
 for(const s of slots)if(s.n&&goal.face[s.n])s.fl=goal.face[s.n];if(cur)cur.seed=goal.seed;if(shot.who&&!goal.F[shot.who]||!shot.k)frameShot(0);if(snap||!cur){cur=structuredClone(goal);if(snap)for(const s of slots)if(!goal.F[s.n]){s.n=null;s.v=null}}cast();dirty=1;tune()};
const start=()=>{if(!gl){try{goFlat()}catch{return false}size()}else{setup();size();if(!gl.isContextLost()&&!gl.getProgramParameter(pr,gl.LINK_STATUS))goFlat()}for(let i=0;i<8;i++)step(.6);requestAnimationFrame(frame);
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();goFlat()});cv.addEventListener('webglcontextrestored',()=>{unFlat();setup();size()});new ResizeObserver(size).observe(cv);return true};
document.addEventListener('visibilitychange',()=>{if(document.hidden)ac?.suspend();else if(sndOn)ac?.resume()});
return{NAMES,FIG,get ac(){return ac},get out(){return G.m},music(b){mus=b;score()},fix(w,h){fixed=w?[w,h]:null;size()},onframe(f){after=f;dirty=1},canvas:cv,fx,shot(i){frameShot(i)},tick(s){for(let i=0;i<s*30;i++){T+=1/30;step(1-Math.exp(-1.9/30));camera(1/30)}draw()},rest(b){frame.off=b},soon(z){for(const n in z.s||{})if(FIG[n]){want(n);if(!calm.matches){if(FIG[n][1]==10)getStrip(n,'fly');else if(!z.c&&MOVES.has(FIG[n][1]))getStrip(n,'walk')}}for(const n in z.a||{})for(const a of z.a[n])if(a[0]=='play')getStrip(n,a[3]);else if(a[0]=='go'||a[0]=='away')getStrip(n,a[6]||'walk')},get flat(){return!!fl2},get ready(){return Object.keys(goal.F).every(n=>LIVE[n]||pic[n]?.ok)},slots,MOODS,base,full,show,start,sound,get soundOn(){return sndOn},get fps(){return Math.round(fps)},get sharp(){return q},get lite(){return lite},set lite(v){lite=v},cinema(b){story=b;dirty=1},snap(){step(1);dirty=1},
 view(){return{hz,cx:cxv,h:cv.clientHeight,w:cv.clientWidth}},error(){return gl&&gl.getError()},
 /* run one scene at full speed and report frame times */
 async bench(z,sec){show(z,true);q=1;size();await new Promise(r=>setTimeout(r,700));bn=[];await new Promise(r=>setTimeout(r,sec*1000));const d=bn.sort((a,b)=>a-b);bn=null;return{fps:Math.round(1000/(d.reduce((a,b)=>a+b,0)/d.length||1)),slow:Math.round(d[d.length*.95|0]||0),frames:d.length,sharp:q}}};
};
