s=open('src.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("c[3]*=1-k*1.6","c[3]*=Math.max(0,1-k*1.6)")
r("float n=ns(q)*.6+ns(q*2.3+T*.4)*.4;","float n=mix(.5,ns(q)*.6+ns(q*2.3+T*.4)*.4,smoothstep(0.,.035,d));")
r("float gl=pow(ns(q*vec2(2.6,1.4)+T*.25),5.);","float gl=mix(.10,pow(ns(q*vec2(2.2,1.2)+T*.25),4.),smoothstep(.002,.03,d));")
r("float n=fb(vec2(p.x*z*2.6,z*3.)),bl=ns(vec2(p.x*210./(1.+d*7.),d*34./(1.+d*4.)));","float n=fb(vec2(p.x*9.+2.,d*34.)),bl=ns(vec2(p.x*190.+d*30.,d*46.))*.6+ns(vec2(p.x*90.-d*20.,d*30.))*.4;")
# mountains
r("float H=hz+mtn*(.42-f*.10)*(r*.95+r2*.16-.18)+valley*(","float r3=ns(vec2(p.x*(31.+f*9.),f+5.))*.6+ns(vec2(p.x*(83.+f*20.),f))*.4;float H=hz+mtn*(.42-f*.10)*(r*.95+r2*.16-.18+(r3-.5)*(.07+.02*f))+valley*(")
r("*(.7+r*.6)-.004;","*(.45+r*.85+r3*.25)-.004;")
r("""   float t=fb(vec2(p.x*(8.+f*3.)-p.y*7.*sign(sunX+.001),p.y*15.+f*4.)),t2=fb(vec2((p.x+.012*sign(sunX+.001))*(8.+f*3.)-p.y*7.*sign(sunX+.001),p.y*15.+f*4.));
   float l=clamp(.5+(t-t2)*5.,0.,1.);float hzy=clamp(.80-f*.29""","""   float sg=sunX<0.?-1.:1.;vec2 e=vec2(p.x*(11.+f*4.)+(ns(p*9.+f)-.5)*1.6,(p.y-H)*9.+f*4.);
   float t=1.-abs(fb(e)*2.-1.),t2=1.-abs(fb(e+vec2(.30*sg,-.16))*2.-1.);
   float l=clamp(.46+(t-t2)*2.1+(r-fb(vec2((p.x+.03*sg)*(2.6+f*1.5)+f*17.3+4.,f*5.)))*2.4,0.,1.);float hzy=clamp(.60-f*.20""")
r("m=mix(m,vec3(.95,.93,.96)*(amb*.7+.25*l),(1.-min(f,1.))*smoothstep(.15,.24,p.y-hz+(t-.5)*.1)*(1.-valley));","m=mix(m,vec3(.93,.93,.98)*(amb*.42+.12)+sunC*glow*l*.42,(1.-min(f,1.))*smoothstep(.13,.21,p.y-hz+(t-.6)*.16)*(1.-valley));")
# clouds
r("vec2((p.x-cx)*pz*1.25,pz*2.1)","vec2((p.x-cx)*pz*1.7,pz*1.35)")
# rain
r("vec2 q=vec2(p.x*(70.+f*50.)+p.y*(17.+f*9.),p.y*(2.6-f*.6)+T*(5.+f));a+=pow(ns(q),7.)*(.55-f*.2);","vec2 q=vec2(p.x*(150.+f*90.)+p.y*(32.+f*17.),p.y*(5.-f*1.4)+T*(9.+f*2.));a+=pow(ns(q),8.)*(.42-f*.14);")
# falling man: seen from behind, full hair
r("C(-6,-268,24,'#8a5c42',28);P('M-30 -268C-34 -310 24 -312 20 -266C36 -290 30 -330 6 -334C-34 -340 -50 -300 -30 -268Z','#241712');","C(-4,-244,11,'#8a5c42',20);C(-5,-280,26,'#241712',32);P('M-30 -290C-44 -320 -20 -344 4 -336C34 -340 40 -300 20 -276Z','#33211a');")
open('src.html','w').write(s)
