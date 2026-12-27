import re
s=open('src.html').read()
def r(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)
i=s.index("float ed=.5*R.x/R.y;vec2 q=(p-vec2(ed"); j=s.index("  vec4 b2=blades(",i); s=s[:i]+"\n"+s[j:]
r("float a=t<0.?0.:smoothstep(w+.05,w-.05,abs(u));","float a=t<0.||t>1.?0.:smoothstep(w+.05,w-.05,abs(u))*smoothstep(1.,.93,t);")
r("smoothstep(.12,.55,ry)*exp(-dl*2.6)*smoothstep(.02,.12,dl)*.40","smoothstep(.05,.75,ry)*exp(-dl*3.)*smoothstep(.03,.2,dl)*.24")
r("sunC*(.12+min(glow,1.1)*.85)*df*1.05)","mix(sunC,vec3(dot(sunC,vec3(.34))),.35)*(.12+min(glow,1.1)*.72)*df)")
r("den=n+b*.62-.36-abs(y-.20)*1.25-.52+cloud*.36","den=n+b*.75-.36-abs(y-.27)*.95-.44+cloud*.40")
r("float n=fb(q*1.15+w*.9),n2=fb(","float n=fd(q*1.15+w*.9),n2=fd(")
r("smoothstep(0.,.12,y+.03)*min(1.,cloud*3.);","smoothstep(0.,.12,y+.03)*min(1.,cloud*3.)*mix(.55,1.,storm);")
r("const coast={mtn:.6,ground:.9,","const coast={mtn:.6,ground:1,")
open('src.html','w').write(s)
