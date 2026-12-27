/* ---------- Ten more stories, directed by hand ---------- */
{const go=(p,t=2.6,q=1,w=0)=>['go',0,t,p,q,w],away=(p,t=3,q=1,w=0,d=0)=>['away',d,t,p,q,w],show=(d=0,t=1.4)=>['show',d,t],fade=(d=0,t=1.4)=>['fade',d,t],say=(d=0,t=3.4)=>['say',d,t],start=(p,d=0)=>['start',d,2.2,p],shake=(d,t)=>['shake',d,t],bow=(p,d=0,t=5)=>['bow',d,t,p];
 const mk=(X,m0)=>(s,p={},x={},m=m0)=>({m,x:{...X,...x},s,...p});
 /* Noah: the animals go in, the water comes up, the dove goes out */
 {const L=mk({seed:4.96,mtn:.45,ground:1,inl:1,bloom:.3,land:'#6d7f42',cloud:.7},'evening'),W=mk({seed:4.96,mtn:.22,ground:0,cloud:.6},'storm'),v={},A=[0,-.06,.44],u={};
 v[7]=[[0,L({abraham:[-.12,-.09,.2],family:[.06,-.10,.19]},{a:{abraham:[go(-.3)],family:[go(-.4,3.2)]},f:{abraham:1},c:[1.1,0,0,1.4,0,0,8],q:[['steps',.3]]})]];
 v[8]=[[0,L({camel:[-.08,-.09,.25],donkey:[.12,-.105,.16],lamb:[.02,-.135,.09]},{a:{camel:[go(-.5,4)],donkey:[go(-.5,4)],lamb:[go(-.5,4.4)]},q:[['steps',.2]],c:[1.05,-.05,0,1.3,.04,0,8]},{birds:1})]];
 v[9]=[[0,L({abraham:[.15,-.09,.2],lion:[-.10,-.105,.17],deer:[.03,-.10,.18]},{f:{abraham:-1},a:{lion:[go(-.45,3.8)],deer:[go(-.45,3.2)]},q:[['steps',.2]],c:[1.1,-.05,0,1.35,.04,0,8]},{birds:1})]];
 v[11]=[[0,W({ark:A},{c:[1,0,0,1.1,0,.02,8]},{wave:.06,rain:0})],[.55,W({ark:A},{q:[['rumble',0],['rush',.5]],r:{wave:3,storm:2,rain:2},c:[1.05,0,.1,1.0,0,0,6]},{wave:.8,rain:.9,storm:.8,cloud:1})]];
 v[12]=[[0,W({ark:A},{c:[1.35,.05,0,1.0,0,0,9],q:[['rush',.2]]},{wave:1,rain:1,storm:.9,cloud:1})]];
 v[16]=[[0,L({abraham:[.12,-.09,.2],flock:[-.08,-.105,.16]},{f:{abraham:1},a:{flock:[go(-.4,3.2)]},c:[1.1,0,0,1.3,.05,0,7]})],[.72,W({ark:A},{q:[['thud',.1]],g:.5,c:[1.3,0,0,1.1,0,0,5]},{wave:.1,rain:.2})]];
 v[17]=[[0,W({ark:[0,-.085,.40]},{c:[1.15,0,0,1.15,0,0,6],q:[['rush',0]]},{wave:.5,rain:.8,storm:.5,mtn:.5})],[.55,W({ark:A},{a:{ark:[['go',0,5,0,.86,-.05]]},r:{mtn:4},c:[1.15,0,0,1.0,0,.03,7]},{wave:.8,rain:.8,storm:.5,mtn:.08})]];
 v[18]=[[0,W({ark:[0,-.05,.30]},{c:[1.3,-.05,0,1.0,.05,.02,10],q:[['rush',.4]]},{wave:.9,rain:.7,storm:.6,mtn:.03})]];
 v[23]=[[0,W({ark:[0,-.045,.22]},{c:[1.25,0,0,1,0,.02,10]},{wave:.6,rain:.4,mtn:0,fog:.5})]];
 const D=(s,p,x,m='dawn')=>W(s,p,{rain:0,storm:0,wave:.08,cloud:.35,...x},m);
 u[8]=[[0,D({ark:A,dove:[.13,.20,.11]},{a:{dove:[['fly',.2,3.6,-.14,-.18]]},c:[1.25,0,0,1.05,.06,.05,7]})]];
 u[9]=[[0,D({ark:A,dove:[.15,.18,.10]},{c:[1.1,.08,.05,1.1,.08,.05,6]})],[.45,D({ark:A,dove:[-.02,.09,.10]},{a:{dove:[['fly',0,3.4,.20,.12]]},c:[1.1,.05,.04,1.3,0,.02,6]})]];
 u[10]=[[0,D({ark:A},{c:[1.05,0,0,1.1,0,0,6]},{cloud:.5},'evening')],[.6,D({ark:A,dove:[-.14,.21,.11]},{a:{dove:[['fly',0,3.2,.14,-.18]]},c:[1.1,0,0,1.05,-.06,.05,6]})]];
 u[11]=[[0,D({ark:A,dove:[.02,.10,.12]},{a:{dove:[['fly',0,4,.34,.14]]},g:.25,c:[1.0,.05,.05,1.45,.02,.03,8]},{},'evening')]];
 o['gen.7']=v;o['gen.8']=u}
 /* The burning bush */
 {const X=mk({seed:6.32,mtn:.5,ground:1,inl:1,dry:1,land:'#b98f58',mt:'#8d6a4c',fog:.15},'evening'),M=[-.12,-.09,.24],B=[.10,-.087,.18],F=[.10,-.091,.17],v={};
 v[1]=[[0,X({moses:[-.03,-.09,.23],flock:[.13,-.105,.16]},{a:{moses:[go(-.4,3.4)],flock:[go(-.4,3.4)]},q:[['steps',.2]],c:[1.05,0,0,1.25,.02,0,8]},{},'day')]];
 v[2]=[[0,X({bush:B,moses:[-.17,-.09,.23]},{f:{moses:1},c:[1.0,0,0,1.15,.04,0,6]})],[.28,X({bush:B,fire:F,angel:[.02,-.085,.17],moses:[-.17,-.09,.23]},{f:{moses:1,angel:-1},a:{fire:[show(0,1.4)],angel:[show(.8,2)]},g:.2,c:[1.15,.04,0,1.4,.05,0,6]})],[.62,X({bush:B,fire:F,moses:[-.17,-.09,.23]},{f:{moses:1},a:{moses:[start(-1,.3)]},c:[1.9,.10,-.01,1.6,.05,0,7]})]];
 v[3]=[[0,X({bush:B,fire:F,moses:M},{f:{moses:1},a:{moses:[go(-.10,3),say(3.1)]},c:[1.5,-.07,0,1.5,-.03,0,7]})]];
 v[4]=[[0,X({bush:B,fire:F,moses:M},{f:{moses:1},c:[1.35,0,0,1.5,.04,0,5]})],[.45,X({bush:B,fire:F,moses:M},{f:{moses:1},g:.5,r:{glow:1},c:[2.0,.10,0,1.7,.08,0,6]})],[.82,X({bush:B,fire:F,moses:M},{f:{moses:1},a:{moses:[say()]},c:[1.9,-.11,.02,2.0,-.11,.02,5]})]];
 v[5]=[[0,X({bush:B,fire:F,moses:M},{f:{moses:1},g:.4,a:{moses:[start(-1,.2)]},c:[1.5,.03,0,1.3,0,0,8]})]];
 v[6]=[[0,X({bush:B,fire:F,moses:M},{f:{moses:1},g:.6,r:{glow:1},c:[1.7,.08,0,1.4,.02,0,7]})],[.66,X({bush:B,fire:F,moses:M},{f:{moses:-1},a:{moses:[bow(-1,.2,6)]},c:[1.5,-.06,0,1.6,-.09,0,6]})]];
 v[14]=[[0,X({bush:B,fire:F,moses:M},{f:{moses:1},g:.9,r:{glow:1.5},q:[['rumble',.1]],c:[1.2,0,.10,1.05,0,.02,8]})]];
 o['exo.3']=v}
 /* Jericho */
 {const X=mk({seed:2.67,mtn:.35,ground:1,inl:1,dry:.85,land:'#b5986b',mt:'#8d7d6b',cloud:.3},'dawn'),C=[0,-.085,.6],P=[-.02,-.10,.19],v={};
 const march=(m,t=5)=>X({city:C,priest:[-.17,-.10,.17],covenant:[-.05,-.108,.13],soldiers:[.12,-.10,.17]},{a:{priest:[go(-.55,t)],covenant:[go(-.55,t)],soldiers:[go(-.55,t)]},q:[['steps',.2],['steps',1.6],['steps',3]],c:[1.0,0,.03,1.2,0,0,8]},{},m);
 v[8]=[[0,march('dawn')]];
 v[13]=[[0,march('day')],[.6,X({city:C,priest:[-.10,-.09,.2],horn:[.08,-.10,.16]},{f:{priest:1},a:{horn:[show(0,.8)],priest:[say(.3)]},q:[['whoosh',.3]],c:[1.4,0,0,1.6,.02,0,6]},{},'day')]];
 v[14]=[[0,march('evening',6)]];
 v[15]=[[0,march('dawn',5)],[.5,march('day',3.4)]];
 v[16]=[[0,X({city:C,priest:[-.15,-.092,.19],horn:[-.03,-.10,.14],joshua:[.13,-.092,.22]},{f:{joshua:-1},a:{horn:[show(0,.6)]},q:[['whoosh',.2]],c:[1.2,-.05,0,1.4,-.05,0,5]})],[.5,X({city:C,joshua:[.05,-.092,.24],crowd:[-.12,-.115,.2]},{f:{joshua:-1},a:{joshua:[say(0,2),['lift',.2,1.6]]},c:[1.5,.04,.02,1.7,.05,.02,5]})]];
 const R=[0,-.085,.6];
 v[20]=[[0,X({city:C,crowd:[-.09,-.112,.24],horn:[.10,-.108,.15]},{a:{crowd:[['lift',.2,1.4],shake(.4,2.4)],horn:[show(0,.5)]},q:[['whoosh',0],['rumble',1]],c:[1.1,0,.02,1.25,0,.04,5]},{quake:.3})],[.55,X({city:C,crowd:[-.09,-.112,.24]},{a:{city:[shake(0,2.6),['sink',.5,3,.16]],crowd:[['lift',0,1.2]]},q:[['crash',.5],['rumble',.7],['stone',1.2]],c:[1.2,0,.05,1.05,0,.02,6]},{quake:1,fog:.55})],[.78,X({ruins:R,soldiers:[.02,-.10,.2]},{a:{ruins:[show(0,.8)],soldiers:[go(-.4,3.4,.9)]},q:[['steps',.2],['steps',1.6]],c:[1.1,0,.03,1.3,.02,0,6]},{fog:.35})]];
 o['jos.6']=v}
 /* The fiery furnace */
 {const X=mk({seed:4.91,room:1,gold:1,mt:'#8a5a3c',ground:0,mtn:0,rain:0},'night'),F1=[.04,-.15,.30],F2=[.15,-.15,.26],K=[-.16,-.122,.2],v={};
 const fr=(y=0)=>({kneelm:[.03,-.13+y,.12],kneel:[.09,-.135+y,.12],kneelr:[.15,-.13+y,.12]}),st={dav3:[.02,-.125,.165],joseph:[.09,-.122,.18],shepherd:[.17,-.125,.175]};
 v[19]=[[0,X({babking:[-.02,-.122,.23],statue:[.15,-.115,.33]},{a:{babking:[shake(.2,2.4)]},c:[1.3,-.02,0,1.7,-.02,.02,7]})],[.6,X({babking:K,fire:[.08,-.145,.28]},{f:{babking:1},a:{babking:[say()],fire:[['show',0,1],['go',0,2.4,0,.4]]},q:[['whoosh',.2]],c:[1.2,0,0,1.35,.04,0,6]})]];
 v[21]=[[0,X({...st,soldier:[-.13,-.12,.21]},{f:{soldier:1},a:{soldier:[go(-.25,2)]},c:[1.2,0,0,1.4,.05,0,5]})],[.7,X({...fr(),soldier:[-.13,-.12,.21],fire:F1},{f:{soldier:1},h:'fire',a:{kneelm:[go(-.18,1.2)],kneel:[go(-.2,1.4)],kneelr:[go(-.22,1.6)],soldier:[['strike',0,1,1]]},q:[['thud',.6],['whoosh',.9]],c:[1.3,.03,0,1.45,.07,0,5]})]];
 v[22]=[[0,X({fire:F1,soldier:[-.10,-.12,.21]},{f:{soldier:1},a:{fire:[['go',0,2,0,.6]]},c:[1.25,0,0,1.4,0,0,5]})],[.55,X({fire:F1,soldier:[-.10,-.12,.21]},{a:{soldier:[['play',.1,1.4,'fall']]},q:[['thud',1.2]],c:[1.4,-.03,0,1.4,-.04,0,5]})]];
 v[23]=[[0,X({...fr(),fire:F1},{h:'fire',a:{kneelm:[start(1)],kneel:[start(-1)],kneelr:[start(1)]},q:[['whoosh',.1]],c:[1.4,.06,0,1.8,.08,0,8]})]];
 v[24]=[[0,X({babking:[-.10,-.122,.23],fire:[.13,-.145,.26]},{f:{babking:1},a:{babking:[start(-1),['lift',.6,1.4],say(1.8)]},c:[1.5,-.08,.02,1.6,-.07,.02,8]})]];
 v[25]=[[0,X({babking:K,...st,fire:F1},{f:{babking:1},h:'fire',a:{babking:[say()]},c:[1.3,-.06,0,1.2,0,0,5]})],[.3,X({...st,fire:F1},{f:{dav3:1,joseph:1,shepherd:-1},h:'fire',a:{dav3:[go(-.12,4)],joseph:[go(-.10,4)],shepherd:[go(.10,4)]},c:[1.4,.06,0,1.6,.09,0,6]})],[.66,X({...st,angel:[-.07,-.105,.23],fire:F1},{f:{angel:1},a:{angel:[show(0,2)]},g:.8,r:{glow:1.2},q:[['light',.1]],c:[1.5,0,.01,1.25,.02,.02,8]})]];
 v[26]=[[0,X({babking:K,fire:F1},{f:{babking:1},a:{babking:[go(-.12,1.8),say(1.9)]},c:[1.3,-.06,0,1.4,-.06,0,6]})],[.6,X({babking:K,...st,fire:[.09,-.15,.24]},{f:{babking:1,dav3:-1,joseph:-1,shepherd:-1},a:{fire:[['fade',.5,2.6]],dav3:[go(.12,3)],joseph:[go(.12,3.2)],shepherd:[go(.12,3.4)]},q:[['steps',.3]],c:[1.4,.04,0,1.2,0,0,6]})]];
 v[28]=[[0,X({babking:K,...st},{f:{babking:1},a:{babking:[say()]},c:[1.4,-.06,0,1.15,0,0,9]})]];
 o['dan.3']=v}
 /* Daniel and the lions */
 {const X=mk({seed:7.1,room:1,mt:'#56524f',ground:0,mtn:0,rain:0},'night'),L=[.11,-.13,.19],D=[-.06,-.122,.19],v={};
 v[10]=[[0,mk({seed:7.4,room:1,gold:.4,mt:'#8a7760',ground:0,mtn:0},'evening')({joseph:[.0,-.122,.22]},{a:{joseph:[bow(1,1.5,6)]},c:[1.2,0,.04,1.6,0,0,9]})]];
 v[16]=[[0,X({persian:[-.13,-.122,.21],joseph:[.10,-.122,.19]},{f:{persian:1},a:{persian:[say(0,2)],joseph:[go(.25,2.4)]},c:[1.3,-.05,0,1.3,0,0,5]})],[.34,X({joseph:D,lion:L},{f:{lion:-1,joseph:1},a:{joseph:[['go',0,1.3,0,1,.35]],lion:[go(.3,2.6)]},q:[['thud',1.2]],c:[1.1,0,.10,1.35,.02,0,5]})],[.62,X({persian:[0,-.122,.23]},{a:{persian:[say(0,4)]},c:[1.6,0,.02,1.8,0,.02,8]})]];
 v[17]=[[0,X({joseph:D,lion:L,rollstone:[-.14,-.115,.20]},{f:{lion:-1},a:{rollstone:[['roll',0,3.2,-.35]]},q:[['stone',.2],['thud',3]],c:[1.2,-.05,0,1.3,-.05,0,7]},{},'night')]];
 v[18]=[[0,mk({seed:7.6,room:1,gold:1,mt:'#8a7760',ground:0,mtn:0},'night')({persian:[.0,-.122,.22],lampstand:[.14,-.12,.18]},{a:{persian:[go(-.14,5)]},c:[1.3,0,0,1.5,0,0,9]})]];
 v[19]=[[0,mk({seed:7.1,mtn:.3,ground:1,inl:1,dry:.6},'dawn')({persian:[.04,-.092,.22],cave:[.05,-.10,.62]},{a:{persian:[go(-.4,2.6)]},q:[['steps',.1],['steps',1.3]],c:[1.05,0,.02,1.25,.03,0,7]})]];
 v[20]=[[0,X({persian:[-.10,-.122,.21],rollstone:[.10,-.115,.20]},{f:{persian:1},a:{persian:[say(.2,3)],rollstone:[]},c:[1.4,-.04,0,1.6,-.07,.01,8]},{},'dawn')]];
 v[21]=[[0,X({joseph:D,lion:L},{f:{lion:-1,joseph:-1},a:{joseph:[say(.2)]},c:[1.3,0,0,1.6,-.04,0,6]},{},'dawn')]];
 v[22]=[[0,X({joseph:D,lion:L},{f:{lion:-1},c:[1.4,.05,0,1.5,.08,0,4]},{},'dawn')],[.12,X({joseph:[-.15,-.122,.19],angel:[.0,-.107,.23],lion:[.14,-.13,.18]},{f:{angel:1,lion:-1},a:{angel:[show(0,1.6)],lion:[bow(1,1,5)]},g:.6,r:{glow:1},q:[['light',0]],c:[1.2,.03,.03,1.4,.05,0,8]},{},'dawn')]];
 v[23]=[[0,X({persian:[-.13,-.122,.21],joseph:[.08,-.122,.19]},{f:{persian:1,joseph:-1},a:{persian:[['lift',0,1.6],say(1.6)],joseph:[['go',1,3,0,1,-.12]]},g:.3,c:[1.4,-.05,0,1.3,0,.02,7]},{},'dawn')]];
 o['dan.6']=v}
 /* Jonah */
 {const X=mk({seed:6.37,mtn:.22,ground:0},'storm'),S=[0,-.05,.36],R={wave:1,rain:.9,storm:.9,cloud:1},v={},u={};
 v[3]=[[0,mk({seed:6.2,mtn:.3,ground:.6,cloud:.3},'day')({ship:[.10,-.05,.26],prophet:[-.10,-.10,.2]},{f:{prophet:1},a:{prophet:[go(-.3,3.4)]},q:[['steps',.2]],c:[1.1,-.04,0,1.3,-.02,0,8]})]];
 v[4]=[[0,X({ship:S},{q:[['whoosh',.2]],r:{wave:2.4,storm:2,rain:2.4},c:[1,0,.08,1.0,0,.02,6]},R)],[.6,X({ship:S},{a:{ship:[shake(.2,4)]},q:[['rush',0],['crash',1]],c:[1.5,.04,0,1.25,0,0,7]},R)]];
 v[5]=[[0,X({ship:S},{a:{ship:[shake(.2,3)]},c:[1.5,0,.02,1.6,.02,.02,5]},R)],[.4,X({ship:S,pots:[.15,-.12,.09],basket:[-.13,-.12,.09]},{a:{pots:[['toss',.1,1.4,-.12,.05,.14],['sink',1.5,1.6,.08]],basket:[['toss',.7,1.4,.10,.05,.13],['sink',2.1,1.6,.08]]},q:[['rush',1.4],['rush',2]],c:[1.3,0,0,1.3,0,0,6]},R)]];
 v[12]=[[0,X({ship:S,prophet:[-.0,.0,.10]},{h:'prophet',a:{prophet:[say(0,4)]},c:[2.0,0,.05,1.8,0,.04,8]},R)]];
 v[13]=[[0,X({ship:S},{a:{ship:[['go',0,6,-.10]]},q:[['rush',.5],['crash',2.4]],c:[1.2,-.05,0,1.3,0,0,8]},R)]];
 v[15]=[[0,X({ship:S,man:[.13,-.10,.12]},{a:{man:[['toss',.1,1.6,-.12,.10,.16],['sink',1.8,2.4,.10]]},q:[['rush',1.6]],c:[1.3,.03,.02,1.5,.07,0,5]},R)],[.62,X({ship:S},{r:{wave:1.6,rain:.8,storm:1,cloud:2},g:.4,c:[1.2,0,.03,1.0,0,.05,8]},{wave:.03,rain:0,storm:0,cloud:.3},'dawn')]];
 v[17]=[[0,mk({seed:6.37,wave:.1},'deep')({man:[.02,.02,.13],fish:[-.03,-.10,.44]},{a:{man:[['go',0,4,.02,1,.2],['fade',3.4,.8]],fish:[go(-.6,3.8)]},q:[['rush',2.8]],c:[1.0,0,.03,1.25,0,0,6]})],[.5,mk({seed:6.37,wave:.1},'deep')({fish:[.02,-.10,.44]},{a:{fish:[['away',2,9,.4]]},c:[1.3,0,0,1.0,0,.02,9]})]];
 u[10]=[[0,mk({seed:7.1},'deep')({fish:[0,-.1,.44]},{g:.5,c:[1.1,0,0,1.2,0,0,4]})],[.5,mk({seed:6.2,mtn:.4,ground:.7,cloud:.3},'dawn')({prophet:[.04,-.10,.21]},{a:{prophet:[['toss',0,1.5,-.3,-.04,.12],start(1,1.5)]},q:[['rush',.1],['thud',1.4]],c:[1.05,0,.03,1.4,.03,0,6]})]];
 o['jon.1']=v;o['jon.2']=u}
 /* The night of the birth */
 {const I=mk({seed:9.49,room:1,mt:'#7a5f42',ground:0,mtn:0},'night'),Y=mk({seed:3.6,mtn:.55,ground:1,inl:1,bloom:.5,land:'#4c5636',disk:0,cloud:.2,stars:1},'night'),SH=[-.10,-.09,.21],FL=[.12,-.10,.17],v={};
 v[4]=[[0,Y({jerusalem:[0,-.085,.5],joseph:[-.08,-.095,.2],donkey:[.07,-.10,.18],mary:[.17,-.095,.18]},{a:{joseph:[go(-.45,4.4)],donkey:[go(-.45,4.4)],mary:[go(-.45,4.4)]},q:[['steps',.2],['steps',2]],c:[1.0,0,.03,1.2,0,0,9]},{},'evening')]];
 v[7]=[[0,I({mary:[-.05,-.122,.2],joseph:[-.16,-.122,.21],donkey:[.17,-.13,.15]},{f:{joseph:1,mary:1},c:[1.1,0,.02,1.3,-.03,0,5]})],[.42,I({mary:[-.05,-.122,.2],joseph:[-.16,-.122,.21],manger:[.09,-.148,.14],donkey:[.19,-.13,.14]},{f:{joseph:1,mary:1},a:{manger:[show(0,1.6)],mary:[['play',.8,2,'down']]},g:.3,c:[1.3,0,0,1.8,.05,-.01,9]})]];
 v[8]=[[0,Y({shepherd:SH,flock:FL},{f:{shepherd:1},c:[1.0,0,.10,1.2,0,0,9]})]];
 v[9]=[[0,Y({shepherd:SH,flock:FL,angel:[.03,.02,.24]},{f:{shepherd:1,angel:-1},a:{angel:[['fly',0,2.6,0,.16],show(0,1.2)]},q:[['light',.1]],c:[1.1,0,.08,1.2,0,.04,5]})],[.38,Y({shepherd:SH,flock:FL,angel:[.03,.02,.24],glory:[.03,.08,.6]},{f:{shepherd:1},g:.9,r:{glow:1},a:{glory:[show(0,1.6)],shepherd:[start(-1,1.4),shake(2,2)]},c:[1.2,0,.05,1.05,0,.04,8]})]];
 v[10]=[[0,Y({shepherd:SH,flock:FL,angel:[.03,.02,.24],glory:[.03,.08,.6]},{a:{angel:[say(0,5)]},c:[1.3,.03,.10,1.6,.03,.12,9]})]];
 v[13]=[[0,Y({shepherd:SH,flock:FL,angel:[.0,.06,.24],angelL:[-.15,.12,.17],angelR:[.16,.12,.17],glory:[0,.10,.6],star:[.06,.33,.16]},{a:{angelL:[['fly',0,2.4,-.1,.14],show(0,1)],angelR:[['fly',.4,2.4,.1,.14],show(.4,1)]},g:.9,q:[['light',0],['light',.6]],c:[1.2,0,.08,1.0,0,.06,8]})]];
 v[14]=[[0,Y({shepherd:SH,flock:FL,angel:[.0,.06,.24],angelL:[-.15,.12,.17],angelR:[.16,.12,.17],glory:[0,.10,.6],star:[.06,.33,.16]},{a:{angel:[['lift',0,2]],angelL:[['lift',.5,2]],angelR:[['lift',1,2]],shepherd:[bow(1,.6,6)]},g:1,c:[1.0,0,.06,1.1,0,.09,9]})]];
 v[15]=[[0,Y({shepherd:SH,flock:FL,angel:[.0,.06,.24]},{a:{angel:[['fade',0,2.6]]},c:[1.1,0,.06,1.1,0,.03,5]})],[.4,Y({shepherd:[-.05,-.09,.22],elijah:[.10,-.092,.21],star:[.06,.33,.16]},{f:{shepherd:1,elijah:-1},a:{shepherd:[say()],elijah:[say(2)]},c:[1.4,0,0,1.5,.02,0,7]})]];
 v[16]=[[0,Y({jerusalem:[0,-.085,.5],shepherd:[.02,-.095,.19],elijah:[-.09,-.095,.18],star:[.06,.33,.16]},{a:{shepherd:[go(-.4,2.4)],elijah:[go(-.4,2.6)]},q:[['steps',.1],['steps',1.3]],c:[1.05,0,.03,1.2,0,0,5]})],[.4,I({shepherd:[-.17,-.122,.2],mary:[.02,-.122,.19],manger:[.10,-.148,.14],joseph:[.18,-.122,.2]},{f:{shepherd:1,mary:1,joseph:-1},a:{shepherd:[go(-.15,1.8),bow(1,2,6)]},g:.3,c:[1.2,0,0,1.6,.05,-.01,8]})]];
 o['luk.2']=v}
 /* Peace, be still */
 {const X=mk({seed:1.21,mtn:.22,ground:0},'storm'),B=[0,-.05,.30],R={wave:1,rain:.9,storm:.9,cloud:1},J=[.02,.015,.13],v={};
 v[35]=[[0,X({boat:[.10,-.05,.2],jesus:[-.11,-.10,.21]},{f:{jesus:1},a:{jesus:[say()]},c:[1.3,-.05,0,1.5,-.06,0,7]},{ground:.6,cloud:.3},'evening')]];
 v[36]=[[0,X({boat:B},{a:{boat:[['go',0,7,-.14,1.15]]},c:[1.2,-.04,0,1.05,0,.02,9]},{wave:.15,cloud:.4},'evening')]];
 v[37]=[[0,X({boat:B},{r:{wave:2.4,storm:2,rain:2.2},q:[['whoosh',.1],['rumble',1.2]],c:[1.0,0,.08,1.15,0,.02,5]},R)],[.5,X({boat:B},{a:{boat:[shake(0,4)]},q:[['rush',0],['crash',1.2]],c:[1.5,.03,0,1.35,0,0,6]},R)]];
 v[38]=[[0,X({boat:B},{a:{boat:[shake(0,3)]},c:[1.9,.05,.02,1.8,.05,.02,5]},R)],[.5,X({boat:B,peter:[-.04,.015,.11]},{f:{peter:1},h:'boat',a:{peter:[say(0,4),shake(.4,3)]},q:[['rush',.6]],c:[1.7,0,.04,1.8,0,.04,6]},R)]];
 v[39]=[[0,X({boat:B,jesus:J},{h:'boat',a:{jesus:[['go',0,1.4,0,1,-.09]]},c:[1.6,0,.04,1.9,.01,.06,4]},R)],[.32,X({boat:B,jesus:J},{h:'boat',a:{jesus:[say(0,3.4),['lift',.1,1.8]]},c:[1.9,.01,.06,1.7,.01,.05,5]},R)],[.66,X({boat:B,jesus:J},{h:'boat',r:{wave:1.8,rain:.7,storm:.9,cloud:2.2,glow:2},g:.5,q:[['light',.6]],c:[1.6,0,.05,1.0,0,.05,9]},{wave:.01,rain:0,storm:0,cloud:.2},'dawn')]];
 v[40]=[[0,X({boat:B,jesus:J},{h:'boat',a:{jesus:[say(0,4)]},c:[1.9,.02,.06,1.8,.02,.06,7]},{wave:.02,cloud:.25},'dawn')]];
 v[41]=[[0,X({boat:B,jesus:J},{h:'boat',g:.4,c:[1.6,0,.04,1.0,0,.06,10]},{wave:.02,cloud:.25,birds:1},'dawn')]];
 o['mrk.4']=v}
 /* Walking on the water */
 {const X=mk({seed:.53,mtn:.22,ground:0,disk:0},'night'),B=[-.13,-.05,.26],R={wave:.5,storm:.4,cloud:.6},J=[.12,-.09,.21],P=[-.02,-.10,.19],v={};
 v[24]=[[0,X({boat:[0,-.05,.28]},{a:{boat:[shake(.4,4)]},q:[['whoosh',.2],['rush',1.4]],c:[1.2,0,.05,1.4,0,0,7]},{...R,wave:.9})]];
 v[25]=[[0,X({boat:B},{c:[1.2,-.08,0,1.1,0,0,4]},R)],[.36,X({boat:B,jesus:J},{a:{jesus:[['go',0,6,.16,.45,.035],show(0,1.6)]},f:{jesus:-1},g:.35,q:[['light',.2]],c:[1.1,0,.02,1.35,.05,.01,8]},R)]];
 v[26]=[[0,X({boat:[-.05,-.05,.28],peter:[-.10,.01,.10]},{h:'boat',f:{peter:1},a:{boat:[shake(.2,2)],peter:[start(-1,.2),shake(.8,3)]},c:[1.7,-.05,.03,1.8,-.06,.03,7]},R)]];
 v[27]=[[0,X({boat:B,jesus:J},{f:{jesus:-1},a:{jesus:[say(0,4)]},g:.3,c:[1.6,.08,.01,1.9,.11,.02,8]},R)]];
 v[28]=[[0,X({boat:[-.05,-.05,.28],peter:[-.02,.01,.11]},{h:'boat',f:{peter:1},a:{peter:[say(0,4)]},c:[1.8,-.02,.04,1.9,-.01,.05,7]},R)]];
 v[29]=[[0,X({boat:B,jesus:J},{f:{jesus:-1},a:{jesus:[say(0,1.8),['lift',0,1.6]]},c:[1.9,.11,.02,1.7,.09,.02,4]},R)],[.3,X({boat:B,peter:P,jesus:J},{f:{jesus:-1,peter:1},a:{peter:[['go',0,3.8,-.10,.8,.05]]},q:[['rush',.6]],c:[1.2,-.02,0,1.4,.03,0,7]},{...R,wave:.25})]];
 v[30]=[[0,X({boat:B,peter:P,jesus:J},{f:{jesus:-1,peter:-1},a:{peter:[start(-1,.3),shake(1,2)]},q:[['whoosh',0],['rumble',.7]],c:[1.4,0,0,1.6,-.01,0,4]},{...R,wave:.8,storm:.8})],[.42,X({boat:B,peter:[-.02,-.145,.19],jesus:J},{f:{jesus:-1,peter:1},a:{peter:[['go',0,3,0,1,.045],shake(.4,3)]},q:[['rush',.2]],c:[1.6,0,0,1.8,.01,-.01,6]},{...R,wave:.8,storm:.8})]];
 v[31]=[[0,X({boat:B,peter:P,jesus:[.05,-.09,.21]},{f:{jesus:-1,peter:1},a:{jesus:[['go',0,1.1,.07],['strike',.6,1,-1]],peter:[['go',.9,2,0,1,-.045]]},q:[['light',.8]],g:.4,c:[1.8,.02,0,1.8,.02,.01,5]},{...R,wave:.4})],[.5,X({boat:B,peter:P,jesus:[.05,-.09,.21]},{f:{jesus:-1,peter:1},a:{jesus:[say(0,3.6)],peter:[bow(1,.4,5)]},g:.4,c:[2.0,.03,.02,2.1,.03,.02,7]},{...R,wave:.3})]];
 v[32]=[[0,X({boat:[0,-.05,.3],jesus:[.03,.015,.12],peter:[-.05,.01,.11]},{h:'boat',r:{wave:1.6,storm:1,cloud:2},c:[1.5,0,.04,1.1,0,.03,7]},{wave:.02,storm:0,cloud:.15,stars:1})]];
 v[33]=[[0,X({boat:[0,-.05,.3],jesus:[.03,.015,.12],peter:[-.05,.01,.11]},{h:'boat',f:{peter:1,jesus:-1},g:.5,a:{peter:[bow(1,.4,6)]},c:[1.5,0,.04,1.9,0,.05,9]},{wave:.02,storm:0,cloud:.15,stars:1},'dawn')]];
 o['mat.14']=v}
 /* The cross */
 {const X=mk({seed:10.07,mtn:.25,ground:1,inl:1,dry:1,land:'#8a7358',mt:'#6d6058',wave:0},'evening'),C=[0,-.11,.56],W=[-.12,-.094,.19],v={};
 v[33]=[[0,X({crosses:C,soldiers:[.10,-.10,.19],woman:W},{a:{crosses:[show(0,2.6)],soldiers:[go(-.4,3.6)]},q:[['steps',.1],['steps',1.6]],c:[1.0,0,.08,1.1,0,.05,8]},{cloud:.7})]];
 v[34]=[[0,X({crosses:C,woman:W},{g:.4,c:[1.3,0,.14,1.5,0,.16,7]},{cloud:.7})],[.62,X({crosses:C,soldiers:[.06,-.10,.21]},{a:{soldiers:[bow(1,.3,5)]},c:[1.3,.05,.0,1.4,.06,0,6]},{cloud:.7})]];
 v[35]=[[0,X({crosses:C,crowd:[-.02,-.115,.26]},{c:[1.0,0,.05,1.2,0,.02,6]},{cloud:.8})],[.32,X({crosses:C,priest:[.10,-.092,.21],crowd:[-.10,-.112,.22]},{f:{priest:-1},a:{priest:[say(0,4)]},c:[1.4,.05,0,1.6,.08,0,8]},{cloud:.8})]];
 v[42]=[[0,X({crosses:C},{c:[1.4,-.05,.13,1.6,-.04,.15,8]},{cloud:.85})]];
 v[43]=[[0,X({crosses:C},{g:.7,r:{glow:1.5},c:[1.6,0,.16,1.35,0,.13,9]},{cloud:.6})]];
 v[44]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{r:{cloud:1.2},q:[['rumble',.6]],c:[1.2,0,.08,1.0,0,.06,8]},{cloud:1,storm:.35},'night')]];
 v[45]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{c:[1.1,0,.10,1.0,0,.08,4]},{cloud:1,storm:.35},'night')],[.45,mk({seed:9,room:1,gold:.7,mt:'#8d7a5c',ground:0,mtn:0},'night')({priest:[-.12,-.122,.2],lampstand:[.13,-.12,.2]},{f:{priest:1},a:{priest:[start(-1,.4),shake(.6,3)]},q:[['crash',.2],['rumble',.5]],c:[1.2,0,.03,1.3,0,.02,6]},{quake:.8})]];
 v[46]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{g:.3,c:[1.3,0,.13,1.5,0,.16,6]},{cloud:1,storm:.2},'night')],[.72,X({crosses:C,woman:W,family:[.11,-.10,.19]},{a:{woman:[bow(1,.5,6)]},c:[1.4,0,.14,1.0,0,.08,9]},{cloud:.9},'night')]];
 v[47]=[[0,X({crosses:C,soldier:[.04,-.092,.23]},{f:{soldier:-1},a:{soldier:[bow(-1,.4,4),say(3)]},g:.4,c:[1.3,.02,.04,1.6,.03,.02,8]},{cloud:.6},'dawn')]];
 o['luk.23']=v}
}
