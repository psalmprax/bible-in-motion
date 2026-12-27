s=open('src.html').read()
def r(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)
r("hover,path,bloom;","hover,path,bloom,seed,cam;")
r("float px;","""float fd(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.7;a*=.54;}return s/1.06;}
float px;
/* one row of separate tapering blades; rgb = colour, a = cover */
vec4 blades(vec2 p,float base,float tall,float den,float soft,float sd){vec4 o=vec4(0);
 for(int k=0;k<3;k++){float f=float(k),x=p.x*den*(1.+f*.23)+f*7.3+sd,i=floor(x),h=h1(vec2(i,f+sd)),g=tall*(.45+.55*h),b=base-f*tall*.16;
  float t=(p.y-b)/g;if(t>1.)continue;float u=max(t,0.);
  float ln=((h1(vec2(i,f+9.))-.5)*.7+.16*sin(T*1.2+p.x*5.+h*3.))*u*u;float w=.30*(1.-u*u);
  float d=abs(fract(x)-.5-ln);float a=t<0.?1.:smoothstep(w+soft,w-soft*.4-.02,d);
  vec3 c=land*(.30+.75*u+.35*h)*(amb*.6+.3)+sunC*glow*u*u*.42*(.4+h);o=mix(o,vec4(c,1),a);}
 return o;}""")
# sprites: parallax, movement, rounded light
r("vec2 q=(p-vec2(cx+s.x,s.y))/s.z;","vec2 q=(p-vec2(cx+s.x-cam,s.y))/s.z;")
r("if(abs(q.x)>.49||q.y<.01||q.y>.99)return vec4(0);","""if(abs(q.x)>.49||q.y<.01||q.y>.99)return vec4(0);
 if(i==0)q.x+=(sin(T*1.1+q.y*5.)*.008+sin(T*2.3+q.x*22.+q.y*17.)*.0035)*smoothstep(.32,.8,q.y);
 else if(i==2)q.x+=sin(T*1.5+q.y*9.+q.x*5.)*.010*smoothstep(.55,.05,q.y)*step(q.x,.17);
 else if(i==3){float k=smoothstep(.36,.5,q.y)*smoothstep(.98,.85,q.y);q.x+=k*(.010+.012*storm)*sin(T*(1.5+storm*2.)+q.y*7.+q.x*6.);}
 else if(i==4)q.y+=sin(T*1.7-q.x*5.)*.055*smoothstep(-.15,.5,q.x);
 else if(i==1)q.y*=1.-.012*sin(T*1.4+floor(q.x*5.)*2.)*smoothstep(.1,.35,q.y);
 else if(i==8)q.x+=sin(T*1.1+q.y*6.)*.022*abs(q.y-.5)*2.;
 else if(i==9)q.x+=sin(T*1.3+q.x*30.)*.010*smoothstep(.45,.0,abs(q.y-.38))*step(q.y,.42);""")
r(""" vec3 col=t.rgb*(amb+M[i].y)+sunC*r*glow*.75;""",""" vec2 e=vec2(.050,0);vec2 gr=vec2(textureLod(A,uv+e.xy*k,3.6).a-textureLod(A,uv-e.xy*k,3.6).a,textureLod(A,uv-e.yx*k,3.6).a-textureLod(A,uv+e.yx*k,3.6).a);
 float lm=dot(t.rgb/t.a,vec3(.33));gr+=.9*vec2(dot(textureLod(A,uv-e.xy*k*.12,l+1.).rgb-textureLod(A,uv+e.xy*k*.12,l+1.).rgb,vec3(.33)),0.);
 vec3 nn=normalize(vec3(-gr*1.25,.62)),L=normalize(vec3(sunX-s.x,max(hz+sunY-s.y-s.z*.5,.06),.17));float df=clamp(dot(nn,L),0.,1.);
 float ao=(i==3||i==4||i==8)?1.:mix(.55,1.,smoothstep(0.,.20,q.y));
 vec3 col=t.rgb*(amb*(.50+.20*nn.y)*ao+M[i].y+sunC*(.12+min(glow,1.1)*.85)*df*1.05)+sunC*r*glow*.70;""")
# sky: towering lit clouds + light shafts
r(" if(mtn>.003||valley>.003)for(","""if(cloud>.05&&storm<.7){vec2 q=vec2(p.x*2.7+cam*.2+T*.006+seed,y*4.6);float b=ns(vec2(q.x*.9,seed+2.))*.5+ns(vec2(q.x*2.1,5.))*.22;
  float n=fd(q+vec2(0,-T*.004)),den=n+b*.62-.36-abs(y-.20)*1.25-.52+cloud*.36;float a=smoothstep(0.,.085,den)*smoothstep(.0,.10,y);
  if(a>0.){vec2 ld=normalize(s-p+vec2(0,.12))*.13;float n2=fd(q+ld*vec2(1.,1.5)),n3=fd(q+ld*2.2);float li=clamp(.50+(n-n2)*2.6+(n-n3)*1.3+y*.5-den*.5,0.,1.);
   vec3 k=mix(skyT*.45+skyH*.38,min(skyH*.52+sunC*(.22+.50*min(glow,1.2)),1.25),li);k+=sunC*glow*(1.-smoothstep(0.,.13,den))*exp(-d*3.)*.55;c=mix(c,k,a*.92*(1.-storm));}}
 if(mtn>.003||valley>.003)for(""")
# mountains: parallax, own skyline per book, sharper rock
r("  float r=fb(vec2(p.x*(2.6+f*1.5)+f*17.3+4.,f*5.))","  vec2 P=p;p.x+=cam*(.10+f*.17)+seed;\n  float r=fb(vec2(p.x*(2.6+f*1.5)+f*17.3+4.,f*5.))")
r("pow(abs(p.x-cx-.015*f)","pow(abs(P.x-cx-.015*f)")
r("t=1.-abs(fb(e)*2.-1.),t2=1.-abs(fb(e+vec2(.30*sg,-.16))*2.-1.);","t=1.-abs(fd(e)*2.-1.),t2=1.-abs(fd(e+vec2(.22*sg,-.13))*2.-1.);")
r("float l=clamp(.46+(t-t2)*2.1","float l=clamp(.44+(t-t2)*3.1")
r("c=mix(c,m,a);}}\n","c=mix(c,m,a);}p=P;}\n"+""" float wd=min(1.,bloom*2.)*ground*(1.-valley);
 if(wd>.05&&p.y<hz+.07)for(int k=0;k<2;k++){float f=float(k),x=(p.x+cam*(.55+f*.1)+seed)*(46.-f*13.)+f*5.,i=floor(x),h=h1(vec2(i,f+3.)),u=fract(x)-.5;
  float sl=step(.62,h),g=wd*(.012+.026*h+.016*sl)*(.55+.9*ns(vec2(x*.16,f+8.)))*(1.+f*.3);float t=(p.y-hz)/g;
  float w=sl>.5?.20*sqrt(max(0.,1.-t))*min(1.,t*5.+.4):.52*sqrt(max(0.,1.-t*t));float a=t<0.?0.:smoothstep(w+.05,w-.05,abs(u));
  a=max(a,smoothstep(px,-px,p.y-hz-wd*(.006+.006*ns(vec2(x*1.7,f)))));
  vec3 k2=land*(.30+.22*f)*(amb*.7+.1)+sunC*glow*.20*smoothstep(-.2,.3,u*sign(sunX+.001))*t;k2=mix(k2,skyH*.8+sunC*glow*.12,.42-f*.2+fog*.15);c=mix(c,k2,a);}
 {vec2 dv=p-s;float dl=length(dv)+.001;vec2 dn=dv/dl;float ry=ns(dn*5.5+vec2(T*.03,3.))*ns(dn*13.-T*.04+20.);c+=sunC*glow*glow*(1.-storm*.6)*smoothstep(.12,.55,ry)*exp(-dl*2.6)*smoothstep(.02,.12,dl)*.40;}
""")
# storm shaft of light keeps; ground parallax + shadows + front grass
r("vec2(p.x*9.+2.,d*34.)","vec2((p.x+cam)*9.+2.,d*34.)");r("vec2(p.x*190.+d*30.,d*46.)","vec2((p.x+cam)*190.+d*30.,d*46.)")
r("float pc=cx+.05*","float pc=cx-cam+.05*")
r("vec2(p.x*z*4.6,z*7.)","vec2((p.x+cam)*z*4.6,z*7.)")
r("(p-vec2(cx+q.x-sign(sunX+.001)*q.z*.12,q.y+.004))/vec2(q.z*.42,q.z*.055);g*=1.-.5*q.w*exp(-dot(e,e)*1.6);","(p-vec2(cx-cam+q.x,q.y+.004));float sn=q.x-sunX;e.x-=clamp(sn*3.,-1.,1.)*max(0.,-e.y)*2.6;e/=vec2(q.z*.34,e.y>0.?q.z*.03:q.z*.17);g*=1.-.62*q.w*exp(-dot(e,e)*1.3);")
r(" float lamp=max("," if(ground>.3&&bloom+valley>.05){float y0=hz-.128;if(p.y<y0+.035){vec4 k=blades(p+vec2(cam*1.4,0),y0+.006*sin(p.x*9.),.034*ground,95.,.10,2.);c=mix(c,k.rgb*.9,k.a*smoothstep(y0-.10,y0-.02,p.y)*(1.-.9*path*smoothstep(.09,.03,abs(p.x-cx+cam-.06))));}}\n float lamp=max(")
r("vec2(cx+S[6].x,","vec2(cx-cam+S[6].x,");r("vec2(cx+S[2].x+S[2].z*.21","vec2(cx-cam+S[2].x+S[2].z*.21")
# out-of-focus foreground for depth
r(" float vx=p.x/(.5*R.x/R.y);",""" float vx=p.x/(.5*R.x/R.y),fr=ground*min(1.,bloom*1.6)*(1.-under);
 if(fr>.02){float ed=.5*R.x/R.y;vec2 q=(p-vec2(ed+.03-cam*2.,.47))/.80;q.x+=.010*sin(T*.7+q.y*4.);
  if(abs(q.x)<.49&&q.y>.3&&q.y<.98){vec4 k=textureLod(A,vec2((q.x+.5)*.25,(1.-q.y)/3.),3.2);c=mix(c,k.rgb/max(k.a,.01)*(amb*.20+sunC*glow*.10),smoothstep(.15,.85,k.a)*.90*fr);}
  vec4 b2=blades(p+vec2(cam*3.,0),.02,.20,wide>.5?15.:19.,.20,5.);c=mix(c,b2.rgb*.42,b2.a*fr*(1.-scr*(1.-wide)));}""")
# JS
r("path:0,bloom:0,s:{}","path:0,bloom:0,seed:0,s:{}")
r("['flash',fl]]","['flash',fl],['cam',calm.matches?0:.014*Math.sin(T*.16)+(px_+=(mx_-px_)*.05)]]")
r("let cur,goal,","let mx_=0,px_=0;addEventListener('pointermove',e=>{mx_=(e.clientX/innerWidth-.5)*.045},{passive:true});\nlet cur,goal,")
r("goal=flat(SC[book][v]);","goal=flat(SC[book][v]);goal.seed=SEED[book];if(cur)cur.seed=goal.seed;")
r("const calm=","const SEED={'psalm-23':0,'genesis-1':2.35,'jonah-1':5.6};\nconst calm=")
r("goal=flat(SC[st[0]][st[1]]||SC[st[0]][0]);cur","goal=flat(SC[st[0]][st[1]]||SC[st[0]][0]);goal.seed=SEED[st[0]];cur")
# hook for tests only
r("\n}\n</script></body>","\n/*T*/self.__t={go,open_,shot(b,i){if(b!=book)open_(b);go(i,'now');step(1);draw()},get err(){return gl.getError()},AT};\n}\n</script></body>")
open('src.html','w').write(s)
