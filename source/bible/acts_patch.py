s=open('/home/claude/bible/acts.js').read()
def r(a,b,n=None):
    global s
    assert a in s,a[:90];s=s.replace(a,b) if n is None else s.replace(a,b,n)
# --- David and Goliath: one continuous throw, one continuous fall
i=s.index(" v[49]=[");j=s.index(" const down=");s=s[:i]+""" v[49]=[[0,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{c:[1.6,-.13,.0,1.8,-.13,-.01,4]})],
  [.24,B({gol1:G,dav1:[-.14,-.108,.18],whirl:[-.085,.015,.13],...lines},{a:{dav1:[['play',0,3.2,'sling_a']],whirl:[['show',.5,.3]]},q:[['whirl',.4]],c:[1.4,-.09,.03,1.0,0,.03,2.2]})],
  [.40,B({gol1:G,dav1:[-.14,-.108,.18],pebble:[.105,.115,.036],...lines},{a:{dav1:[['play',0,.7,'sling_b']],pebble:[['toss',.18,.62,-.19,-.10,.04]]},q:[['whoosh',.15],['hit',.80]],c:[1.0,0,.03,1.12,.04,.05,2]})],
  [.52,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{a:{gol1:[['play',.2,2.6,'fall_a']]},c:[1.3,.08,.06,1.35,.07,.05,2.5]})],
  [.78,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{a:{gol1:[['play',0,1.0,'fall_b']]},q:[['thud',.75],['rumble',.7]],c:[1.1,.0,0,1.0,0,0,2.5]})]];
"""+s[j:]
r("const down={gol2:[['down',0,.1,1]]};","const down={gol1:[['play',0,.01,'fall_b']]};")
import re
k=s.index(" v[50]=[");e=s.index(" o['1sa.17']=v");t=s[k:e];t=re.sub(r"gol2:\[[^\]]*\]","gol1:G",t);t=t.replace("dav3:[-.03,-.080,.175]","dav1:[-.03,-.080,.18]").replace("dav3:[['go',0,1.6,-.16]]","dav1:[['go',0,1.6,-.16,1,0,'run']]");s=s[:k]+t+s[e:]
r("dav3:[-.09,-.108,.175],...lines},{a:{dav3:[['go',0,1.7,-.22]]}","dav1:[-.09,-.108,.18],...lines},{a:{dav1:[['go',0,1.7,-.22,1,0,'run']]}")
# --- Red Sea: the staff goes up
r("a:{moses:","a:{moses:") if "a:{moses:" in s else None
r("[[0,shore('night',{moses:[.10,-.098,.27],crowd:[-.10,-.12,.25]},{","[[0,shore('night',{moses:[.10,-.098,.27],crowd:[-.10,-.12,.25]},{a:{moses:[['play',.4,1.6,'raise',1]]},")
r("[[0,open('dawn',{storm:.2},{moses:[.13,-.095,.275]},{","[[0,open('dawn',{storm:.2},{moses:[.13,-.095,.275]},{a:{moses:[['play',.3,1.5,'raise',1]]},")
r("{a:{crowd:[['go',0,4,-.35]]}","{a:{crowd:[['go',0,4,-.35]]}")
# --- the tomb: he sits, they drop, they kneel
S0="['play',0,.01,'sit']"
r("sat={...tomb,rollstone:OP,angel:[.172,.062,.19]};","sat={...tomb,rollstone:OP,angel:[.172,.075,.20]},seat={angel:[["+S0[1:-1]+"]]};")
k=s.index(" v[3]=[[0,B('dawn',{glow:.8}");t=s[k:]
t=t.replace("{q:[['light',0]],f:{angel:-1},c:[1.2","{q:[['light',0]],a:{angel:[['play',.2,1.6,'sit',1]]},c:[1.2",1)
t=t.replace("{f:{angel:-1},a:{soldier:[['shake',0,1.8],['fall',2.0,.9,-1]],guard:[['shake',0,1.4],['fall',1.5,.9,1]]}","{a:{...seat,soldier:[['shake',0,1.8],['play',1.7,1.3,'fall']],guard:[['shake',0,1.3],['play',1.2,1.3,'fall']]}",1)
t=t.replace("{f:{angel:-1},a:{mary","{a:{...seat,mary").replace("{f:{angel:-1},q:","{a:seat,q:").replace("{f:{angel:-1},c:","{a:seat,c:").replace("{f:{angel:-1,mary:-1,ruth:-1},a:{mary","{f:{mary:-1,ruth:-1},a:{...seat,mary")
t=t.replace("mary:[['away',.3,6,-.40]],ruth:[['away',0,6,-.40]]","mary:[['away',.3,5,-.40,1,0,'walk']],ruth:[['away',0,5,-.40,1,0,'walk']]")
t=t.replace("kneelm:[-.02,-.115,.125],kneelr:[-.12,-.11,.12]","mary:[-.02,-.11,.20],ruth:[-.12,-.105,.195]",1).replace("jesus:[.10,-.10,.235],glory:[.10,.02,.5]},{c:","jesus:[.10,-.10,.235],glory:[.10,.02,.5]},{a:{mary:[['play',.1,1.8,'down',1]],ruth:[['play',.5,1.8,'down',1]]},c:",1)
t=t.replace("{kneelm:[-.02,-.115,.125],kneelr:[-.12,-.11,.12],jesus:[.10,-.10,.235]},{c:","{mary:[-.02,-.11,.20],ruth:[-.12,-.105,.195],jesus:[.10,-.10,.235]},{a:{mary:[['play',0,.01,'down']],ruth:[['play',0,.01,'down']]},c:",1)
s=s[:k]+t
open('/home/claude/bible/acts.js','w').write(s);print(s.count("'sit'"),s.count("'down'"),s.count("angel:-1"))
