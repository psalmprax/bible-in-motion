"""engine.js (free app) -> app/engine.js (Real View): same stage and direction, new way of drawing"""
import re
s=open('/home/claude/bible/engine.js').read()
def sub(a,b,n=1):
    global s
    if a not in s:raise SystemExit('missing: '+a[:90])
    s=s.replace(a,b,n)
s=s.replace(s[:s.index('\n')],"/* Bible in Motion, Real View: places, people and skies were path-traced once under separate lights; this engine mixes them live for any hour, any verse. */",1)
# ---- shader: declarations
sub("uniform float zm,lite;uniform vec2 pan;","uniform float zm,lite;uniform vec2 pan;uniform sampler2D C0,L0,D0,C1,L1,D1,K0,K1;uniform float pm,sm,on0,on1,fx0,fx1,sx0,sx1,ky,rk,sd,ss,fg,ex,ps;uniform vec3 Am,Su,La,Wt;uniform vec4 smk;uniform float smo;uniform vec3 tn0,tn1;\nvec3 tm(vec3 x){x*=ex;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return pow(clamp(x,0.,1.),vec3(.4545));}\nvec3 li(vec3 c){return pow(max(c,0.),vec3(2.2));}\n")
# ---- figures: baked light instead of a sum of normals
a=s.index(" vec2 d=normalize(vec2(sunX-s.x,hz+sunY-s.y-s.z*.5)+.001)");b=s.index(" if(kd==6){vec3 w=t.rgb/t.a;")
s=s[:a]+''' if(kd==6)t*=smoothstep(-.004,M[i].y>.85?.30:.012,q.y+(M[i].y>.85?.10*(fb(vec2(q.x*7.+T*.05,q.y*6.))-.5):0.));if(kd==1||kd==8)t*=smoothstep(.0,.045,q.y+.012*sin(q.x*90.)*sin(q.x*37.));
 vec3 k3=li(an?textureLod(FN,vec3(fu,AF[i].x),max(0.,l-1.)).rgb:textureLod(NM,uv,max(0.,l-1.)).rgb);if((an?AF[i].z:(kd<7||kd>13||kd==9||kd==10)?fl_:1.)<0.)k3.rg=k3.gr;
 float ao=(kd==3||kd==4||kd==5||kd==10)?1.:mix(.62,1.,smoothstep(0.,.16,q.y));vec3 C=li(t.rgb/max(t.a,.004)),LL=Am*ao+Su*(mix(k3.r,k3.g,sd)*ky+k3.b*rk)+La*(k3.r+k3.g)*.5+max(M[i].y,0.)*.5;
 for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=LT[j].xy-p;float d=length(v*vec2(1.,.8));LL+=LC[j]*LC[j]*LT[j].w*exp(-d*6.5)*1.7*(.10+mix(k3.r,k3.g,smoothstep(-.06,.06,v.x))+k3.b*.5);}
 if(kd==6&&M[i].y>.85){C=mix(vec3(dot(C,vec3(.4,.5,.1))),vec3(1.,.72,.34),.55)*(.35+1.5*dot(C,vec3(.4,.5,.1)));LL+=vec3(.55,.42,.22);}vec3 col=tm(C*LL);if(kd==6||kd==8){vec3 fc=textureLod(K0,vec2(.5,.93),6.).rgb;fc=tm(fc*fc*4.*.55*Wt);col=mix(col,fc,clamp(fg*(s.z>.55?.30:.10),0.,.8)*(1.-room));}
 col*=t.a;
'''+s[b:]
sub("col+=t.a*smoothstep(.26,.40,w.r-w.b)*smoothstep(.86,.97,w.r)*vec3(1.,.62,.26)*(1.1-.7*min(1.,dot(amb,vec3(.3))));}","float wi=smoothstep(.30,.42,w.r-w.b)*smoothstep(.90,.98,w.r);col=mix(col,t.a*mix(vec3(.16,.12,.09),vec3(1.05,.66,.28),smoothstep(.75,.30,dot(Am,vec3(.4,.4,.4)))),wi);}")
sub("float l=max(0.,log2(512.*px/s.z));","float l=max(0.,log2(768.*px/s.z)-.25);")
# ---- sky
a=s.index("vec3 above(vec2 p){");b=s.index("float swell(float x,float f)")
s=s[:a]+'''vec3 sk(sampler2D K,vec2 p,float sx){float v=p.y-hz,sp_=.026*(1.+storm*2.2),am=(.035+.10*max(v,0.))*(1.+storm);vec2 f=fract(T*sp_*.5+vec2(0.,.5));float w=abs(2.*f.x-1.);vec2 u=vec2((p.x-cx+cam*.12-(sunX-sx))/1.8+.5,1.-(v+.02)/.72);u.x=abs(mod(u.x+1.,2.)-1.);u.y=clamp(u.y,.002,.998);
 vec3 a=textureLod(K,u+vec2((f.x-.5)*am,0.),max(0.,log2(720.*px))).rgb,b=textureLod(K,u+vec2((f.y-.5)*am,0.),max(0.,log2(720.*px))).rgb;a=mix(a,b,w);return a*a*4.;}
vec3 above(vec2 p){float v=p.y-hz;vec2 s=vec2(cx+sunX,hz+sunY);float d=length(p-s),ax=abs(p.x-s.x),y=clamp(v/(1.-hz),0.,1.2);
 vec3 h=vec3(0);if(sm<.999)h=sk(K0,p,sx0);if(sm>.001)h=mix(h,sk(K1,p,sx1),sm);h*=.55*Wt;float cl=clamp(dot(h,vec3(.33))*9.,0.,1.);
 h+=Su*glow*(exp(-d*6.)*.13+exp(-d*22.)*.8)*(1.-storm);h+=Su*disk*(1.-storm)*(smoothstep(.0215,.0165-px,d)*14.+exp(-d*60.)*1.6);vec3 c=tm(h);
 if(stars>.01){vec2 g=p*62.,i=floor(g),f=fract(g)-.5;float h_=h1(i);vec2 j=vec2(h1(i+7.),h1(i+13.))-.5;float m=smoothstep(.07+.09*fract(h_*77.),.0,length(f-j*.6))*step(.70,h_)*(.55+.45*sin(T*1.7+h_*90.));float b=fb(vec2(p.x*2.2+p.y*1.6,p.y*2.-p.x)*1.6);float mw=exp(-pow((p.x-cx)*.8-(p.y-.8)*.7,2.)*16.);c+=stars*(1.-cl*.8)*(m*(.35+.9*fract(h_*31.))*vec3(.9,.95,1.1)+mw*b*b*vec3(.30,.28,.42))*smoothstep(0.,.25,y);}
 if(moon>.01){vec2 q=p-vec2(cx-.13,.86);float r=length(q),a=smoothstep(.024,.0235-px*1.5,r);float cr=a*(.50+.42*smoothstep(.30,.62,fb(q*70.+3.)))*mix(.72,1.,smoothstep(.018,-.02,q.x*.8+q.y*.5));c=mix(c,vec3(1.,.96,.87)*cr*1.12,moon*a);c+=moon*(1.-a)*(exp(-(r-.024)*30.)*.16+exp(-r*9.)*.09)*vec3(.72,.82,1.);}
 c+=flash*(.25+.6*fb(p*3.))*vec3(.55,.62,.8)*exp(-abs(p.x-cx-.12)*3.);
 if(bow>.01){float r=(length(p-vec2(cx+.02,hz-.10))-.44)/.055;if(r>0.&&r<1.){vec3 k=clamp(vec3(1.6-abs(r-1.)*3.4,1.35-abs(r-.52)*3.2,1.5-abs(r-.12)*3.2),0.,1.);c+=k*bow*.30*smoothstep(0.,.2,r)*smoothstep(1.,.8,r)*smoothstep(0.,.05,y);}}
 if(birds>.01)for(int i=0;i<9;i++){float f=float(i);vec2 b=vec2(cx-.20+f*.045+.03*sin(f*5.)+.10*sin(T*.05+1.),hz+.30-abs(f-3.)*.018+.012*sin(T*.6+f*2.));vec2 q=(p-b)/(.0095+.0025*sin(f*9.));if(abs(q.x)<1.2){float k=abs(q.x),w=.55*sin(T*5.+f*1.7);float e=abs(q.y-(k*w+k*(1.-k)*.55));c=mix(c,c*.16,birds*smoothstep(.17*(1.15-k)+px*50.,.02,e)*step(k,1.05));}}
 return c;}
/* a place: colour, how it takes light from each side, how far away it is */
vec4 pl(sampler2D C,sampler2D L_,sampler2D D,float fx,vec2 p,float lo,out vec3 k,out float dp){float v=(p.y-hz)/ps,x=(p.x-cx)/ps;vec2 uv=vec2(x*fx/1.5+.5,(.54-v)/1.08);uv.y=clamp(uv.y,.001,.999);dp=textureLod(D,uv,1.).r;x+=cam*mix(1.05,.26,smoothstep(0.,.32,textureLod(D,uv,3.6).r));uv.x=x*fx/1.5+.5;
 vec3 g=textureLod(C,uv,3.5).rgb;float gr=clamp((g.g-max(g.r*.97,g.b*1.05))*16.,0.,1.);uv.x+=gr*(sin(T*1.35+x*29.+v*15.)+.6*sin(T*2.2+x*77.)+.5*sin(T*.4+x*5.))*.0013*(1.+storm*2.);uv.x=abs(mod(uv.x+1.,2.)-1.);
 float l=max(0.,log2(1382.*px/(1.08*ps))-.35+lo);k=li(textureLod(L_,uv,max(0.,l-.4)).rgb);if(fx<0.)k.rg=k.gr;return textureLod(C,uv,l);}
/* the shape of a figure thrown on the ground by the sun, long and soft */
float shade(int i,vec2 p,out float bl){vec4 s=S[i];bl=0.;if(s.w<.01||KD[i]==7||KD[i]==10||KD[i]>18)return 0.;vec2 e=(p-vec2(cx-cam+s.x,s.y+.004));vec2 b=e/vec2(s.z*.30,e.y>0.?s.z*.03:s.z*.075);bl=.75*s.w*exp(-dot(b,b)*1.4);
 float len=mix(.55,1.5,smoothstep(.22,.04,sunY)),h=-e.y/(s.z*len);if(h<0.||h>1.)return 0.;float qx=(e.x-(s.x-sunX)*(-e.y)*1.8)/s.z/(1.+h*.15);bool an=AF[i].x>=0.;float fl_=W[i].z<0.?-1.:1.;float a;
 if(an){qx*=AF[i].z;if(qx<AR[i].x||qx>AR[i].z||h<AR[i].y||h>AR[i].w)return 0.;vec2 q=vec2(qx-AR[i].x,AR[i].w-h)/(AR[i].zw-AR[i].xy);a=textureLod(FA,vec3(AF[i].y>.5?q.yx:q,AF[i].x),2.4+h*3.4).a;}
 else{if(KD[i]<7||KD[i]>13||KD[i]==9)qx*=fl_;if(abs(qx)>.47||h>.98)return 0.;a=textureLod(A,(vec2(float(i%4),float(i/4))+vec2(qx+.5,1.-h))*.25,3.+h*3.4).a;}
 return a*s.w*(1.-min(1.,h*(KD[i]==14||KD[i]==9?1.5:.62)));}
vec3 lamp(vec2 p){vec3 q=vec3(0);for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=(p-LT[j].xy+vec2(0,LT[j].z*.4))*vec2(1.,p.y<hz?2.:1.2);q+=LC[j]*LC[j]*LT[j].w*exp(-length(v)*6.);}return q;}
/* one place, lit for this hour; premultiplied, so sky and water can show through */
vec4 place(sampler2D C,sampler2D L_,sampler2D D,float fx,vec2 p,float lo,float sh,float ao,vec3 fc,vec3 tn){vec3 k;float dp;vec4 t=pl(C,L_,D,fx,p,lo,k,dp);if(t.a<.004)return vec4(0);vec3 c=li(t.rgb/t.a)*tn;
 float dt=1.+(ns(p*vec2(330.,620.))+ns(p*vec2(700.,1100.))-1.)*.13*smoothstep(hz-.04,hz-.25,p.y);float cy=(p.y-hz)*(p.y<hz?9.:3.)+dp*.9;float cs=1.-.62*(1.-room)*smoothstep(.25,.6,ss)*smoothstep(.50,.70,ns(vec2((p.x-cx)*3.1+T*.075,cy*1.3-T*.03+3.))*.75+ns(vec2((p.x-cx)*8.4+T*.16,cy*3.1))*.25);vec3 LL=mix(Am*ao+Su*cs*(mix(k.r,k.g,sd)*ky+k.b*rk)*(1.-sh),Am*(.30+k.b*1.1)*ao+Su*k.r*1.5+La*k.g*1.35*ao,room);
 vec3 o=tm(c*dt*(LL+lamp(p)*2.2));o=mix(o,fc,clamp(fg*pow(dp,1.12),0.,.96)*(1.-room));return vec4(o*t.a,t.a);}
vec4 land_(vec2 p,float lo,float sh,float ao,vec3 fc){vec4 a=vec4(0),b=vec4(0);if(pm<.999&&on0>.01)a=place(C0,L0,D0,fx0,p,lo,sh,ao,fc,tn0)*on0;if(pm>.001&&on1>.01)b=place(C1,L1,D1,fx1,p,lo,sh,ao,fc,tn1)*on1;return mix(a,b,pm);}
'''+s[b:]
# ---- composition
a=s.index(" float gt=ground>.01?");b=s.index(" if(part>.01){")
s=s[:a]+''' float sh=0.,bl=0.,lf=smoothstep(.02,.0,abs(1.-room));vec3 fc;{vec2 q=vec2(clamp((p.x-cx-(sunX-sx0))/1.8+.5,.05,.95),.93);vec3 f0=textureLod(K0,q,5.).rgb;f0*=f0;if(sm>.001){vec3 f1=textureLod(K1,q,5.).rgb;f0=mix(f0,f1*f1,sm);}fc=tm(f0*4.*.55*Wt+Su*glow*.10*exp(-abs(p.x-s.x)*4.));}
 if(p.y<hz)for(int i=6;i<14;i++){float b,q=shade(i,p,b);sh=max(sh,q);bl=max(bl,b);}
 vec4 G=land_(p,0.,sh*ss,1.-bl*(.55+.2*room),fc);
 if(G.a>.995)c=G.rgb;
 else if(p.y>=hz||room>.5)c=above(p)*(1.-G.a)+G.rgb;
 else{float d=hz-p.y,z=1./(d+.014);vec2 q=vec2((p.x-cx+cam)*z*.9,z*2.1);float n1=ns(q*vec2(2.6,1.7)+vec2(T*.42,T*.30)),n2=ns(q*vec2(6.3,3.7)+vec2(-T*.55,T*.62)),n3=ns(q*vec2(15.,8.)+vec2(T*.9,-T*.7));float of=((n1-.5)*.62+(n2-.5)*.46+(n3-.5)*.26*smoothstep(.02,.12,d))*(.045+wave*.16)*min(1.,d*7.+.10);
  vec2 r=vec2(p.x+of*.55,hz+max(d*.94+of*1.1,0.));vec3 rf=above(r);vec4 g=land_(r,2.,0.,1.,fc);rf=rf*(1.-g.a)+g.rgb;for(int i=3;i<6;i++)if(KD[i]==3){vec4 r_=spr(i,vec2(p.x+of*.7,2.*S[i].y-p.y+S[i].z*.10+of));rf=mix(rf,r_.rgb/max(r_.a,.05)*.62,smoothstep(.2,.95,r_.a)*.72);}
  for(int i=6;i<14;i++)if(S[i].w>.01&&KD[i]!=7&&S[i].y<hz){vec4 r_=spr(i,vec2(p.x+of*.7,2.*S[i].y-p.y));rf=mix(rf,r_.rgb/max(r_.a,.05)*.6,smoothstep(.2,.95,r_.a)*.6);}
  float fr=mix(.92,.30,smoothstep(.0,.42,d+of*.8));vec3 dc=tm(vec3(.010,.055,.062)*(Am*1.6+Su*.35+.01));c=mix(dc,rf,fr);
  float gl=pow(clamp(n1*.5+n2*.35+n3*.35,0.,1.),7.)*smoothstep(.0,.05,d)+.12*smoothstep(.03,.0,d);c+=sqrt(clamp(Su,0.,1.))*glow*gl*exp(-abs(p.x-s.x)*(5.+d*3.))*(1.-storm*.85)*1.5;c+=moon*gl*.6*exp(-abs(p.x-cx+.13)*13.)*vec3(.7,.8,1.);c=mix(c,fc,fg*.45*smoothstep(.09,.0,d));
  if(hover>.01){float hx=cx+.1*sin(T*.23);c+=hover*vec3(.55,.68,.85)*(.28*exp(-length((p-vec2(hx,hz-.02))*vec2(2.6,9.)))*(.4+n1));}
  c=c*(1.-G.a)+G.rgb;}
 if(hover>.01&&p.y>=hz){float hx=cx+.1*sin(T*.23);c+=hover*vec3(.5,.62,.8)*exp(-length((p-vec2(hx,hz+.05))*vec2(3.2,8.)))*(.1+.5*fb(p*vec2(5.,11.)+vec2(T*.12,-T*.05)));}
 float wa=smoothstep(.16,.5,wave)*(1.-room);
 for(int i=0;i<4;i++){float f=float(i);if(i==2)for(int j=3;j<6;j++)if(KD[j]==3||under<.5)put(c,j,p);
  if(wa>.0){float w=hz-.012-f*.055+wave*(.018+f*.012)*swell(p.x-cx,f)+wave*.014*ns(vec2(p.x*26.+T,f+T*.5))+.004*ns(vec2(p.x*90.-T,f));float a=smoothstep(-px,px*2.,w-p.y);if(a>0.){float dd=w-p.y;vec2 q=vec2(p.x*9.+f*3.+T*.3,dd*26.-T*.25);float n=fd(q),n_=fd(q+vec2(.16,-.22));float sl=clamp(.5+(n-n_)*3.,0.,1.);
    vec3 k=mix(fc*.62,tm(vec3(.012,.045,.050)*(Am*1.8+.02)),clamp(dd*12.+.10,0.,1.));k*=.62+.75*sl;float fo=smoothstep(.52,.74,ns(vec2(p.x*60.-T*.8,dd*150.))*.42+n*.62+.14-dd*12.);k=mix(k,fc*1.05+.10,fo*.72*min(1.,storm*1.4+.2));c=mix(c,k,a*wa);}}}
 if(smo>.01)for(int i=0;i<2;i++){vec2 o_=i==0?smk.xy:smk.zw;vec2 e=p-vec2(cx+o_.x-cam*.5,hz+o_.y);float f=float(i),t=e.y/.25;if(t>0.&&t<1.){float w=.005+.042*t,x=e.x-.07*t*t*(sunX>0.?-1.:1.)-(fb(vec2(e.y*8.-T*.32,f*9.))-.5)*.09*t;float a=exp(-x*x/(w*w))*smoothstep(.25,.75,fb(vec2(x*26.,e.y*13.-T*.55+f*5.)))*(1.-t)*smoothstep(0.,.05,t)*.62*smo;c=mix(c,mix(fc,Am+.05,.35),a);}}
 for(int i=0;i<3;i++)put(c,i,p);

'''+s[b:]
a=s.index(" if(room>.01){vec2 w=vec2(p.x-cx+cam*.6,p.y);");b=s.index(" for(int j=0;j<8;j++){int i=OR[j];")
s=s[:a]+''' if(room>.5&&gold<.5){vec2 bd=vec2(p.x-cx+cam*.6,p.y)-vec2(fx0*(pm<.5?1.:fx1*fx0)*-.20,hz+.24)*ps;float sgn=pm<.5?fx0:fx1;bd.x*=sgn;float t=(bd.x*.42-bd.y)/1.085,off=abs(bd.x+bd.y*.42)/1.085;float bm=smoothstep(.040+t*.10,.0,off)*smoothstep(0.,.05,t)*exp(-t*2.6);c+=sqrt(max(Su,0.))*bm*.16*(.7+.5*fb(vec2(p.x*7.-T*.03,p.y*7.+T*.02)));}
'''+s[b:]
a=s.index(" if(ground>.3&&bloom+valley>.05");b=s.index(" for(int j=0;j<3;j++)if(LT[j].w>.01){float d=length((p-LT[j].xy)");s=s[:a]+s[b:]
sub("for(int j=3;j<6;j++){vec4 k=spr(j,p);if(k.a<.01||KD[j]==3)continue;","for(int j=3;j<6;j++){vec4 k=spr(j,p);if(k.a<.01||KD[j]==3)continue;")
a=s.index(" c=c*(1.+c*.12)/(1.+c*.24)*1.10;");b=s.index("o=vec4(c,1);}`;");s=s[:a]+" {float d=length((p-s)*vec2(1.,1.15));c+=sqrt(clamp(Su,0.,1.))*glow*disk*(1.-storm)*(1.-room)*(1.-under)*exp(-d*5.5)*.16;}\n c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.30);c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.10);c+=(h1(gl_FragCoord.xy+fract(T)*61.)-.5)*.026;"+s[b:]
a=s.index("if(a>0.){float dp=ax-e;float n=fb(vec2(dp*9.");b=s.index("c=mix(c,k,a);}}",a)
s=s[:a]+'''if(a>0.){float dp=ax-e,pz=1./(.10+dn*.9+ax*.35);vec2 q=vec2(log(ax+.05)*7.*sd,p.y*4.2*pz*.35);float n=fd(q*vec2(1.6,1.1)+vec2(3.,-T*.10)),n_=fd(q*vec2(1.6,1.1)+vec2(3.13,-T*.10-.10));float st=fb(vec2(q.x*9.+n*2.,p.y*3.2+T*1.05)),s2=ns(vec2(q.x*13.+n*4.,p.y*7.+T*1.6));float lt=clamp(.42+(n-n_)*3.2,0.,1.);
   vec3 b=mix(vec3(.002,.022,.030),vec3(.020,.066,.082),smoothstep(.2,.8,n)*(.35+.65*smoothstep(-.25,.35,p.y-hz)))*.62+vec3(.010,.014,.014);vec3 L_=Am*(.55+.9*lt)+Su*(.18+.75*lt*lt);float fm=smoothstep(.55,.95,st*.78+s2*.26)*.55;fm=max(fm,smoothstep(.060,.0,H-p.y)*(.35+.65*s2)*1.1);fm=max(fm,smoothstep(.030,.0,dp)*(.30+.7*s2)*op);fm=max(fm,smoothstep(.10,.0,p.y-(hz-dn-.52))*.0);
   vec3 k=tm(mix(b*3.2,vec3(.62,.68,.68),clamp(fm,0.,1.))*L_+Su*vec3(.045,.085,.082)*pow(clamp(1.-dp*2.2,0.,1.),3.)*(.4+.6*n)*smoothstep(-.1,.3,p.y-hz));k=mix(k,fc,.35*smoothstep(.20,.0,ax)*fg);'''+s[b:]
sub("a=o.a=new Image(),b=o.b=new Image();a.fetchPriority=b.fetchPriority='low';a.onload=b.onload=()=>{o.ok++;dirty=1};a.onerror=b.onerror=()=>{delete strip[f]};a.src='art/'+f+'.webp';b.src='art/'+f+'_n.webp';return o","a=o.a=o.b=new Image();a.fetchPriority='low';a.onload=()=>{o.ok=2;dirty=1};a.onerror=()=>{delete strip[f]};a.src='art/'+f+'.webp';return o")
sub("cx2.drawImage(im,k.n%7*w,(k.n/7|0)*h,w,h,0,0,w,h)","cx2.drawImage(im,k.n%7*w,(k.n/7|0)*h+(u==4?1024:0),w,h,0,0,w,h)")
# ---- textures
sub("gl.texStorage2D(gl.TEXTURE_2D,9,gl.RGBA8,2048,2048)","gl.texStorage2D(gl.TEXTURE_2D,u==1?9:8,gl.RGBA8,u==1?3072:1536,u==1?3072:1536)")
sub("gl.uniform1i(U.FN,4);","gl.uniform1i(U.FN,4);['C0','L0','D0','C1','L1','D1','K0','K1'].forEach((k,i)=>{tex(5+i,()=>{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4))},gl.CLAMP_TO_EDGE);gl.uniform1i(U[k],5+i)});PS.forEach(q=>q.k=q.n=null);KS.forEach(q=>q.k=q.n=null);sets();")
a=s.index("function fill(s){");b=s.index("function cast(){")
s=s[:a]+'''function fill(s){const im=pic[s.n].i;for(const h of[0,1]){const w=h?384:768;if(half.width!=w)half.width=half.height=w;hx.clearRect(0,0,w,w);hx.drawImage(im,h*768,0,768,768,0,0,w,w);gl.activeTexture(gl.TEXTURE1+h);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,h==0);gl.texSubImage2D(gl.TEXTURE_2D,0,s.i%4*w,(s.i/4|0)*w,gl.RGBA,gl.UNSIGNED_BYTE,half);gl.generateMipmap(gl.TEXTURE_2D)}s.on=1;dirty=1}
/* ---- places and skies: two of each on the graphics card; the next one is fetched, then the picture dissolves into it ---- */
const PS=[{m:0},{m:0}],KS=[{},{}],BL={meadow:['meadow','meadow2'],desert:['desert','desert2'],mount:['mount','mount2'],city:['city','city2'],village:['village','village2','road'],camp:['camp','camp2'],temple:['temple','temple2'],road:['road'],jerusalem:['jerusalem','jerusalem2']};let pi=0,si=0,pm=0,sm=0,wantP='',wantK='',lc=null,lg=null;
const img=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>ok(i));i.onerror=no;i.src='pl/'+u+'.webp'});
function up(unit,im,pre,x,y,w,h){gl.activeTexture(gl.TEXTURE0+unit);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,pre);let q=im;if(w){const k=w<500?1:Math.min(1,Math.max(.55,cv.height*1.15/1382)),c=document.createElement('canvas');c.width=w*k&~1;c.height=h*k&~1;c.getContext('2d').drawImage(im,x,y,w,h,0,0,c.width,c.height);q=c}gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,q);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.generateMipmap(gl.TEXTURE_2D)}
let busyP=0,busyK=0;
async function sets(){if(!pr||!goal)return;
 if(!busyP&&PS[pi].k!=wantP){const k=wantP,i=PS[pi].k==null?pi:1-pi,o=PS[i];if(o.k!=k||o.f===undefined){busyP=1;const n=k.replace(/-$/,'');try{if(n&&o.n!=n){const g=await img(n);up(5+i*3,g,true,0,0,1728,1244);up(6+i*3,g,false,0,1244,1296,933);up(7+i*3,g,false,1296,1244,432,311);o.n=n}o.k=k;o.f=k.endsWith('-')?-1:1;o.m=n?1:0;if(PS[pi].k==null||i==pi)pi=i;else pi=i;dirty=1}catch{o.k=k;o.n=null;o.m=0;o.f=1;pi=i}busyP=0;if(wantP!=k)return sets()}else pi=i}
 if(!busyK&&KS[si].k!=wantK){const k=wantK,i=KS[si].k==null?si:1-si,o=KS[i];busyK=1;try{if(o.k!=k){up(11+i,await img('sky_'+k),false);o.k=k}si=i;dirty=1}catch{await new Promise(r=>setTimeout(r,1500))}busyK=0;if(wantK!=k)return sets()}}
/* the light of each hour: sky light, sun, its share from the front and from behind, shadows, haze, exposure */
const HL={day:{Am:[.34,.41,.55],Su:[1.55,1.36,1.06],ky:.60,rk:.74,ss:.80,fg:.32,ex:.94,La:[0,0,0],Wt:[.70,.84,1.02]},dawn:{Am:[.36,.32,.40],Su:[1.85,1.10,.60],ky:.18,rk:1.2,ss:.80,fg:.70,ex:.98,La:[0,0,0],Wt:[1,1,1]},evening:{Am:[.31,.25,.35],Su:[1.95,.92,.36],ky:.15,rk:1.3,ss:.82,fg:.64,ex:1.04,La:[0,0,0],Wt:[1,1,1]},night:{Am:[.066,.086,.145],Su:[.20,.245,.33],ky:.42,rk:.9,ss:.40,fg:.55,ex:1.15,La:[0,0,0],Wt:[1.25,1.25,1.25]},storm:{Am:[.20,.235,.26],Su:[.16,.18,.20],ky:.5,rk:.6,ss:.1,fg:.92,ex:1.1,La:[0,0,0],Wt:[1.15,1.15,1.15]},valley:{Am:[.13,.155,.19],Su:[.30,.34,.38],ky:.12,rk:1.1,ss:.2,fg:.95,ex:1.1,La:[0,0,0],Wt:[.95,.95,1]},heaven:{Am:[.46,.36,.33],Su:[1.7,1.12,.52],ky:.22,rk:1.1,ss:.35,fg:.55,ex:.92,La:[0,0,0],Wt:[.66,.52,.42]},dark:{Am:[.02,.025,.04],Su:[0,0,0],ky:0,rk:0,ss:0,fg:.3,ex:1,La:[0,0,0],Wt:[.10,.11,.16]},
 rday:{Am:[.30,.27,.25],Su:[1.7,1.35,.95],ky:.40,rk:.35,ss:.25,fg:0,ex:1.0,La:[.30,.15,.06],Wt:[1,1,1]},reve:{Am:[.17,.13,.13],Su:[1.6,.80,.34],ky:.30,rk:.4,ss:.25,fg:0,ex:1.05,La:[.62,.30,.10],Wt:[1,1,1]},rnight:{Am:[.085,.078,.095],Su:[.22,.30,.48],ky:.3,rk:.4,ss:.2,fg:0,ex:1.12,La:[.85,.38,.11],Wt:[1.2,1.2,1.2]}};
function where(z,g){const f=g.F,has=n=>f[n],x=z.x||{},far=Object.keys(f).filter(n=>FIG[n][0]==0);if(g.under>.6)return'';if(x.rp)return x.rp;
 if(g.room>.5)return g.gold>.3?'palace':z.pl=='prison'||x.mt=='#56524f'?'prison':'room';if(g.part>0||z.pl=='redsea'||x.part!==undefined)return'redsea';if(z.pl=='heaven'||has('glory')&&g.fog>.7)return'heaven';if(g.valley>.7)return'valley';
 if(g.ground<.3)return g.mtn>.12?'sea':'';const ct=far.find(n=>CITY.has(n));if(ct)return ct=='city'?'city':ct;if(has('crosses'))return'calvary';if(has('tomb')||has('tombdoor')||has('rollstone'))return'grave';if(has('cave'))return'cavern';if(has('temple'))return'temple';
 if(z.pl&&z.pl!='void'&&z.pl!='deep'){if(z.pl=='field'&&has('vine'))return'vineyard';return z.pl}
 if(has('tent'))return'camp';if(has('house'))return'village';if(has('vine'))return'vineyard';if(has('wheat'))return'field';if(g.ground<.94)return'river';if(g.ground<.97&&g.dry>.5)return'shore';if(g.dry>.5)return g.mtn>.9||g.valley>.2?'mount':'desert';return g.bloom>1.3?'garden':'meadow'}
function hour(z,g,pl){const m=z.m||'day',sd_=Math.abs(Math.round((g.seed||0)*13));if(g.room>.5){const k=g.stars>.5||m=='night'?'rnight':m=='evening'||m=='storm'?'reve':'rday';return[k,{rnight:'night',reve:'evening',rday:'day'}[k]]}
 if(m=='dark')return['dark','night'];if(m=='light'||pl=='heaven')return['heaven','heaven'];if(m=='valley'||g.valley>.7)return['valley','storm'];if(g.storm>.5||m=='storm')return['storm','storm'];if(m=='night'||g.stars>.8)return['night','night'];if(m=='evening')return['evening',sd_%2?'evening2':'evening'];if(m=='dawn')return['dawn','dawn'];if(g.rain>.4)return['storm','storm'];
 return['day',/desert|mount|camp/.test(pl)?sd_%3?'clear':'day':g.cloud>.62?'day2':['day','day2','clear'][sd_%3]]}
const ONE=[1,1,1],TN={mount:[.80,.64,.45],mount2:[.80,.63,.43],cavern:[1.1,.95,.8],shore:[.92,.82,.68]},SMK={camp:[-.27,-.022,.20,.004],camp2:[.24,-.004,-.16,.006],village:[-.20,.115,.235,.10],village2:[.19,.10,-.27,.12],city:[-.13,.13,.17,.12],jerusalem:[-.27,.13,.30,.12],jerusalem2:[.30,.13,-.30,.12],babylon:[-.3,.12,.33,.12],nineveh:[-.26,.13,.31,.13],rome:[.12,.13,-.26,.12]};let smk=new Float32Array(4),smo=0,smg=0;
const SX={dawn:.10,day:.13,day2:.13,clear:.13,evening:-.09,evening2:-.09,night:-.13,storm:.12,heaven:0};
function scene(z,snap){const p=goal.pl,sd_=Math.abs(Math.floor((goal.seed||0)*7.3)),q=p?(BL[p]?BL[p][sd_%BL[p].length]:p)+(sd_>>1&1&&!/temple|palace|redsea|heaven/.test(p)?'-':''):'',[h,k]=hour(z,goal,p);wantP=q;wantK=k;lg={...HL[h]};{const n=q.replace('-',''),a=SMK[n];smg=a&&!/storm|dark/.test(h)?1:0;if(a){const f=q.endsWith('-')?-1:1,g=wide?1.22:1;if(smk[0]!=a[0]*f*g)smo=0;smk.set([a[0]*f*g,a[1]*g,a[2]*f*g,a[3]*g])}if(!goal.room&&!goal.under&&goal.ground>.3&&/day|dawn|evening/.test(h)&&sd_%3!=1)goal.birds=1}if(goal.valley>.2&&goal.valley<=.7){lg.fg*=1.1}
 if(p=='prison'){lg.La=lg.La.map(v=>v*2.6+.05);lg.Am=lg.Am.map(v=>v*1.7);lg.Su=lg.Su.map(v=>v*1.8)}if(p=='cavern'){lg.Am=lg.Am.map(v=>v*(/night|storm/.test(h)?4.2:2.6));lg.fg*=.3}
 lg.sd=goal.sunX>=0?.85:.15;if(goal.glow<.25&&h=='day')lg.Su=lg.Su.map(v=>v*.5);if(snap||!lc)lc=structuredClone(lg);sets()}
'''+s[b:]
sub("function step(k){","function step(k){if(lg){for(const n in lg)if(Array.isArray(lg[n]))for(let i=0;i<3;i++)lc[n][i]+=(lg[n][i]-lc[n][i])*k;else lc[n]+=(lg[n]-lc[n])*k;const kk=k>.5?1:k*1.25;pm+=(pi-pm)*kk;smo+=((pi==pm||Math.abs(pi-pm)<.2?smg:0)-smo)*k*.7;sm+=(si-sm)*kk;if(Math.abs(pi-pm)<.004)pm=pi;if(Math.abs(si-sm)<.004)sm=si}")
sub(" for(const k of K)COL.has(k)?gl.uniform3fv(U[k],c[k])"," if(lc){for(const k in lc)Array.isArray(lc[k])?gl.uniform3fv(U[k],lc[k]):gl.uniform1f(U[k],lc[k]);for(const[k,v]of[['pm',pm],['sm',sm],['on0',PS[0].m],['on1',PS[1].m],['fx0',PS[0].f||1],['fx1',PS[1].f||1],['sx0',SX[KS[0].k]||0],['sx1',SX[KS[1].k]||0],['ps',wide?1.22:1.0],['smo',smo]])gl.uniform1f(U[k],v);gl.uniform4fv(U.smk,smk);gl.uniform3fv(U.tn0,TN[PS[0].n]||ONE);gl.uniform3fv(U.tn1,TN[PS[1].n]||ONE)}\n for(const k of K)COL.has(k)?gl.uniform3fv(U[k],c[k])")
sub("goal=flat(full(z));","goal=flat(full(z));const hv=z.pl=='heaven'||goal.F.glory;if(hv)for(const n in goal.F)if(CITY.has(n))goal.F[n][5]=1;for(const n in goal.F)if(!hv&&(CITY.has(n)||n=='temple')||z.pl&&(n=='house'||n=='tent'||n=='cave'))(goal.hid??={})[n]=goal.F[n];const pl_=where(z,goal);for(const n in goal.hid||{})delete goal.F[n];goal.pl=pl_;")
sub("cast();dirty=1;tune()};","cast();scene(z,snap);dirty=1;tune()};")
sub("get ready(){return Object.keys(goal.F).every(n=>LIVE[n]||pic[n]?.ok)}","get ready(){return Object.keys(goal.F).every(n=>LIVE[n]||pic[n]?.ok)&&PS[pi].k==wantP&&KS[si].k==wantK},place(z){const g=flat(full(z)),p=where(z,g),s=Math.abs(Math.floor((g.seed||0)*7.3));return[p?(BL[p]?BL[p][s%BL[p].length]:p):'',hour(z,g,p)[1]]},get where(){return[wantP,wantK,PS.map(q=>q.k),KS.map(q=>q.k)]}")
sub("soon(z){for(const n in z.s||{})","soon(z){try{warm(z)}catch{}for(const n in z.s||{})")
sub("function scene(z,snap)","const seenP={};function warm(z){const g=flat(full(z)),p=where(z,g);if(!p)return;const sd_=Math.abs(Math.floor((g.seed||0)*7.3)),n=BL[p]?BL[p][sd_%BL[p].length]:p,k='sky_'+hour(z,g,p)[1];for(const u of[n,k])if(!seenP[u]){seenP[u]=1;const i=new Image();i.fetchPriority='low';i.src='pl/'+u+'.webp'}}\nfunction scene(z,snap)")
# ---- acted scenes: sheets of large frames, two on the card at once, blended from frame to frame
sub("const NAMES=Object.keys(FIG)","const ACT=typeof HDS=='undefined'?{}:HDS;for(const n in ACT)FIG[n]=ACT[n][4]?[GND,22,0,-.50,.80]:[GND,21,0,-.155,.40];for(const n of['fire2','fire3','fire4','fire5'])FIG[n]=[GND,7,0,.2,.05];const NAMES=Object.keys(FIG)")
sub("LIVE={pebble:1,whirl:1,fire:1,","LIVE={pebble:1,whirl:1,fire:1,fire2:1,fire3:1,fire4:1,fire5:1,")
sub("uniform vec4 smk;","uniform vec4 smk;uniform sampler2D H0,H1;uniform vec4 HA[2];uniform vec4 HB[2];uniform float dof;")
sub("vec4 spr(int i,vec2 p){",'''vec4 hc(int b,float f,vec2 e,float l){float c=HA[b].x;vec2 u=vec2((mod(f+.01,c)+e.x)/c,(floor((f+.01)/c)+e.y)*.4);return b==0?textureLod(H0,u,l):textureLod(H1,u,l);}
vec3 hl(int b,float f,vec2 e,float l){vec2 u=vec2((f+e.x)/(2.*HA[b].x),.8+.2*e.y);return b==0?textureLod(H0,u,l).rgb:textureLod(H1,u,l).rgb;}
/* an acted scene: people who face each other, frame melting into frame */
vec4 hd(int i,vec2 q,vec4 s,vec2 p){q.x*=AF[i].z;vec4 B=AR[i];bool cl=KD[i]==22;if(q.x<B.x||q.x>B.z||q.y>B.w||(!cl&&q.y<B.y))return vec4(0);int b=AF[i].x<-2.5?1:0;vec4 h=HA[b];
 vec2 e=vec2((q.x-B.x)/(B.z-B.x),(B.w-q.y)/(B.w-B.y));float under_=max(0.,e.y-.985)*step(.5,cl?1.:0.);e.y=min(e.y,.985-min(.035,under_*.5));float l=max(0.,log2(HB[b].x*px/s.z/(B.w-B.y))-.30)+min(4.2,under_*34.);
 vec4 t=hc(b,h.y,e,l);if(h.w>.01)t=mix(t,hc(b,h.z,e,l),h.w);t*=smoothstep(.001,.013,e.y)*smoothstep(0.,.012,e.x)*smoothstep(1.,.988,e.x);if(t.a<.012)return vec4(0);float l2=max(0.,l-1.);vec3 k=hl(b,h.y,e,l2);if(h.w>.01)k=mix(k,hl(b,h.z,e,l2),h.w);vec3 k3=li(k);if(AF[i].z<0.)k3.rg=k3.gr;
 float ao=cl?1.:mix(.62,1.,smoothstep(0.,.10,q.y));vec3 C=li(t.rgb/max(t.a,.004)),LL=max(Am*mix(cl?1.2:1.12,cl?2.5:1.95,room),vec3(.235,.228,.245))*ao+Su*(mix(k3.r,k3.g,sd)*max(ky*1.25,.62)+k3.b*rk*1.15)+La*(k3.r+k3.g)*.85+max(M[i].y,0.)*.5;
 for(int j=0;j<3;j++)if(LT[j].w>.01){vec2 v=LT[j].xy-p;float d=length(v*vec2(1.,.8));LL+=LC[j]*LC[j]*LT[j].w*exp(-d*5.)*1.5*(.12+mix(k3.r,k3.g,smoothstep(-.06,.06,v.x))+k3.b*.5);}
 float gw=smoothstep(.93,.99,t.r/t.a)*smoothstep(.80,.90,t.g/t.a)*smoothstep(.93,.6,t.b/t.a)*HB[b].y;vec3 col=mix(tm(C*LL),vec3(1.15,.92,.55),gw);
 if(!cl){float g=B.y>.02?.07:.022*(1.-room*.6);float f=smoothstep(0.,g,q.y-B.y-(B.y>.02?0.:.012*(.5+.5*sin(q.x*140.)*sin(q.x*47.+1.))*(1.-room)));t.a*=f;}if(cl){col*=mix(.55,1.,smoothstep(-.30,.05,q.y-B.y));t.a*=smoothstep(0.,.02,e.x)*smoothstep(1.,.98,e.x);}
 return vec4(max(col,0.)*t.a,t.a)*s.w;}
vec4 spr(int i,vec2 p){''')
sub("q=mat2(c,-n,n,c)*q;if(KD[i]==18)q.y+=.5;","q=mat2(c,-n,n,c)*q;if(KD[i]==18)q.y+=.5;if(KD[i]>20)return AF[i].x<-1.5?hd(i,q,s,p):vec4(0);")
sub("||KD[i]>18)return 0.;vec2 e=","||(KD[i]>18&&KD[i]!=21))return 0.;vec2 e=")
sub("vec2 b=e/vec2(s.z*.30,","vec2 b=e/vec2(s.z*(KD[i]==21?(AR[i].z-AR[i].x)*.46:.30),")
sub(" if(an){qx*=AF[i].z;if(qx<AR[i].x"," if(KD[i]==21){if(AF[i].x>-1.5)return 0.;qx*=AF[i].z;if(qx<AR[i].x||qx>AR[i].z||h<AR[i].y||h>AR[i].w)return 0.;int b_=AF[i].x<-2.5?1:0;a=hc(b_,HA[b_].y,vec2(qx-AR[i].x,AR[i].w-h)/(AR[i].zw-AR[i].xy),3.+h*3.).a;}\n else if(an){qx*=AF[i].z;if(qx<AR[i].x")
sub("vec4 G=land_(p,0.,","vec4 G=land_(p,dof*2.6,")
sub("['C0','L0','D0','C1','L1','D1','K0','K1'].forEach((k,i)=>{","HK.forEach(h=>h.n=null);['C0','L0','D0','C1','L1','D1','K0','K1','H0','H1'].forEach((k,i)=>{")
sub("function fill(s){","""/* two acted scenes fit on the card; a third takes the place of the one no longer wanted */
const HK=[{n:null},{n:null}];let dofc=0;
function fillA(s){const im=pic[s.n].i;let b=HK.findIndex(h=>h.n==s.n);if(b<0){b=HK.findIndex(h=>!h.n);if(b<0)b=HK.findIndex(h=>!slots.some(o=>o.n==h.n&&o.v));if(b<0)b=HK.findIndex(h=>!goal.F[h.n]);if(b<0)return;const old=HK[b].n;if(old)for(const o of slots)if(o.n==old){o.n=null;o.v=null}
  const mx=Math.min(4096,gl.getParameter(gl.MAX_TEXTURE_SIZE)),k=Math.min(1,mx/im.width,mx/im.height,Math.max(.5,cv.height/1250));let q=im;if(k<.97){q=document.createElement('canvas');q.width=im.width*k|0;q.height=im.height*k|0;const c=q.getContext('2d');c.imageSmoothingQuality='high';c.drawImage(im,0,0,q.width,q.height)}
  gl.activeTexture(gl.TEXTURE13+b);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,q);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.generateMipmap(gl.TEXTURE_2D);HK[b].n=s.n;HK[b].ch=ACT[s.n][9]*k}
 s.on=1;s.at=null;dirty=1;const H_=Object.keys(pic).filter(n=>ACT[n]);if(H_.length>4)for(const n of H_)if(n!=s.n&&!goal.F[n]&&!HK.some(h=>h.n==n)&&pic[n].ok){delete pic[n];break}}
function poseA(s,n,did,fl){const h=ACT[n],b=HK.findIndex(k=>k.n==n);if(b<0||!s.on)return;const[N,C,way,fps_]=h;s.at??=T;const t=T-s.at-.25;let p,lp=0;
 if(did.clip){const[u0,u1]=/-/.test(did.clip)?did.clip.split('-').map(Number):[0,1];p=(u0+(u1-u0)*did.u)*(N-1);if(did.u>=1&&!calm.matches&&u1>0)p=Math.max(0,p-.4*(.5-.5*Math.cos(T*1.3)))}else if(calm.matches)p=way=='O'?N-1:0;else if(way=='L'){p=((t*fps_)%N+N)%N;lp=1}else if(way=='P'){const u=(((t*fps_/(N-1))%2)+2)%2;p=(u<1?u:2-u)*(N-1)}else{const e=(N-1)/fps_;p=t<e?Math.max(0,t)*fps_:N-1-.45*(.5-.5*Math.cos((t-e)*1.3))}
 const a=Math.min(N-1,Math.floor(p)),c=lp?(a+1)%N:Math.min(N-1,a+1),f=p-a,e_=way=='P'?.15:.34,m=Math.min(1,Math.max(0,(f-e_)/(1-2*e_)));HU.set([C,a,c,m*m*(3-2*m)],b*4);HV.set([HK[b].ch,n=='wallhand'?1:0,0,0],b*4);AF_.set([-2-b,0,fl,0],s.i*4);AR_.set(h.slice(5,9),s.i*4);moving=1}
const HU=new Float32Array(8),HV=new Float32Array(8);let AF_,AR_;
function fill(s){if(ACT[s.n])return fillA(s);""")
sub("i.src='art/'+(ALIAS[n]||n)+'.webp'}","pkSrc(i,n)}")
sub("function want(n){","const PKC={};function pkGet(k){return PKC[k]||(PKC[k]=fetch('art/pk'+k+'.bin').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}))}function pkSrc(i,n){const a=ACT[n];if(!a||a[10]==null){i.src='art/'+(a?'h_'+n:ALIAS[n]||n)+'.webp';return}const pk=a[10],o=a[11],l=a[12];pkGet(pk).then(b=>{i.src=URL.createObjectURL(new Blob([b.slice(o,o+l)],{type:'image/webp'}))}).catch(()=>{i.src='art/h_'+n+'.webp'})}function want(n){")
sub("AF.set([-1,0,1,0],s.i*4);","AF.set([-1,0,1,0],s.i*4);if(ACT[n]){AF_=AF;AR_=AR;poseA(s,n,did,goal.face[n]||1)}")
sub("gl.uniform4fv(U.AF,AF);","gl.uniform4fv(U.AF,AF);gl.uniform4fv(U.HA,HU);gl.uniform4fv(U.HB,HV);{let d=0;for(const n in goal.F)if(ACT[n]?.[4])d=1;dofc+=(d-dofc)*(calm.matches||fixed?1:.12);gl.uniform1f(U.dof,dofc)}")
sub("c=mix(c,deep,dn);","c=mix(c,deep,dn);c*=mix(1.,.08+.92*smoothstep(.06,.47,sp.y),dof*.94);")
sub("const L={fire:[0,.38,.30,.72,1,.46,.14],","const L={fire2:[0,.4,.3,.25,1,.5,.16],supper:[-.12,.42,.10,.6,1,.62,.26],breadbreak:[-.3,.5,.2,.5,1,.62,.26],cupraise:[.3,.5,.2,.5,1,.62,.26],isiti:[.0,.45,.2,.45,1,.62,.26],wallhand:[0,.26,.35,.9,1,.78,.38],belfeast:[.0,.42,.2,.4,1,.68,.30],fire:[0,.38,.30,.72,1,.46,.14],")
# ---- a second way to draw, for browsers with no graphics card to use
sub("function draw(){gl.viewport",open('/home/claude/rv/flat.js').read()+"function draw(){if(fl2)return draw2();gl.viewport")
sub("function fill(s){if(ACT[s.n])","function fill(s){if(fl2){s.on=1;s.at=null;dirty=1;return}if(ACT[s.n])")
sub("async function sets(){if(!pr||!goal)return;","async function sets(){if(fl2||!pr||!goal)return;")
sub("function bank(n,c){","function bank(n,c){if(fl2)return null;")
sub("const start=()=>{if(!gl)return false;setup();size();","const start=()=>{if(!gl){try{goFlat()}catch{return false}size()}else{setup();size();if(!gl.isContextLost()&&!gl.getProgramParameter(pr,gl.LINK_STATUS))goFlat()}")
sub("cv.addEventListener('webglcontextlost',e=>e.preventDefault());cv.addEventListener('webglcontextrestored',()=>{setup();size()});","cv.addEventListener('webglcontextlost',e=>{e.preventDefault();goFlat()});cv.addEventListener('webglcontextrestored',()=>{unFlat();setup();size()});")
sub("&&PS[pi].k==wantP&&KS[si].k==wantK}","&&(fl2?(!wantP||!!g2(wantP.replace(/-$/,'')))&&(!wantK||!!g2('sky_'+wantK)):PS[pi].k==wantP&&KS[si].k==wantK)},get flat(){return!!fl2},flatten(){goFlat()}")
open('/home/claude/rv/app/engine.js','w').write(s)
d=open('/home/claude/bible/direct.js').read()
def dsub(a,b):
    global d
    if a not in d:raise SystemExit('direct missing '+a[:60])
    d=d.replace(a,b,1)
dsub("return{m,x:{...x,...extra},s}}","return{m,pl:place,x:{...x,...extra},s}}")
dsub("if(pl=='stable'){pl='room';","if(pl=='redsea_')0;if(pl=='stable'){pl='room';")
dsub("{pl='field';cast.push('vine')}","{pl='field';y.rp='vineyard';cast.push('vine')}")
dsub("pl='desert';far0=null;Object.assign(y,{part","pl='desert';far0=null;Object.assign(y,{rp:'redsea',part")
open('/home/claude/rv/app/direct.js','w').write(d);print('ok',len(s))

e=open('/home/claude/rv/app/engine.js').read();assert e.count("p.ok=true;p.i=i;")==1
e=e.replace("p.ok=true;p.i=i;","p.ok=true;p.i=ACT[n]?.[13]?coarse(i,ACT[n]):i;")+"""
/* the smooth sheets hold more pictures than this drawing needs: it takes a few of them */
function coarse(im,h){const f=h[13],cw=im.width/f.c,ch=h[9],N=h[0],C=h[1],c=document.createElement('canvas');c.width=cw*C;c.height=ch*2+(ch>>1);const x=c.getContext('2d');x.fillRect(0,ch*2,c.width,ch);for(let i=0;i<N;i++){const j=h[2]=='L'?Math.floor(i*f.n/N):Math.round(i*(f.n-1)/(N-1));x.drawImage(im,j%f.c*cw,(j/f.c|0)*ch,cw,ch,i%C*cw,(i/C|0)*ch,cw,ch);if(f.b){x.fillStyle='rgb(150,90,70)';x.fillRect(i*cw/2,ch*2,cw/2,ch>>1)}else x.drawImage(im,j%(2*f.c)*cw/2,f.r*ch+(j/(2*f.c)|0)*(ch>>1),cw/2,ch>>1,i*cw/2,ch*2,cw/2,ch>>1)}return c}
""";open('/home/claude/rv/app/engine.js','w').write(e)
