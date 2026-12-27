import sys
N=sys.argv[1];S=open('ppl2.py').read()
S=S.replace("1 if len(sys.argv)<3 else int(sys.argv[2])","1").replace("'/home/claude/b3d/%s.blend'%which","'/home/claude/b3d/%s.blend'%N").replace("render(which+'.png',40)","render(N+'.png',40)")
def r(a,b):
    global S
    assert a in S,a[:60];S=S.replace(a,b,1)
giant=N.startswith('gol');base='soldier' if giant else 'teacher';r("which=sys.argv[1]","which=%r"%base)
i=S.index("if which=='teacher':rot(");j=S.index("\n",i);T=S[i:j];i2=S.index("if which=='soldier':down(");j2=S.index("\n",i2);G=S[i2:j2]
legs=lambda a,b,c=10,d=10:"rot(r,'upperleg01.L','X',%d);rot(r,'lowerleg01.L','X',%d);rot(r,'upperleg01.R','X',%d);rot(r,'lowerleg01.R','X',%d);"%(a,c,b,d)
P={'dav1':"down('R',30,-6);bend('R',-18);grip(r,'R',1);down('L',34,-20);bend('L',-50,16);"+legs(9,-9)+"yaw=128",
 'dav2':"rot(r,'upperarm01.R','Y',104);rot(r,'upperarm01.R','X',-14);bend('R',-38);grip(r,'R',1);rot(r,'upperarm01.L','Y',-14);rot(r,'upperarm01.L','X',-62);bend('L',-12);rot(r,'spine03','Z',10);"+legs(-20,18,8,16)+"yaw=118",
 'dav3':"rot(r,'upperarm01.R','Y',20);rot(r,'upperarm01.R','X',-92);bend('R',-6);down('L',26,34);bend('L',-22);rot(r,'spine03','X',16);rot(r,'spine01','X',10);"+legs(28,-34,14,40)+"yaw=112",
 'dav4':"rot(r,'upperarm01.R','Y',92);rot(r,'upperarm01.R','X',-34);bend('R',-46);grip(r,'R',1);down('L',30,-24);bend('L',-46,14);"+legs(-26,16,30,10)+"yaw=140",
 'gol1':"down('R',14,-38);bend('R',-48);grip(r,'R',1);down('L',22,-26);bend('L',-66,16);"+"rot(r,'upperleg01.L','Y',9);rot(r,'upperleg01.R','Y',-9);yaw=-42",
 'gol2':"rot(r,'upperarm01.R','Y',58);rot(r,'upperarm01.R','X',-52);bend('R',-108);rot(r,'upperarm01.L','Y',-34);rot(r,'upperarm01.L','X',16);bend('L',-26);rot(r,'spine03','X',-14);rot(r,'spine01','X',-10);rot(r,'neck01','X',-16);rot(r,'upperleg01.L','Y',12);rot(r,'upperleg01.R','Y',-10);rot(r,'lowerleg01.R','X',26);yaw=-42"}[N]
if giant:
    S=S.replace(G,"if which=='soldier':"+P);r("'soldier':(.30,.035,.022)","'soldier':(.20,.10,.05)")
    if N=='gol2':
        r("X+=[rod(0,2.18,.013,wood)];V,F=tube([Vector((h.x+.012,h.y-.02,z)) for z in(2.16,2.20,2.27,2.40)],[.012,.030,.024,.002],8);X+=[obj('tip',V,F,st)]","pass")
    S=S.replace("C('cr',(.42,.03,.02))","C('cr',(.10,.09,.09))")
    # greaves and a beard
    r("finish(g,1,.006)\nturn(X,yaw)","""for q in 'LR':
    a=bone(r,'lowerleg01.'+q,.05);b_=bone(r,'foot.'+q,.0);V,F=tube([a+(b_-a)*t for t in(.08,.35,.7,.96)],[.068,.074,.060,.052],20);X+=[obj('gr',V,F,br)]
fb=bone(r,'head',.35);X+=[ell('beard',fb+Vector((0,-.088,-.055)),(.058,.045,.085),dark)]
finish(g,1,.006)\nturn(X,yaw)""")
    H_="camera(0,1.18,2.55)"
else:
    S=S.replace(T,"if which=='teacher':"+P);r("'teacher':dict(length=.14,flare=.13,sleeve=.84)","'teacher':dict(length=.46,flare=.16,sleeve=.55)");r("'teacher':(.70,.61,.46)","'teacher':(.66,.50,.28)")
    r("if which in('teacher','kneel'):","if which=='teacher':X+=[hair(o,r,mat('hr',(.05,.022,.01),.8),.026,.02,-.05)]\nif which=='kneel':")
    lea_="[ell('pouch',bone(r,'upperleg01.L',.1)+Vector((.13,-.02,.02)),(.07,.06,.085),lea)]"
    r("finish(g,1,.006)\nturn(X,yaw)","X+=%s\n%s\nfinish(g,1,.006)\nturn(X,yaw)"%(lea_,{'dav1':"V,F=tube([h+Vector((.01,-.02,-z)) for z in(0,.12,.25,.38)],[.006,.006,.006,.007],8);X+=[obj('sl',V,F,wood),ell('st',h+Vector((.01,-.02,-.42)),(.035,.03,.035),mat('sto',(.45,.42,.38),.9))]",
     'dav2':"pass",'dav3':"V,F=tube([h+Vector((.0,-.02-.10*k,-.05*k*k)) for k in range(5)],[.006]*5,8);X+=[obj('sl',V,F,wood)]",
     'dav4':"iro=metal('iro',(.62,.64,.66),.3);h2=h+Vector((.0,-.015,.0));V,F=tube([h2+Vector((0,.0,z)) for z in(-.14,.10)],[.018,.018],10);X+=[obj('gp',V,F,lea)];V,F=tube([h2+Vector((q,0,.11)) for q in(-.14,.14)],[.020,.020],10);X+=[obj('cg',V,F,iro)];V=[h2+Vector((x,y,z)) for z,k in((.12,.036),(.85,.030),(1.02,.002)) for x,y in((-k,0),(0,-.010),(k,0),(0,.010))];X+=[obj('bl',V,[(a*4+i,a*4+(i+1)%4,a*4+4+(i+1)%4,a*4+4+i) for a in range(2) for i in range(4)],iro,False)]"}[N]))
    H_="camera(0,%s,%s)"%(('1.22','2.75') if N=='dav4' else ('1.1','2.45') if N=='dav2' else ('.98','2.2'))
i=S.index("H={'soldier':2.45");S=S[:i]+H_+";light();render(N+'.png',40)\n"
exec(S)
