/* Three passages directed by hand, moment by moment.
   Each verse is a list of beats: [how far through the verse, scene]. A scene can also carry
   a: actions {figure: [[what, wait, seconds, ...]]}, f: who faces which way, c: a camera move, r: slow changes, q: sounds. */
const ACTS=(()=>{const o={};
/* ---------- 1 Samuel 17: David and Goliath, in the valley of Elah ---------- */
{const X={seed:4.3,mtn:.95,ground:1,inl:1,dry:.72,land:'#a99556',mt:'#8a7760',valley:.25,cloud:.45},
 S=(s,p={},x={},m='day')=>({m,x:{...X,...x},s,...p}),
 G=[.135,-.095,.36],D=[-.135,-.105,.175],I=[-.15,-.07,.20],F=[.17,-.068,.20],v={};
 const face={f:{dav1:1,dav2:1,dav3:1,dav4:1,gol1:1,gol2:1,israel:-1,soldiers:-1,king:1,shepherd:1}};
 const B=(s,p,x,m)=>S(s,{...face,...p,f:{...face.f,...(p?.f||{})}},x,m);
 const lines={israel:I,soldiers:F};
 v[32]=[[0,B({king:[.09,-.095,.225],dav1:[-.09,-.10,.18],israel:[-.16,-.065,.15]},{f:{king:-1},a:{dav1:[['go',0,1.8,-.22]]},c:[1.05,0,0,1.3,0,.0,8]})]];
 v[33]=[[0,B({king:[.07,-.095,.235],dav1:[-.10,-.10,.18]},{f:{king:-1},c:[1.45,.06,0,1.55,.05,0,7]})]];
 v[34]=[[0,B({shepherd:[-.12,-.095,.20],flock:[-.02,-.11,.15]},{f:{lion:-1},c:[1.15,-.03,0,1.2,0,0,6]},{dry:0,bloom:.7,land:'#6d8a3c'},'dawn')],[.52,B({shepherd:[-.12,-.095,.20],flock:[-.02,-.11,.15],lion:[.14,-.095,.17]},{f:{lion:-1},a:{lion:[['go',0,2.4,.30]]},c:[1.2,.02,0,1.35,.07,0,5]},{dry:0,bloom:.7,land:'#6d8a3c'},'dawn')]];
 v[35]=[[0,B({shepherd:[-.05,-.095,.20],lion:[.09,-.095,.17],flock:[-.17,-.10,.11]},{f:{lion:-1},a:{shepherd:[['go',0,1.4,-.10]],lion:[['shake',1.4,3]]},c:[1.35,.02,0,1.55,.02,0,6]},{dry:0,bloom:.7,land:'#6d8a3c'},'dawn')],[.72,B({shepherd:[-.05,-.095,.20],lion:[.09,-.095,.17],flock:[-.17,-.10,.11]},{f:{lion:-1},a:{lion:[['shake',0,1],['reel',.2,.8,1],['fade',.7,1.4]]},q:[['thud',.7]],c:[1.5,.02,0,1.4,0,0,4]},{dry:0,bloom:.7,land:'#6d8a3c'},'dawn')]];
 v[36]=[[0,B({dav1:[-.09,-.10,.19],king:[.09,-.095,.225]},{f:{king:-1},c:[1.7,-.08,.02,1.8,-.08,.02,8]})]];
 v[37]=[[0,B({dav1:[-.09,-.10,.19],king:[.09,-.095,.225],glory:[-.09,.10,.42]},{f:{king:-1},c:[1.3,-.04,.05,1.2,0,.02,9]},{cloud:.6},'dawn')]];
 v[38]=[[0,B({dav1:[-.02,-.10,.18],king:[.12,-.095,.225],sword:[-.14,-.12,.15]},{f:{king:-1},c:[1.35,0,0,1.45,0,0,7]})]];
 v[39]=[[0,B({dav1:[-.02,-.10,.18],king:[.12,-.095,.225],sword:[-.14,-.12,.15]},{f:{king:-1},a:{dav1:[['shake',.8,2.5]]},c:[1.5,-.05,0,1.5,-.05,0,6]})],[.62,B({dav1:[-.02,-.10,.18],king:[.12,-.095,.225],sword:[-.15,-.12,.15]},{f:{dav1:-1,king:-1},c:[1.4,0,0,1.2,0,0,6]})]];
 v[40]=[[0,B({dav1:[-.02,-.115,.18],stones:[.12,-.135,.13]},{a:{dav1:[['go',0,2.2,-.24]]},c:[1.2,0,0,1.55,.05,-.02,8]},{inl:0,dry:.2,ground:.94,mtn:.7,path:0,bloom:.8,land:'#7d8a44'})],[.72,B({dav1:[-.13,-.105,.175],israel:I,gol1:[.16,-.075,.27],soldiers:[.19,-.062,.16]},{a:{dav1:[['go',0,2.4,-.12]]},c:[1.1,-.03,0,1.0,0,0,5]})]];
 v[41]=[[0,B({gol1:G,dav1:D,...lines},{a:{gol1:[['go',0,3.4,.14,.72,.03]]},q:[['steps',.1]],c:[1.25,.10,.03,1.0,0,0,5]})]];
 v[42]=[[0,B({gol1:G,dav1:D,...lines},{c:[1.55,.10,.08,1.7,.11,.09,6]})],[.45,B({gol1:G,dav1:D,...lines},{c:[1.7,-.10,0,1.95,-.11,.0,6]})]];
 v[43]=[[0,B({gol1:G,dav1:D,...lines},{a:{gol1:[['shake',.3,2]]},c:[1.45,.08,.06,1.7,.10,.09,7]},{cloud:.7})]];
 v[44]=[[0,B({gol1:[.11,-.10,.385],dav1:D,...lines},{c:[1.3,.06,.05,1.45,.07,.07,7]},{cloud:.8,birds:1})]];
 v[45]=[[0,B({gol1:G,dav1:D,...lines},{c:[1.6,-.10,.01,1.9,-.11,.01,12]})],[.55,B({gol1:G,dav1:[-.12,-.105,.185],israel:I,soldiers:F},{q:[['light',.2]],c:[1.35,-.07,.04,1.0,0,.02,8]},{glow:1.1,sunX:-.12},'dawn')]];
 v[46]=[[0,B({gol1:G,dav1:[-.12,-.105,.185],...lines},{c:[1.1,0,0,1.35,-.06,.02,14]},{birds:1},'dawn')]];
 v[47]=[[0,B({gol1:G,dav1:[-.12,-.105,.185],...lines},{c:[1.5,-.09,.0,1.05,0,.03,10]},{},'dawn')]];
 v[48]=[[0,B({gol1:G,dav1:[-.16,-.105,.175],...lines},{a:{gol1:[['go',0,3,.06,.88]]},q:[['steps',0]],c:[1.0,0,0,1.05,.02,0,4]})],[.52,B({gol1:G,dav1:[-.09,-.108,.18],...lines},{a:{dav1:[['go',0,1.7,-.22,1,0,'run']]},c:[1.25,-.10,0,1.0,0,0,2.4]})]];
 v[49]=[[0,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{c:[1.6,-.13,.0,1.8,-.13,-.01,4]})],
  [.24,B({gol1:G,dav1:[-.14,-.108,.18],whirl:[-.085,.015,.13],...lines},{a:{dav1:[['play',0,3.2,'sling_a']],whirl:[['show',.5,.3]]},q:[['whirl',.4]],c:[1.4,-.09,.03,1.0,0,.03,2.2]})],
  [.40,B({gol1:G,dav1:[-.14,-.108,.18],pebble:[.105,.115,.036],...lines},{a:{dav1:[['play',0,.7,'sling_b']],pebble:[['toss',.18,.62,-.19,-.10,.04]]},q:[['whoosh',.15],['hit',.80]],c:[1.0,0,.03,1.12,.04,.05,2]})],
  [.52,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{a:{gol1:[['play',.2,2.6,'fall_a']]},c:[1.3,.08,.06,1.35,.07,.05,2.5]})],
  [.78,B({gol1:G,dav1:[-.14,-.108,.18],...lines},{a:{gol1:[['play',0,1.0,'fall_b']]},q:[['thud',.75],['rumble',.7]],c:[1.1,.0,0,1.0,0,0,2.5]})]];
 const down={gol1:[['play',0,.01,'fall_b']]};
 v[50]=[[0,B({gol1:G,dav1:[-.17,-.085,.18],...lines},{a:down,c:[1.0,0,0,1.4,-.04,-.01,8]})]];
 v[51]=[[0,B({gol1:G,dav1:[-.03,-.080,.18],...lines},{a:{...down,dav1:[['go',0,1.6,-.16,1,0,'run']]},c:[1.15,-.02,0,1.3,0,0,3]})],
  [.22,B({gol1:G,dav4:[.03,-.080,.255],...lines},{a:down,q:[['light',.2]],c:[1.35,.01,.05,1.15,0,.05,7]},{glow:1.15},'dawn')],
  [.76,B({gol1:G,dav4:[.03,-.080,.255],israel:[-.10,-.07,.22],soldiers:[.19,-.064,.17]},{f:{soldiers:1},a:{...down,soldiers:[['away',.2,4,.35,.7,.01]],israel:[['go',.3,3,-.14]]},c:[1.1,0,.03,1.0,.03,.02,6]},{glow:1.1},'dawn')]];
 o['1sa.17']=v}
/* ---------- Exodus 14: through the Red Sea ---------- */
{const v={},P=[.135,-.092,.255],face={moses:-1,chariot:1,chariot2:1,chariot3:1,crowd:1,pharaoh:1,soldiers:1};
 const B=(m,x,s,p={})=>({m,x:{seed:2.1,mtn:.25,ground:.93,inl:0,dry:1,land:'#c9a468',mt:'#8d7258',bloom:0,...x},s,...p,f:{...face,...(p.f||{})}});
 const shore=(m,s,p,x)=>B(m,{ground:.96,...x},s,p),pal=(s,p,m='day')=>({m,x:{seed:3,room:1,gold:1,mt:'#ab8f6b',ground:0,mtn:0},s,...p,f:{...face,...(p?.f||{})}});
 const open=(m,x,s,p)=>B(m,{part:1,ground:.96,mtn:.2,land:'#a98a5c',...x},s,p),nite={cloud:.4,wave:.25};
 const C=[-.06,-.115,.30];
 v[1]=[[0,shore('day',{moses:[.04,-.10,.25],glory:[-.03,.12,.5]},{q:[['light',.2]],c:[1.1,0,.03,1.35,.03,.02,6]})]];
 v[2]=[[0,shore('evening',{crowd:C,moses:P,tent:[.02,-.09,.30]},{a:{crowd:[['go',0,4,-.35]]},c:[1.15,-.03,0,1.0,0,0,8]})]];
 v[3]=[[0,pal({pharaoh:[-.03,-.095,.24]},{c:[1.2,0,.02,1.55,-.03,.02,7]})]];
 v[4]=[[0,pal({pharaoh:[-.05,-.095,.24],soldiers:[.11,-.09,.22]},{a:{soldiers:[['go',0,3,.26]]},c:[1.35,0,.02,1.2,0,0,9]})]];
 v[5]=[[0,pal({pharaoh:[-.08,-.095,.24],kneel:[.09,-.11,.13]},{f:{kneel:-1},c:[1.25,0,0,1.6,-.07,.02,9]})]];
 const run=(m,s,p,x)=>B(m,{inl:1,ground:1,mtn:.35,...x},s,p);
 v[6]=[[0,run('day',{chariot:[.03,-.10,.33],egypt:[0,-.085,.60]},{a:{chariot:[['go',0,3.2,-.55]]},q:[['steps',0]],c:[1.25,-.02,0,1.15,0,0,5]})]];
 v[7]=[[0,run('day',{chariot2:[-.12,-.075,.20],chariot3:[.12,-.075,.20],chariot:[.0,-.12,.33],egypt:[0,-.085,.60]},{a:{chariot:[['go',0,4,-.6]],chariot2:[['go',.2,4,-.5]],chariot3:[['go',.4,4,-.5]]},q:[['steps',0],['steps',2.5]],c:[1.1,0,0,1.25,0,0,6]})]];
 v[8]=[[0,run('evening',{chariot:[.10,-.12,.30],chariot2:[-.12,-.09,.22],pharaoh:[-.02,-.07,.17]},{a:{chariot:[['go',0,4,-.55]],chariot2:[['go',.3,4,-.45]]},q:[['steps',0]],c:[1.1,0,0,1.3,.03,0,7]})],[.60,shore('evening',{crowd:C,moses:P},{a:{crowd:[['go',0,3.4,-.3]]},c:[1.2,0,0,1.05,0,0,6]})]];
 v[9]=[[0,run('evening',{chariot:[.02,-.12,.33],chariot2:[-.13,-.085,.21],chariot3:[.15,-.08,.20]},{a:{chariot:[['go',0,3.6,-.6]],chariot2:[['go',.4,3.6,-.45]],chariot3:[['go',.2,3.6,-.6]]},q:[['steps',0],['steps',2]],c:[1.3,0,0,1.1,0,0,6]})],[.62,shore('evening',{crowd:C,tent:[.03,-.09,.32],moses:P},{c:[1.05,0,0,1.2,0,0,6]})]];
 v[10]=[[0,shore('evening',{crowd:[.06,-.12,.30],chariot2:[-.13,-.066,.12],chariot3:[-.03,-.063,.10]},{a:{chariot2:[['go',0,6,-.16,.7]],chariot3:[['go',.4,6,-.16,.7]],crowd:[['shake',2,4]]},q:[['rumble',.5]],c:[1.3,-.06,.02,1.05,0,0,8]},{storm:.2})]];
 v[11]=[[0,shore('evening',{crowd:[-.07,-.115,.29],moses:[.13,-.095,.255]},{a:{crowd:[['shake',.5,5]]},c:[1.1,0,0,1.45,-.05,0,9]},{storm:.2})]];
 v[12]=[[0,shore('evening',{crowd:[-.07,-.115,.29],moses:[.13,-.095,.255]},{c:[1.45,-.06,0,1.3,.03,0,10]},{storm:.15})]];
 v[13]=[[0,shore('evening',{crowd:[-.09,-.115,.27],moses:[.09,-.098,.275]},{c:[1.25,.03,.02,1.7,.08,.04,10]})]];
 v[14]=[[0,shore('evening',{moses:[.03,-.098,.275]},{q:[['light',0]],c:[1.7,.03,.05,1.4,.02,.04,6]})]];
 v[15]=[[0,shore('night',{moses:[.05,-.098,.265],glory:[-.05,.14,.55],crowd:[-.13,-.115,.2]},{q:[['light',0]],c:[1.15,0,.05,1.35,.03,.03,8]},nite)]];
 v[16]=[[0,shore('night',{moses:[.05,-.098,.275],glory:[-.05,.14,.55]},{c:[1.35,.04,.05,1.6,.05,.06,8]},nite)]];
 v[17]=[[0,run('night',{chariot:[-.03,-.11,.30],chariot2:[.14,-.08,.19],pharaoh:[-.17,-.085,.2]},{c:[1.1,0,0,1.35,-.04,0,8]})]];
 v[18]=[[0,run('night',{chariot:[-.03,-.11,.30],chariot2:[.14,-.08,.19],pharaoh:[-.17,-.085,.2]},{c:[1.4,-.10,.02,1.6,-.15,.03,8]})]];
 v[19]=[[0,shore('night',{angel:[-.16,-.07,.21],crowd:[.06,-.115,.28],pillar:[.12,-.08,.75,1]},{a:{angel:[['go',0,5,.28]]},q:[['light',0]],c:[1.05,0,.04,1.1,-.03,.04,8]},nite)],[.55,shore('night',{crowd:[.06,-.115,.28],pillar:[-.15,-.08,.75,1]},{a:{pillar:[['show',0,1.8]]},c:[1.05,0,.03,1.1,-.02,.05,7]},nite)]];
 v[20]=[[0,shore('night',{crowd:[.09,-.12,.27],pillar:[-.03,-.08,.80,1],chariot2:[-.17,-.066,.12],chariot3:[-.10,-.062,.09]},{c:[1.05,0,.03,1.12,0,.05,10]},nite)]];
 v[21]=[[0,shore('night',{moses:[.10,-.098,.27],crowd:[-.10,-.12,.25]},{a:{moses:[['play',.4,1.6,'raise',1]]},q:[['whoosh',.5]],c:[1.5,.08,.05,1.25,.05,.04,5]},{...nite,storm:.25})],
  [.28,open('night',{wave:.4,storm:.3,stars:.7},{moses:[.12,-.098,.27],crowd:[-.10,-.12,.25]},{r:{part:7,ground:.5},q:[['rush',0],['rumble',.3]],c:[1.05,0,.02,1.0,0,.05,8]})]];
 v[22]=[[0,open('dawn',{glow:1.1,sunX:.0},{crowd:[0,-.125,.32],moses:[.16,-.09,.24]},{a:{crowd:[['away',.4,9,.0,.42,.058]]},q:[['steps',0],['steps',3]],c:[1.0,0,.02,1.35,0,.03,10]})]];
 v[23]=[[0,open('dawn',{},{chariot:[-.02,-.13,.33],chariot2:[-.02,-.085,.20],crowd:[.0,-.062,.12]},{a:{chariot:[['go',0,4,-.5]],chariot2:[['go',.5,4,-.4]],crowd:[['away',0,8,0,.6,.004]]},q:[['steps',0],['steps',2]],c:[1.05,0,0,1.2,0,0,8]})]];
 v[24]=[[0,open('night',{storm:.3},{pillar:[.0,-.06,.80,1],chariot:[-.03,-.125,.30],chariot2:[.05,-.09,.19]},{a:{chariot:[['shake',1,5]],chariot2:[['shake',1.5,5]]},q:[['rumble',.5]],c:[1.0,0,.06,1.25,0,.03,9]})]];
 v[25]=[[0,open('night',{storm:.35},{chariot:[-.03,-.125,.30],chariot2:[.05,-.09,.19]},{f:{chariot:-1,chariot2:-1},a:{chariot:[['shake',0,5],['reel',.5,2,-1]],chariot2:[['shake',.4,5]]},c:[1.4,-.03,0,1.2,0,0,8]})]];
 v[26]=[[0,open('dawn',{storm:.2},{moses:[.13,-.095,.275],crowd:[-.12,-.10,.2]},{q:[['light',0]],c:[1.2,.05,.03,1.6,.10,.06,8]})]];
 v[27]=[[0,open('dawn',{storm:.2},{moses:[.13,-.095,.275]},{a:{moses:[['play',.3,1.5,'raise',1]]},c:[1.5,.10,.06,1.2,.05,.04,4]})],
  [.22,open('dawn',{storm:.45,wave:.8,part:.55,glow:.8},{chariot:[-.03,-.125,.29],chariot2:[.05,-.09,.19]},{r:{part:5},f:{chariot:-1,chariot2:-1},a:{chariot:[['away',.2,7,-.10]],chariot2:[['away',.6,7,-.12]]},q:[['rush',0]],c:[1.0,0,.04,1.15,0,.0,7]})]];
 v[28]=[[0,open('storm',{part:.10,rain:.3,wave:1,mtn:.2},{chariot:[-.03,-.12,.28],chariot2:[.06,-.09,.19]},{r:{part:2.6},a:{chariot:[['sink',1.2,2,.14]],chariot2:[['sink',.8,2,.12]]},q:[['crash',.3],['rumble',.6]],c:[1.0,0,.03,1.1,0,0,4]})],[.38,{m:'storm',x:{seed:2.1,mtn:.2,ground:0,wave:1,rain:.25,part:0},s:{},r:{storm:6,ground:.8},q:[['crash',0]],c:[1.05,0,.02,1.2,0,-.02,8]}]];
 v[29]=[[0,open('dawn',{},{crowd:[0,-.12,.30],moses:[.14,-.09,.24]},{a:{crowd:[['away',.3,8,0,.5,.05]]},q:[['steps',0]],c:[1.0,0,.03,1.3,0,.03,8]})]];
 v[30]=[[0,shore('dawn',{crowd:[-.05,-.115,.31],moses:[.15,-.095,.25]},{q:[['light',.3]],c:[1.25,0,.05,1.0,0,.02,8]},{glow:1.15,wave:.15,birds:1})]];
 v[31]=[[0,shore('dawn',{crowd:[-.10,-.115,.26],kneel:[.05,-.115,.13],moses:[.15,-.095,.25]},{f:{kneel:1},c:[1.0,0,.03,1.25,.03,.02,9]},{glow:1.2,birds:1})]];
 o['exo.14']=v}
/* ---------- Matthew 28: the stone is rolled away ---------- */
{const v={},T=[.03,-.165,.62],SH=[-.005,-.058,.195],OP=[.175,-.062,.19],X={seed:6.2,mtn:.45,ground:1,inl:1,bloom:1.1,land:'#6b7f3c'};
 const B=(m,x,s,p={})=>({m,x:{...X,...x},s,...p,f:{ruth:1,mary:1,soldier:1,guard:-1,angel:1,jesus:-1,kneelm:1,kneelr:1,...(p.f||{})}}),tomb={tombdoor:T};
 v[1]=[[0,B('night',{stars:.7,glow:.3},{...tomb,rollstone:SH,soldier:[.10,-.105,.21],guard:[-.165,-.105,.21]},{c:[1.0,0,.04,1.2,0,.01,5]})],
  [.42,B('dawn',{glow:.7,stars:.35},{...tomb,rollstone:SH,soldier:[.12,-.105,.21],guard:[.19,-.10,.20],mary:[-.12,-.125,.19],ruth:[-.18,-.12,.185]},{r:{glow:4},a:{mary:[['go',0,4.5,-.22]],ruth:[['go',.4,4.5,-.22]]},c:[1.05,-.03,.0,1.2,-.05,0,7]})]];
 v[2]=[[0,B('dawn',{quake:1,glow:.7},{...tomb,rollstone:SH,soldier:[.12,-.105,.21],guard:[.19,-.10,.20],mary:[-.14,-.125,.19],ruth:[-.20,-.12,.185]},{q:[['rumble',0]],a:{soldier:[['shake',.2,3]],guard:[['shake',.3,3]],rollstone:[['shake',.4,3]]},c:[1.1,0,0,1.2,0,.01,4]})],
  [.30,B('dawn',{glow:1.1},{...tomb,rollstone:SH,angel:[-.005,.07,.20],glory:[-.005,.16,.5],soldier:[.13,-.105,.21],guard:[.20,-.10,.20],mary:[-.15,-.125,.19],ruth:[-.21,-.12,.185]},{a:{angel:[['show',0,.8],['fly',0,2.8,.05,.55]],glory:[['show',0,1.5]]},q:[['light',0]],c:[1.0,0,.12,1.12,0,.04,3.5]})],
  [.66,B('dawn',{glow:1.15,quake:.25},{...tomb,rollstone:OP,angel:[.055,-.075,.215],soldier:[.19,-.105,.20],guard:[.225,-.085,.185],mary:[-.15,-.125,.19],ruth:[-.21,-.12,.185]},{a:{rollstone:[['roll',.2,3,-.18]],angel:[['go',.2,3,-.18]]},q:[['stone',.2],['thud',3]],c:[1.05,.0,.04,1.2,.05,.05,4]})]];
 const wom={mary:[-.13,-.125,.19],ruth:[-.19,-.12,.185]},sat={...tomb,rollstone:OP,angel:[.172,.112,.20]},seat={angel:[['play',0,.01,'sit']]};
 v[3]=[[0,B('dawn',{glow:.8},{...sat},{q:[['light',0]],h:'angel',a:{angel:[['play',0,1.4,'sit',1]]},c:[1.2,.06,.06,1.7,.13,.12,6]})]];
 v[4]=[[0,B('dawn',{glow:.8},{...sat,soldier:[-.02,-.125,.21],guard:[-.15,-.115,.21]},{h:'angel',a:{...seat,soldier:[['shake',0,1.8],['play',1.7,1.3,'fall']],guard:[['shake',0,1.3],['play',1.2,1.3,'fall']]},q:[['thud',2.2],['thud',2.8]],c:[1.15,-.02,0,1.05,0,0,4]})]];
 v[5]=[[0,B('dawn',{glow:.8},{...sat,...wom},{h:'angel',a:seat,c:[1.0,0,.04,1.4,.10,.10,8]})]];
 v[6]=[[0,B('dawn',{glow:.85},{...sat,...wom},{h:'angel',a:seat,q:[['light',.2]],c:[1.2,.06,.07,1.0,0,.04,4]})],[.52,B('dawn',{glow:.85},{...sat,mary:[-.06,-.108,.18],ruth:[-.13,-.112,.18]},{h:'angel',a:{...seat,mary:[['go',0,2.6,-.05]],ruth:[['go',.2,2.6,-.04]]},c:[1.1,-.03,.03,1.75,-.01,.05,6]})]];
 v[7]=[[0,B('dawn',{glow:.8},{...sat,...wom},{h:'angel',a:seat,c:[1.4,.10,.09,1.0,0,.04,11]})]];
 const road=(x,s,p)=>B('dawn',{mtn:.8,inl:0,path:.7,bloom:1.3,glow:1.1,...x},s,p);
 v[8]=[[0,B('dawn',{glow:1.1},{...sat,...wom},{h:'angel',f:{mary:-1,ruth:-1},a:{...seat,mary:[['away',.3,5,-.24,1,0,'walk']],ruth:[['away',0,5,-.24,1,0,'walk']]},q:[['steps',0]],c:[1.15,-.03,0,1.05,-.05,0,4]})],[.55,road({birds:1},{mary:[.03,-.11,.20],ruth:[-.06,-.105,.195]},{a:{mary:[['go',0,3.6,-.40]],ruth:[['go',.1,3.6,-.40]]},q:[['steps',0]],c:[1.15,-.03,0,1.3,0,0,5]})]];
 v[9]=[[0,road({},{mary:[-.10,-.11,.20],ruth:[-.17,-.105,.195],jesus:[.10,-.10,.235]},{a:{jesus:[['go',0,3.4,.26]]},q:[['light',.4]],c:[1.1,0,0,1.3,.02,.01,5]})],[.62,road({glow:1.2},{mary:[-.02,-.11,.20],ruth:[-.12,-.105,.195],jesus:[.10,-.10,.235],glory:[.10,.02,.5]},{a:{mary:[['play',.1,1.8,'down',1]],ruth:[['play',.5,1.8,'down',1]]},c:[1.3,.03,.01,1.55,.05,.02,6]})]];
 v[10]=[[0,road({birds:1,glow:1.2},{mary:[-.02,-.11,.20],ruth:[-.12,-.105,.195],jesus:[.10,-.10,.235]},{a:{mary:[['play',0,.01,'down']],ruth:[['play',0,.01,'down']]},c:[1.55,.06,.02,1.05,0,.03,9]})]];
 o['mat.28']=v}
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
 v[20]=[[0,X({city:C,crowd:[-.09,-.112,.24],horn:[.10,-.108,.15]},{a:{crowd:[['lift',.2,1.4],shake(.4,2.4)],horn:[show(0,.5)]},q:[['whoosh',0],['rumble',1]],c:[1.1,0,.02,1.25,0,.04,5]},{quake:.3})],[.55,X({city:C,crowd:[-.09,-.112,.24]},{a:{city:[shake(0,2.6),['sink',.2,2.4,.16]],crowd:[['lift',0,1.2]]},q:[['crash',.5],['rumble',.7],['stone',1.2]],c:[1.2,0,.05,1.05,0,.02,6]},{quake:1,fog:.55})],[.78,X({ruins:R,soldiers:[.02,-.10,.2]},{a:{ruins:[show(0,.8)],soldiers:[go(-.4,3.4,.9)]},q:[['steps',.2],['steps',1.6]],c:[1.1,0,.03,1.3,.02,0,6]},{fog:.35})]];
 o['jos.6']=v}
 /* The fiery furnace */
 {const X=mk({seed:4.91,room:1,gold:1,mt:'#8a5a3c',ground:0,mtn:0,rain:0},'night'),F1=[.09,-.118,.36],K=[-.16,-.122,.2],v={};
 const fr=(y=0)=>({kneelm:[.02,-.137+y,.12],kneel:[.09,-.142+y,.12],kneelr:[.16,-.137+y,.12]}),st={elijah:[.02,-.135,.175],joseph:[.09,-.138,.18],abraham:[.165,-.135,.18]};
 v[19]=[[0,X({babking:[-.02,-.122,.23],statue:[.15,-.115,.33]},{a:{babking:[shake(.2,2.4)]},c:[1.3,-.02,0,1.7,-.02,.02,7]})],[.6,X({babking:K,fire:[.08,-.145,.28]},{f:{babking:1},a:{babking:[say()],fire:[['show',0,1],['go',0,2.4,0,.4]]},q:[['whoosh',.2]],c:[1.2,0,0,1.35,.04,0,6]})]];
 v[21]=[[0,X({...st,soldier:[-.13,-.12,.21]},{f:{soldier:1},a:{soldier:[go(-.25,2)]},c:[1.2,0,0,1.4,.05,0,5]})],[.7,X({...fr(),soldier:[-.13,-.12,.21],fire:F1},{f:{soldier:1},a:{kneelm:[go(-.18,1.2)],kneel:[go(-.2,1.4)],kneelr:[go(-.22,1.6)],soldier:[['strike',0,1,1]]},q:[['thud',.6],['whoosh',.9]],c:[1.3,.03,0,1.45,.07,0,5]})]];
 v[22]=[[0,X({fire:F1,soldier:[-.13,-.128,.21]},{f:{soldier:1},a:{fire:[['go',0,2,0,.6]]},c:[1.25,0,0,1.4,0,0,5]})],[.55,X({fire:F1,soldier:[-.13,-.128,.21]},{a:{soldier:[['play',.1,1.4,'fall',1]]},q:[['thud',1.2]],c:[1.35,-.05,0,1.4,-.07,0,5]})]];
 v[23]=[[0,X({...fr(),fire:F1},{a:{kneelm:[start(1)],kneel:[start(-1)],kneelr:[start(1)]},q:[['whoosh',.1]],c:[1.4,.06,0,1.8,.08,0,8]})]];
 v[24]=[[0,X({babking:[-.10,-.122,.23],fire:[.13,-.145,.26]},{f:{babking:1},a:{babking:[start(-1),['lift',.6,1.4],say(1.8)]},c:[1.5,-.08,.02,1.6,-.07,.02,8]})]];
 v[25]=[[0,X({babking:K,...st,fire:F1},{f:{babking:1},a:{babking:[say()]},c:[1.3,-.06,0,1.2,0,0,5]})],[.3,X({...st,fire:F1},{f:{elijah:1,joseph:1,abraham:-1},a:{elijah:[go(-.12,4)],joseph:[go(-.10,4)],abraham:[go(.10,4)]},c:[1.4,.06,0,1.6,.09,0,6]})],[.66,X({...st,angel:[-.065,-.12,.23],fire:F1},{f:{angel:1},a:{angel:[show(0,2)]},g:.8,r:{glow:1.2},q:[['light',.1]],c:[1.5,0,.01,1.25,.02,.02,8]})]];
 v[26]=[[0,X({babking:K,fire:F1},{f:{babking:1},a:{babking:[go(-.12,1.8),say(1.9)]},c:[1.3,-.06,0,1.4,-.06,0,6]})],[.6,X({babking:K,...st,fire:[.09,-.118,.26]},{f:{babking:1,elijah:-1,joseph:-1,abraham:-1},a:{fire:[['fade',.5,2.6]],elijah:[go(.12,3)],joseph:[go(.12,3.2)],abraham:[go(.12,3.4)]},q:[['steps',.3]],c:[1.4,.04,0,1.2,0,0,6]})]];
 v[28]=[[0,X({babking:K,...st},{f:{babking:1},a:{babking:[say()]},c:[1.4,-.06,0,1.15,0,0,9]})]];
 o['dan.3']=v}
 /* Daniel and the lions */
 {const X=mk({seed:7.1,room:1,mt:'#56524f',ground:0,mtn:0,rain:0},'night'),L=[.11,-.13,.19],D=[-.06,-.122,.19],v={};
 const PA=mk({seed:7.6,room:1,gold:1,mt:'#8a7760',ground:0,mtn:0},'day'),K0=[-.13,-.122,.21],J0=[.10,-.122,.20];
 v[1]=[[0,PA({persian:[0,-.122,.22],throne:[.0,-.11,.28]},{h:'persian',c:[1.05,0,.04,1.25,0,.02,8]})]];
 v[2]=[[0,PA({persian:K0,crowd:[.12,-.125,.22]},{f:{persian:1},c:[1.1,0,.02,1.2,0,0,5]})],[.45,PA({persian:K0,joseph:J0},{f:{persian:1,joseph:-1},a:{joseph:[go(.3,2.4)]},c:[1.2,.02,0,1.45,.06,0,7]})]];
 v[3]=[[0,PA({persian:K0,joseph:J0},{f:{persian:1,joseph:-1},a:{persian:[say(1,4)]},g:.3,c:[1.3,.02,0,1.5,.03,0,9]})]];
 v[4]=[[0,PA({crowd:[-.09,-.125,.24],joseph:[.14,-.122,.18]},{f:{joseph:1},c:[1.1,0,.02,1.4,-.05,0,9]},{},'evening')]];
 v[5]=[[0,PA({crowd:[0,-.125,.28]},{a:{crowd:[shake(.4,1.6)]},c:[1.3,0,0,1.6,.02,0,8]},{},'evening')]];
 v[6]=[[0,PA({persian:K0,crowd:[.10,-.125,.24]},{f:{persian:1},a:{crowd:[go(.4,3)]},q:[['steps',.2]],c:[1.1,0,.02,1.25,0,0,8]})]];
 v[7]=[[0,PA({persian:K0,crowd:[.10,-.125,.24]},{f:{persian:1},c:[1.4,.07,0,1.2,0,0,10]})]];
 v[8]=[[0,PA({persian:K0,scroll:[.09,-.14,.20]},{f:{persian:1},a:{scroll:[show(0,1.2)]},c:[1.2,0,0,1.4,.03,-.01,8]})]];
 v[9]=[[0,PA({persian:[-.09,-.122,.22],scroll:[.09,-.14,.20]},{f:{persian:1},a:{persian:[bow(1,.4,3)]},q:[['thud',1.6]],c:[1.4,0,0,1.6,0,0,6]})]];
 v[11]=[[0,PA({joseph:[.12,-.122,.20],crowd:[-.11,-.125,.23]},{f:{joseph:1},a:{crowd:[go(-.35,2.6)],joseph:[bow(1,0,6)]},q:[['steps',.2]],c:[1.2,.04,0,1.3,0,0,8]},{gold:.4},'evening')]];
 v[14]=[[0,PA({persian:[0,-.122,.23]},{a:{persian:[start(-1,.3),shake(1,2)]},c:[1.4,0,.02,1.75,0,.03,9]},{},'evening')]];
 v[24]=[[0,PA({persian:K0,crowd:[.10,-.125,.24]},{f:{persian:1},a:{persian:[say(0,3)],crowd:[start(1,.8),shake(1.2,2.4)]},c:[1.3,-.05,0,1.15,0,0,8]})]];
 v[25]=[[0,PA({persian:[-.09,-.122,.22],scroll:[.09,-.14,.20]},{f:{persian:1},a:{persian:[say(0,5)]},c:[1.2,0,0,1.5,-.04,.01,9]})]];
 v[10]=[[0,mk({seed:7.4,room:1,gold:.4,mt:'#8a7760',ground:0,mtn:0},'evening')({joseph:[.0,-.122,.22]},{a:{joseph:[bow(1,1.5,6)]},c:[1.2,0,.04,1.6,0,0,9]})]];
 v[16]=[[0,X({persian:[-.13,-.122,.21],joseph:[.10,-.122,.19]},{f:{persian:1},a:{persian:[say(0,2)],joseph:[go(.25,2.4)]},c:[1.3,-.05,0,1.3,0,0,5]})],[.34,X({joseph:D,lion:L},{f:{lion:-1,joseph:1},a:{joseph:[['go',0,1.3,0,1,.35]],lion:[go(.3,2.6)]},q:[['thud',1.2]],c:[1.1,0,.10,1.35,.02,0,5]})],[.62,X({persian:[0,-.122,.23]},{a:{persian:[say(0,4)]},c:[1.6,0,.02,1.8,0,.02,8]})]];
 v[17]=[[0,mk({seed:7.1,mtn:.3,ground:1,inl:1,dry:.6},'night')({cave:[.05,-.10,.62],rollstone:[.05,-.092,.19],persian:[-.13,-.092,.21]},{f:{persian:1},a:{rollstone:[['roll',0,3.2,.35]]},q:[['stone',.2],['thud',3]],c:[1.15,0,.02,1.35,.01,0,7]})]];
 v[18]=[[0,mk({seed:7.6,room:1,gold:1,mt:'#8a7760',ground:0,mtn:0},'night')({persian:[.0,-.122,.22],lampstand:[.14,-.12,.18]},{a:{persian:[go(-.14,5)]},c:[1.3,0,0,1.5,0,0,9]})]];
 v[19]=[[0,mk({seed:7.1,mtn:.3,ground:1,inl:1,dry:.6},'dawn')({persian:[.04,-.092,.22],cave:[.05,-.10,.62]},{a:{persian:[go(-.4,2.6)]},q:[['steps',.1],['steps',1.3]],c:[1.05,0,.02,1.25,.03,0,7]})]];
 v[20]=[[0,mk({seed:7.1,mtn:.3,ground:1,inl:1,dry:.6},'dawn')({cave:[.05,-.10,.62],persian:[-.06,-.092,.23]},{f:{persian:1},a:{persian:[start(-1),say(.8,4)]},c:[1.4,-.03,0,1.7,-.04,.01,8]})]];
 v[21]=[[0,X({joseph:D,lion:L},{f:{lion:-1,joseph:-1},a:{joseph:[say(.2)]},c:[1.3,0,0,1.6,-.04,0,6]},{},'dawn')]];
 v[22]=[[0,X({joseph:D,lion:L},{f:{lion:-1},c:[1.4,.05,0,1.5,.08,0,4]},{},'dawn')],[.12,X({joseph:[-.15,-.122,.19],angel:[.0,-.107,.23],lion:[.14,-.13,.18]},{f:{angel:1,lion:-1},a:{angel:[show(0,1.6)],lion:[bow(1,1,5)]},g:.6,r:{glow:1},q:[['light',0]],c:[1.2,.03,.03,1.4,.05,0,8]},{},'dawn')]];
 v[23]=[[0,X({persian:[-.13,-.122,.21],joseph:[.08,-.122,.19]},{f:{persian:1,joseph:-1},a:{persian:[['lift',0,1.6],say(1.6)],joseph:[['go',1,3,0,1,-.12]]},g:.3,c:[1.4,-.05,0,1.3,0,.02,7]},{},'dawn')]];
 o['dan.6']=v}
 /* Jonah */
 {const X=mk({seed:6.37,mtn:.22,ground:0},'storm'),S=[0,-.05,.36],R={wave:1,rain:.9,storm:.9,cloud:1},v={},u={};
 v[3]=[[0,mk({seed:6.2,mtn:.3,ground:.94,inl:0,dry:.3,land:'#b9a172',cloud:.3},'day')({ship:[.10,-.05,.26],prophet:[-.10,-.10,.2]},{f:{prophet:1},a:{prophet:[go(-.3,3.4)]},q:[['steps',.2]],c:[1.1,-.04,0,1.3,-.02,0,8]})]];
 v[4]=[[0,X({ship:S},{q:[['whoosh',.2]],r:{wave:2.4,storm:2,rain:2.4},c:[1,0,.08,1.0,0,.02,6]},R)],[.6,X({ship:S},{a:{ship:[shake(.2,4)]},q:[['rush',0],['crash',1]],c:[1.5,.04,0,1.25,0,0,7]},R)]];
 v[5]=[[0,X({ship:S},{a:{ship:[shake(.2,3)]},c:[1.5,0,.02,1.6,.02,.02,5]},R)],[.4,X({ship:S,pots:[.15,-.12,.09]},{a:{pots:[['toss',.1,1.4,-.12,.05,.14],['sink',1.5,1.6,.08]]},q:[['rush',1.4],['rush',2]],c:[1.3,0,0,1.3,0,0,6]},R)]];
 v[12]=[[0,X({ship:S,prophet:[-.0,.0,.10]},{on:'ship',a:{prophet:[say(0,4)]},c:[2.0,0,.05,1.8,0,.04,8]},R)]];
 v[13]=[[0,X({ship:S},{a:{ship:[['go',0,6,-.10]]},q:[['rush',.5],['crash',2.4]],c:[1.2,-.05,0,1.3,0,0,8]},R)]];
 v[15]=[[0,X({ship:S,man:[.13,-.10,.12]},{a:{man:[['toss',.1,1.6,-.12,.10,.16],['sink',1.8,2.4,.10]]},q:[['rush',1.6]],c:[1.3,.03,.02,1.5,.07,0,5]},R)],[.62,X({ship:S},{r:{wave:1.6,rain:.8,storm:1,cloud:2},g:.4,c:[1.2,0,.03,1.0,0,.05,8]},{wave:.03,rain:0,storm:0,cloud:.3},'dawn')]];
 v[17]=[[0,mk({seed:6.37,wave:.1},'deep')({man:[.02,.02,.13],fish:[-.03,-.10,.44]},{a:{man:[['go',0,4,.02,1,.2],['fade',3.4,.8]],fish:[go(.6,3.8)]},q:[['rush',2.8]],c:[1.0,0,.03,1.25,0,0,6]})],[.5,mk({seed:6.37,wave:.1},'deep')({fish:[.02,-.10,.44]},{a:{fish:[['away',1.5,8,-.5]]},c:[1.3,0,0,1.0,0,.02,9]})]];
 u[10]=[[0,mk({seed:7.1},'deep')({fish:[0,-.1,.44]},{g:.5,c:[1.1,0,0,1.2,0,0,4]})],[.5,mk({seed:6.2,mtn:.4,ground:.94,inl:0,dry:.4,land:'#c2a878',cloud:.3},'dawn')({prophet:[.04,-.10,.21]},{a:{prophet:[['fly',0,1.4,-.3,.05],start(1,1.5)]},q:[['rush',.1],['thud',1.4]],c:[1.05,0,.03,1.4,.03,0,6]})]];
 o['jon.1']=v;o['jon.2']=u}
 /* The night of the birth */
 {const I=mk({seed:9.49,room:1,mt:'#7a5f42',ground:0,mtn:0},'night'),Y=mk({seed:3.6,mtn:.55,ground:1,inl:1,bloom:.5,land:'#4c5636',disk:0,cloud:.2,stars:1},'night'),SH=[-.10,-.09,.21],FL=[.12,-.10,.17],v={};
 v[4]=[[0,Y({jerusalem:[0,-.085,.5],joseph:[-.08,-.095,.2],donkey:[.07,-.10,.18],mary:[.17,-.095,.18]},{a:{joseph:[go(-.45,4.4)],donkey:[go(-.45,4.4)],mary:[go(-.45,4.4)]},q:[['steps',.2],['steps',2]],c:[1.0,0,.03,1.2,0,0,9]},{},'evening')]];
 v[7]=[[0,I({mary:[-.05,-.122,.2],joseph:[-.16,-.122,.21],donkey:[.17,-.13,.15]},{f:{joseph:1,mary:1},c:[1.1,0,.02,1.3,-.03,0,5]})],[.42,I({mary:[-.05,-.122,.2],joseph:[-.16,-.122,.21],manger:[.09,-.148,.14],donkey:[.19,-.13,.14]},{f:{joseph:1,mary:1},a:{manger:[show(0,1.6)],mary:[['play',.8,2,'down',1]]},g:.3,c:[1.3,0,0,1.8,.05,-.01,9]})]];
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
 v[35]=[[0,X({boat:[.10,-.05,.2],jesus:[-.11,-.10,.21]},{f:{jesus:1},a:{jesus:[say()]},c:[1.3,-.05,0,1.5,-.06,0,7]},{ground:.94,inl:0,dry:.2,land:'#8a8a55',cloud:.3},'evening')]];
 v[36]=[[0,X({boat:B},{a:{boat:[['go',0,7,-.14,1.15]]},c:[1.2,-.04,0,1.05,0,.02,9]},{wave:.15,cloud:.4},'evening')]];
 v[37]=[[0,X({boat:B},{r:{wave:2.4,storm:2,rain:2.2},q:[['whoosh',.1],['rumble',1.2]],c:[1.0,0,.08,1.15,0,.02,5]},R)],[.5,X({boat:B},{a:{boat:[shake(0,4)]},q:[['rush',0],['crash',1.2]],c:[1.5,.03,0,1.35,0,0,6]},R)]];
 v[38]=[[0,X({boat:B},{a:{boat:[shake(0,3)]},c:[1.9,.05,.02,1.8,.05,.02,5]},R)],[.5,X({boat:B,peter:[-.04,.015,.11]},{f:{peter:1},h:'boat',a:{peter:[say(0,4),shake(.4,3)]},q:[['rush',.6]],c:[1.7,0,.04,1.8,0,.04,6]},R)]];
 v[39]=[[0,X({boat:B,jesus:J},{on:'boat',h:'boat',a:{jesus:[show(0,.8)]},c:[1.6,0,.04,1.9,.01,.06,4]},R)],[.32,X({boat:B,jesus:J},{on:'boat',h:'boat',a:{jesus:[say(0,3.4),['lift',.1,1.8]]},c:[1.9,.01,.06,1.7,.01,.05,5]},R)],[.66,X({boat:B,jesus:J},{on:'boat',h:'boat',r:{wave:1.8,rain:.7,storm:.9,cloud:2.2,glow:2},g:.5,q:[['light',.6]],c:[1.6,0,.05,1.0,0,.05,9]},{wave:.01,rain:0,storm:0,cloud:.2},'dawn')]];
 v[40]=[[0,X({boat:B,jesus:J},{on:'boat',h:'boat',a:{jesus:[say(0,4)]},c:[1.9,.02,.06,1.8,.02,.06,7]},{wave:.02,cloud:.25},'dawn')]];
 v[41]=[[0,X({boat:B,jesus:J},{on:'boat',h:'boat',g:.4,c:[1.6,0,.04,1.0,0,.06,10]},{wave:.02,cloud:.25,birds:1},'dawn')]];
 o['mrk.4']=v}
 /* Walking on the water */
 {const X=mk({seed:.53,mtn:.22,ground:0,disk:0},'night'),B=[-.13,-.05,.26],R={wave:.5,storm:.4,cloud:.6},J=[.12,-.09,.21],P=[-.02,-.10,.19],v={};
 v[24]=[[0,X({boat:[0,-.05,.28]},{a:{boat:[shake(.4,4)]},q:[['whoosh',.2],['rush',1.4]],c:[1.2,0,.05,1.4,0,0,7]},{...R,wave:.9})]];
 v[25]=[[0,X({boat:B},{c:[1.2,-.08,0,1.1,0,0,4]},R)],[.36,X({boat:B,jesus:J},{a:{jesus:[['go',0,6,.16,.45,.035],show(0,1.6)]},f:{jesus:-1},g:.35,q:[['light',.2]],c:[1.1,0,.02,1.35,.05,.01,8]},R)]];
 v[26]=[[0,X({boat:[-.05,-.05,.28],peter:[-.10,.01,.10]},{on:'boat',h:'boat',f:{peter:1},a:{boat:[shake(.2,2)],peter:[start(-1,.2),shake(.8,3)]},c:[1.7,-.05,.03,1.8,-.06,.03,7]},R)]];
 v[27]=[[0,X({boat:B,jesus:J},{f:{jesus:-1},a:{jesus:[say(0,4)]},g:.3,c:[1.6,.08,.01,1.9,.11,.02,8]},R)]];
 v[28]=[[0,X({boat:[-.05,-.05,.28],peter:[-.02,.01,.11]},{on:'boat',h:'boat',f:{peter:1},a:{peter:[say(0,4)]},c:[1.8,-.02,.04,1.9,-.01,.05,7]},R)]];
 v[29]=[[0,X({boat:B,jesus:J},{f:{jesus:-1},a:{jesus:[say(0,1.8),['lift',0,1.6]]},c:[1.9,.11,.02,1.7,.09,.02,4]},R)],[.3,X({boat:B,peter:P,jesus:J},{f:{jesus:-1,peter:1},a:{peter:[['go',0,3.8,-.10,.8,.05]]},q:[['rush',.6]],c:[1.2,-.02,0,1.4,.03,0,7]},{...R,wave:.25})]];
 v[30]=[[0,X({boat:B,peter:P,jesus:J},{f:{jesus:-1,peter:-1},a:{peter:[start(-1,.3),shake(1,2)]},q:[['whoosh',0],['rumble',.7]],c:[1.4,0,0,1.6,-.01,0,4]},{...R,wave:.8,storm:.8})],[.42,X({boat:B,peter:[-.02,-.145,.19],jesus:J},{f:{jesus:-1,peter:1},a:{peter:[['fly',0,2.6,0,.045],shake(.4,3)]},q:[['rush',.2]],c:[1.6,0,0,1.8,.01,-.01,6]},{...R,wave:.8,storm:.8})]];
 v[31]=[[0,X({boat:B,peter:P,jesus:[.05,-.09,.21]},{f:{jesus:-1,peter:1},a:{jesus:[['go',0,1.1,.07],['strike',.6,1,-1]],peter:[['fly',.9,1.8,0,-.045]]},q:[['light',.8]],g:.4,c:[1.8,.02,0,1.8,.02,.01,5]},{...R,wave:.4})],[.5,X({boat:B,peter:P,jesus:[.05,-.09,.21]},{f:{jesus:-1,peter:1},a:{jesus:[say(0,3.6)],peter:[bow(1,.4,5)]},g:.4,c:[2.0,.03,.02,2.1,.03,.02,7]},{...R,wave:.3})]];
 v[32]=[[0,X({boat:[0,-.05,.3],jesus:[.03,.015,.12],peter:[-.05,.01,.11]},{on:'boat',h:'boat',r:{wave:1.6,storm:1,cloud:2},c:[1.5,0,.04,1.1,0,.03,7]},{wave:.02,storm:0,cloud:.15,stars:1})]];
 v[33]=[[0,X({boat:[0,-.05,.3],jesus:[.03,.015,.12],peter:[-.05,.01,.11]},{on:'boat',h:'boat',f:{peter:1,jesus:-1},g:.5,a:{peter:[bow(1,.4,6)]},c:[1.5,0,.04,1.9,0,.05,9]},{wave:.02,storm:0,cloud:.15,stars:1},'dawn')]];
 o['mat.14']=v}
 /* The cross */
 {const X=mk({seed:10.07,mtn:.25,ground:1,inl:1,dry:1,land:'#8a7358',mt:'#6d6058',wave:0},'evening'),C=[0,-.11,.56],W=[-.12,-.094,.19],v={};
 v[33]=[[0,X({crosses:C,soldiers:[.10,-.10,.19],woman:W},{a:{crosses:[show(0,2.6)],soldiers:[go(-.4,3.6)]},q:[['steps',.1],['steps',1.6]],c:[1.0,0,.08,1.1,0,.05,8]},{cloud:.7})]];
 v[34]=[[0,X({crosses:C,woman:W},{g:.4,c:[1.3,0,.14,1.5,0,.16,7]},{cloud:.7})],[.62,X({crosses:C,soldiers:[.06,-.10,.21]},{a:{soldiers:[bow(1,.3,5)]},c:[1.3,.05,.0,1.4,.06,0,6]},{cloud:.7})]];
 v[35]=[[0,X({crosses:C,crowd:[-.02,-.115,.26]},{c:[1.0,0,.05,1.2,0,.02,6]},{cloud:.8})],[.32,X({crosses:C,priest:[.10,-.092,.21],crowd:[-.10,-.112,.22]},{f:{priest:-1},a:{priest:[say(0,4)]},c:[1.4,.05,0,1.6,.08,0,8]},{cloud:.8})]];
 v[42]=[[0,X({crosses:C},{c:[1.4,-.05,.13,1.6,-.04,.15,8]},{cloud:.85})]];
 v[43]=[[0,X({crosses:C},{g:.7,r:{glow:1.5},c:[1.6,0,.16,1.35,0,.13,9]},{cloud:.6})]];
 v[44]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{r:{cloud:1.2},q:[['rumble',.6]],c:[1.2,0,.08,1.0,0,.06,8]},{cloud:1,storm:.35,disk:0,stars:0,sunY:.9},'night')]];
 v[45]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{c:[1.1,0,.10,1.0,0,.08,4]},{cloud:1,storm:.35,disk:0,stars:0,sunY:.9},'night')],[.45,mk({seed:9,room:1,gold:.7,mt:'#8d7a5c',ground:0,mtn:0},'night')({priest:[-.12,-.122,.2],lampstand:[.13,-.12,.2]},{f:{priest:1},a:{priest:[start(-1,.4),shake(.6,3)]},q:[['crash',.2],['rumble',.5]],c:[1.2,0,.03,1.3,0,.02,6]},{quake:.8})]];
 v[46]=[[0,X({crosses:C,woman:W,family:[.11,-.10,.19]},{g:.3,c:[1.3,0,.13,1.5,0,.16,6]},{cloud:1,storm:.2,disk:0,stars:0,sunY:.9},'night')],[.72,X({crosses:C,woman:W,family:[.11,-.10,.19]},{a:{woman:[bow(1,.5,6)]},c:[1.4,0,.14,1.0,0,.08,9]},{cloud:.9,disk:0,stars:0,sunY:.9},'night')]];
 v[47]=[[0,X({crosses:C,soldier:[.04,-.092,.23]},{f:{soldier:-1},a:{soldier:[bow(-1,.4,4),say(3)]},g:.4,c:[1.3,.02,.04,1.6,.03,.02,8]},{cloud:.6},'dawn')]];
 o['luk.23']=v}
}
return o})();
/* The word each later beat waits for, counted from 0, where the word order differs from the King James. */
const CUES={'1sa.17.34':{ig:[13],ha:[13],yo:[16],sw:[12],tw:[10],ee:[13],ln:[15],lg:[13],sn:[12],ny:[12],ki:[13],luo:[11],om:[12],fr:[13],es:[15],pt:[14],de:[12],it:[14],ru:[11],vi:[14],tl:[17],hi:[18],ar:[8]},
 '1sa.17.35':{ig:[23],ha:[25],yo:[21],sw:[8],tw:[20],ee:[18],ln:[13],lg:[13],sn:[7],ny:[12],ki:[8],luo:[11],om:[16],fr:[19],es:[18],pt:[18],de:[21],it:[19],ru:[20],vi:[12],tl:[15],hi:[23],ar:[6]},
 '1sa.17.39':{ig:[29],ha:[25],yo:[27],sw:[19],tw:[29],ee:[34],ln:[35],lg:[19],sn:[17],ny:[16],ki:[19],luo:[17],om:[19],fr:[22],es:[21],pt:[21],de:[24],it:[24],ru:[20],vi:[30],tl:[25],hi:[34],ar:[16]},
 '1sa.17.40':{ig:[30],ha:[26],yo:[28],sw:[27],tw:[27],ee:[29],ln:[33],lg:[22],sn:[19],ny:[24],ki:[23],luo:[22],om:[20],fr:[31],es:[34],pt:[35],de:[35],it:[32],ru:[34],vi:[29],tl:[42],hi:[28],ar:[19]},
 '1sa.17.42':{ig:[8],ha:[10],yo:[10],sw:[3],tw:[4],ee:[5],ln:[8],lg:[3],sn:[4],ny:[3],ki:[3],luo:[3],om:[4],fr:[7],es:[12],pt:[9],de:[9],it:[7],ru:[6],vi:[4],tl:[9],hi:[9],ar:[5]},
 '1sa.17.45':{ig:[20],ha:[23],yo:[16],sw:[15],tw:[17],ee:[19],ln:[23],lg:[10],sn:[11],ny:[14],ki:[17],luo:[11],om:[15],fr:[17],es:[15],pt:[15],de:[15],it:[18],ru:[14],vi:[15],tl:[26],hi:[22],ar:[9]},
 '1sa.17.48':{ig:[8],ha:[10],yo:[9],sw:[6],tw:[7],ee:[9],ln:[10],lg:[7],sn:[6],ny:[6],ki:[7],luo:[7],om:[6],fr:[13],es:[14],pt:[14],de:[13],it:[14],ru:[10],vi:[10],tl:[19],hi:[13],ar:[8]},
 '1sa.17.49':{ig:[4,8,16,22],ha:[9,12,20,27],yo:[6,10,25,32],sw:[8,11,19,25],tw:[8,9,27,31],ee:[7,9,25,31],ln:[10,13,31,35],lg:[12,15,16,20],sn:[6,7,11,15],ny:[6,10,15,20],ki:[7,9,14,19],luo:[6,7,17,23],om:[6,8,14,20],fr:[7,11,23,32],es:[8,13,25,33],pt:[7,11,22,29],de:[8,12,22,29],it:[5,9,20,27],ru:[7,11,20,27],vi:[6,10,19,25],tl:[10,16,25,33],hi:[4,8,23,28],ar:[5,6,14,18]},
 '1sa.17.51':{ig:[7,22],ha:[8,19],yo:[8,37],sw:[11,26],tw:[4,19],ee:[8,22],ln:[17,35],lg:[7,17],sn:[5,17],ny:[7,17],ki:[5,25],luo:[4,16],om:[5,21],fr:[6,22],es:[8,25],pt:[8,25],de:[7,26],it:[7,22],ru:[7,22],vi:[9,24],tl:[9,27],hi:[10,29],ar:[5,14]},
 'exo.14.8':{ig:[13],ha:[10],yo:[15],sw:[13],tw:[11],ee:[11],ln:[15],lg:[19],sn:[9],ny:[10],ki:[22],luo:[15],om:[17],fr:[14],es:[17],pt:[17],de:[17],it:[15],ru:[13],vi:[14],tl:[20],hi:[23],ar:[11]},
 'exo.14.9':{ig:[23],ha:[15],yo:[16],sw:[17],tw:[8],ee:[16],ln:[23],lg:[15],sn:[9],ny:[17],ki:[21],luo:[12],om:[11],fr:[17],es:[21],pt:[18],de:[12],it:[20],ru:[17],vi:[18],tl:[26],hi:[16],ar:[10]},
 'exo.14.19':{ig:[20],ha:[14],yo:[19],sw:[15],tw:[15],ee:[10],ln:[15],lg:[12],sn:[13],ny:[17],ki:[17],luo:[15],om:[16],fr:[14],es:[20],pt:[18],de:[18],it:[18],ru:[12],vi:[18],tl:[18],hi:[13],ar:[9]},
 'exo.14.21':{ig:[9],ha:[7],yo:[10],sw:[8],tw:[8],ee:[10],ln:[10],lg:[7],sn:[7],ny:[7],ki:[7],luo:[6],om:[6],fr:[7],es:[8],pt:[8],de:[9],it:[8],ru:[7],vi:[7],tl:[11],hi:[8],ar:[5]},
 'exo.14.27':{ig:[7],ha:[9],yo:[8],sw:[7],tw:[3],ee:[3],ln:[9],lg:[6],sn:[6],ny:[6],ki:[7],luo:[6],om:[6],fr:[7],es:[8],pt:[8],de:[9],it:[8],ru:[7],vi:[8],tl:[9],hi:[7],ar:[5]},
 'exo.14.28':{ig:[23],ha:[18],yo:[24],sw:[16],tw:[16],ee:[25],ln:[23],lg:[12],sn:[11],ny:[15],ki:[23],luo:[20],om:[21],fr:[24],es:[25],pt:[24],de:[14],it:[19],ru:[16],vi:[22],tl:[30],hi:[24],ar:[13]},
 'mat.28.1':{ig:[10],ha:[10],yo:[11],sw:[10],tw:[5],ee:[14],ln:[13],lg:[11],sn:[7],ny:[10],ki:[10],luo:[8],om:[6],fr:[11],es:[14],pt:[15],de:[13],it:[13],ru:[9],vi:[13],tl:[15],hi:[13],ar:[6]},
 'mat.28.2':{ig:[7,15],ha:[7,18],yo:[14,21],sw:[7,15],tw:[4,10],ee:[4,16],ln:[5,14],lg:[8,15],sn:[4,9],ny:[3,10],ki:[7,17],luo:[4,13],om:[1,8],fr:[10,18],es:[8,18],pt:[7,15],de:[7,16],it:[7,15],ru:[5,11],vi:[7,17],tl:[5,15],hi:[6,16],ar:[4,10]},
 'mat.28.6':{ig:[12],ha:[9],yo:[14],sw:[8],tw:[8],ee:[15],ln:[11],lg:[9],sn:[5],ny:[7],ki:[7],luo:[6],om:[9],fr:[11],es:[8],pt:[10],de:[11],it:[10],ru:[9],vi:[14],tl:[10],hi:[18],ar:[7]},
 'mat.28.8':{ig:[10],ha:[14],yo:[12],sw:[15],tw:[16],ee:[12],ln:[11],lg:[19],sn:[10],ny:[13],ki:[11],luo:[15],om:[12],fr:[12],es:[14],pt:[11],de:[14],it:[11],ru:[11],vi:[16],tl:[15],hi:[11],ar:[7]},
 'mat.28.9':{ig:[8],ha:[11],yo:[14],sw:[9],tw:[14],ee:[12],ln:[14],lg:[12],sn:[6],ny:[6],ki:[9],luo:[9],om:[9],fr:[18],es:[9],pt:[11],de:[13],it:[9],ru:[15],vi:[16],tl:[10],hi:[11],ar:[11]},
 'gen.7.11':{en:[18],yo:[12],ig:[14],ha:[16],sw:[17],tw:[19],ee:[16],ln:[18],lg:[14],sn:[10],ny:[12],ki:[17],luo:[13],om:[15],fr:[16],es:[17],pt:[15],de:[13],it:[14],ru:[12],ar:[19],hi:[11],vi:[12],tl:[18]},
 'gen.7.16':{en:[18],yo:[12],ig:[20],ha:[20],sw:[19],tw:[25],ee:[17],ln:[21],lg:[13],sn:[11],ny:[10],ki:[22],luo:[15],om:[15],fr:[15],es:[16],pt:[16],de:[18],it:[12],ru:[13],ar:[11],hi:[26],vi:[21],tl:[20]},
 'gen.7.17':{en:[13],yo:[19],ig:[13],ha:[16],sw:[11],tw:[7],ee:[10],ln:[8],lg:[11],sn:[7],ny:[10],ki:[19],luo:[13],om:[13],fr:[14],es:[13],pt:[13],de:[14],it:[17],ru:[10],ar:[10],hi:[11],vi:[8],tl:[21]},
 'gen.8.9':{en:[12],yo:[17],ig:[9],ha:[13],sw:[16],tw:[6],ee:[12],ln:[10],lg:[8],sn:[7],ny:[12],ki:[13],luo:[9],om:[13],fr:[14],es:[12],pt:[12],de:[11],it:[12],ru:[9],ar:[5],hi:[18],vi:[11],tl:[12]},
 'gen.8.10':{en:[7],yo:[8],ig:[4],ha:[5],sw:[5],tw:[3],ee:[5],ln:[3],lg:[4],sn:[4],ny:[7],ki:[5],luo:[5],om:[4],fr:[6],es:[6],pt:[6],de:[7],it:[5],ru:[6],ar:[5],hi:[4],vi:[6],tl:[7]},
 'exo.3.2':{en:[6,21],yo:[5,15],ig:[7,16],ha:[4,15],sw:[4,12],tw:[2,17],ee:[4,20],ln:[1,19],lg:[3,11],sn:[1,9],ny:[4,10],ki:[2,13],luo:[4,13],om:[3,11],fr:[3,14],es:[6,16],pt:[6,16],de:[5,14],it:[3,15],ru:[5,12],ar:[4,9],hi:[1,18],vi:[5,16],tl:[5,23]},
 'exo.3.4':{en:[11,26],yo:[13,23],ig:[12,22],ha:[10,23],sw:[6,18],tw:[7,20],ee:[10,24],ln:[10,26],lg:[7,19],sn:[8,19],ny:[7,15],ki:[7,18],luo:[9,22],om:[8,18],fr:[7,18],es:[7,19],pt:[8,19],de:[8,20],it:[10,21],ru:[6,18],ar:[6,14],hi:[13,22],vi:[8,22],tl:[8,24]},
 'exo.3.6':{en:[23],yo:[21],ig:[18],ha:[20],sw:[18],tw:[12],ee:[15],ln:[20],lg:[22],sn:[12],ny:[18],ki:[20],luo:[17],om:[14],fr:[21],es:[18],pt:[18],de:[19],it:[16],ru:[13],ar:[11],hi:[19],vi:[29],tl:[23]},
 'jos.6.13':{en:[18],yo:[16],ig:[17],ha:[13],sw:[14],tw:[20],ee:[15],ln:[14],lg:[7],sn:[13],ny:[17],ki:[14],luo:[17],om:[9],fr:[14],es:[18],pt:[18],de:[13],it:[13],ru:[10],ar:[9],hi:[14],vi:[17],tl:[24]},
 'jos.6.15':{en:[19],yo:[15],ig:[11],ha:[10],sw:[12],tw:[10],ee:[12],ln:[14],lg:[11],sn:[6],ny:[5],ki:[8],luo:[9],om:[8],fr:[16],es:[14],pt:[9],de:[15],it:[10],ru:[8],ar:[11],hi:[10],vi:[17],tl:[12]},
 'jos.6.16':{en:[16],yo:[9],ig:[22],ha:[9],sw:[10],tw:[15],ee:[15],ln:[11],lg:[8],sn:[5],ny:[9],ki:[9],luo:[13],om:[6],fr:[10],es:[11],pt:[10],de:[9],it:[9],ru:[7],ar:[12],hi:[7],vi:[9],tl:[12]},
 'jos.6.20':{en:[33,39],yo:[28,34],ig:[22,37],ha:[17,21],sw:[15,17],tw:[13,28],ee:[17,29],ln:[20,26],lg:[17,27],sn:[10,21],ny:[8,15],ki:[15,18],luo:[18,23],om:[15,20],fr:[25,29],es:[31,37],pt:[29,34],de:[25,30],it:[27,31],ru:[15,22],ar:[15,19],hi:[10,16],vi:[23,29],tl:[31,46]},
 'dan.3.19':{en:[22],yo:[16],ig:[20],ha:[15],sw:[17],tw:[13],ee:[18],ln:[12],lg:[18],sn:[10],ny:[12],ki:[19],luo:[15],om:[13],fr:[26],es:[20],pt:[22],de:[15],it:[22],ru:[14],ar:[15],hi:[18],vi:[15],tl:[26]},
 'dan.3.21':{en:[17],yo:[15],ig:[28],ha:[17],sw:[20],tw:[17],ee:[18],ln:[28],lg:[21],sn:[12],ny:[12],ki:[17],luo:[13],om:[17],fr:[15],es:[17],pt:[15],de:[13],it:[21],ru:[19],ar:[10],hi:[15],vi:[20],tl:[22]},
 'dan.3.22':{en:[12],yo:[13],ig:[14],ha:[14],sw:[14],tw:[16],ee:[16],ln:[13],lg:[12],sn:[11],ny:[11],ki:[12],luo:[9],om:[14],fr:[13],es:[15],pt:[15],de:[17],it:[13],ru:[11],ar:[10],hi:[10],vi:[15],tl:[13]},
 'dan.3.25':{en:[10,22],yo:[10,21],ig:[12,29],ha:[9,25],sw:[10,13],tw:[10,21],ee:[9,25],ln:[14,29],lg:[9,19],sn:[9,14],ny:[8,10],ki:[13,19],luo:[4,20],om:[10,13],fr:[12,24],es:[12,25],pt:[9,20],de:[13,17],it:[11,21],ru:[10,17],ar:[9,15],hi:[4,29],vi:[12,20],tl:[14,24]},
 'dan.3.26':{en:[32],yo:[24],ig:[27],ha:[27],sw:[25],tw:[28],ee:[28],ln:[29],lg:[27],sn:[21],ny:[22],ki:[25],luo:[24],om:[25],fr:[27],es:[27],pt:[21],de:[25],it:[24],ru:[20],ar:[18],hi:[28],vi:[32],tl:[30]},
 'dan.6.16':{en:[8,16],yo:[9,16],ig:[4,11],ha:[13,18],sw:[7,14],tw:[6,14],ee:[5,17],ln:[7,15],lg:[5,9],sn:[3,8],ny:[7,12],ki:[5,13],luo:[4,12],om:[10,12],fr:[8,17],es:[8,16],pt:[7,14],de:[8,18],it:[9,15],ru:[6,11],ar:[5,9],hi:[10,17],vi:[7,15],tl:[10,18]},
 'dan.6.22':{en:[3],yo:[2],ig:[2],ha:[5],sw:[5],tw:[2],ee:[2],ln:[3],lg:[5],sn:[5],ny:[5],ki:[5],luo:[3],om:[2],fr:[3],es:[6],pt:[5],de:[6],it:[4],ru:[2],ar:[1],hi:[2],vi:[5],tl:[2]},
 'jon.1.4':{en:[20],yo:[17],ig:[17],ha:[14],sw:[11],tw:[15],ee:[22],ln:[15],lg:[9],sn:[11],ny:[11],ki:[12],luo:[12],om:[12],fr:[19],es:[19],pt:[18],de:[20],it:[16],ru:[13],ar:[11],hi:[16],vi:[15],tl:[19]},
 'jon.1.5':{en:[12],yo:[13],ig:[11],ha:[12],sw:[10],tw:[12],ee:[19],ln:[11],lg:[11],sn:[11],ny:[12],ki:[10],luo:[15],om:[14],fr:[9],es:[12],pt:[12],de:[12],it:[10],ru:[9],ar:[7],hi:[13],vi:[13],tl:[15]},
 'jon.1.15':{en:[12],yo:[12],ig:[11],ha:[11],sw:[7],tw:[10],ee:[10],ln:[13],lg:[10],sn:[5],ny:[5],ki:[4],luo:[7],om:[7],fr:[10],es:[9],pt:[9],de:[9],it:[8],ru:[8],ar:[6],hi:[9],vi:[7],tl:[10]},
 'jon.1.17':{en:[12],yo:[11],ig:[12],ha:[11],sw:[6],tw:[8],ee:[7],ln:[8],lg:[8],sn:[8],ny:[8],ki:[8],luo:[9],om:[10],fr:[9],es:[11],pt:[13],de:[10],it:[10],ru:[7],ar:[7],hi:[12],vi:[11],tl:[12]},
 'jon.2.10':{en:[7],yo:[6],ig:[8],ha:[5],sw:[5],tw:[6],ee:[7],ln:[2],lg:[5],sn:[4],ny:[5],ki:[2],luo:[6],om:[4],fr:[4],pt:[6],de:[6],it:[2],ru:[4],ar:[2],hi:[8],vi:[7],tl:[7]},
 'luk.2.7':{en:[13],yo:[12],ig:[15],ha:[14],sw:[11],tw:[9],ee:[13],ln:[17],lg:[8],sn:[9],ny:[6],ki:[9],luo:[12],om:[10],fr:[14],es:[11],pt:[12],de:[11],it:[12],ru:[8],ar:[7],hi:[15],vi:[11],tl:[16]},
 'luk.2.9':{en:[10],yo:[6],ig:[9],ha:[8],sw:[6],tw:[6],ee:[9],ln:[6],lg:[5],sn:[4],ny:[6],ki:[4],luo:[6],om:[4],fr:[8],es:[10],pt:[7],de:[8],it:[6],ru:[5],ar:[5],hi:[9],vi:[8],tl:[10]},
 'luk.2.15':{en:[15],yo:[15],ig:[9],ha:[9],sw:[8],tw:[8],ee:[9],ln:[10],lg:[7],sn:[7],ny:[3],ki:[7],luo:[8],om:[11],fr:[10],es:[12],pt:[12],de:[9],it:[15],ru:[7],ar:[6],hi:[6],vi:[10],tl:[11]},
 'luk.2.16':{en:[5],yo:[4],ig:[3],ha:[5],sw:[4],tw:[4],ee:[6],ln:[7],lg:[4],sn:[7],ny:[4],ki:[5],luo:[4],om:[6],fr:[5],es:[3],pt:[3],de:[7],it:[4],ru:[2],ar:[2],hi:[10],vi:[7],tl:[4]},
 'mrk.4.37':{en:[8],yo:[6],ig:[6],ha:[7],sw:[4],tw:[6],ee:[12],ln:[6],lg:[6],sn:[3],ny:[3],ki:[8],luo:[4],om:[5],fr:[5],es:[8],pt:[7],de:[7],it:[8],ru:[4],ar:[4],hi:[8],vi:[7],tl:[7]},
 'mrk.4.38':{en:[14],yo:[11],ig:[20],ha:[14],sw:[9],tw:[20],ee:[24],ln:[22],lg:[18],sn:[12],ny:[11],ki:[13],luo:[13],om:[14],fr:[13],es:[10],pt:[10],de:[12],it:[15],ru:[12],ar:[10],hi:[18],vi:[11],tl:[13]},
 'mrk.4.39':{en:[7,15],yo:[8,16],ig:[10,11],ha:[7,15],sw:[7,10],tw:[4,11],ee:[7,17],ln:[10,14],lg:[6,8],sn:[7,8],ny:[7,10],ki:[3,12],luo:[8,11],om:[8,11],fr:[6,13],es:[5,12],pt:[7,13],de:[8,16],it:[3,12],ru:[8,10],ar:[5,7],hi:[13,19],vi:[4,14],tl:[7,14]},
 'mat.14.25':{en:[8],yo:[5],ig:[12],ha:[6],sw:[7],tw:[6],ee:[9],ln:[6],lg:[6],sn:[6],ny:[4],ki:[7],luo:[5],om:[5],fr:[7],es:[8],pt:[6],de:[6],it:[6],ru:[5],ar:[5],hi:[5],vi:[6],tl:[7]},
 'mat.14.29':{en:[4],yo:[5],ig:[4],ha:[3],sw:[3],tw:[5],ee:[5],ln:[7],lg:[3],sn:[3],ny:[3],ki:[4],luo:[3],om:[3],fr:[4],es:[4],pt:[4],de:[5],it:[4],ru:[4],ar:[2],hi:[5],vi:[6],tl:[4]},
 'mat.14.30':{en:[10],yo:[9],ig:[14],ha:[10],sw:[10],tw:[13],ee:[13],ln:[15],lg:[9],sn:[10],ny:[9],ki:[9],luo:[12],om:[10],fr:[11],es:[11],pt:[7],de:[14],it:[6],ru:[8],ar:[9],hi:[15],vi:[13],tl:[9]},
 'mat.14.31':{en:[10],yo:[12],ig:[8],ha:[12],sw:[7],tw:[8],ee:[9],ln:[8],lg:[6],sn:[6],ny:[8],ki:[6],luo:[6],om:[7],fr:[7],es:[9],pt:[6],de:[9],it:[6],ru:[4],ar:[9],hi:[10],vi:[11],tl:[11]},
 'luk.23.34':{en:[13],yo:[17],ig:[12],ha:[18],sw:[8],tw:[12],ee:[24],ln:[15],lg:[9],sn:[8],ny:[8],ki:[10],luo:[9],om:[11],fr:[11],es:[11],pt:[11],de:[12],it:[12],ru:[11],ar:[11],hi:[22],vi:[20],tl:[15]},
 'luk.23.35':{en:[5],yo:[6],ig:[7],ha:[5],sw:[4],tw:[10],ee:[9],ln:[6],lg:[3],sn:[3],ny:[3],ki:[5],luo:[4],om:[5],fr:[5],es:[5],pt:[5],de:[7],it:[6],ru:[5],ar:[4],hi:[8],vi:[6],tl:[5]},
 'luk.23.45':{en:[5],yo:[4],ig:[7],ha:[5],sw:[6],tw:[4],ee:[4],ln:[5],lg:[4],sn:[4],ny:[4],ki:[4],luo:[5],om:[3],fr:[3],es:[5],pt:[5],de:[6],it:[1],ru:[3],ar:[2],hi:[4],vi:[5],tl:[4]},
 'luk.23.46':{en:[19],yo:[19],ig:[19],ha:[20],sw:[11],tw:[12],ee:[17],ln:[17],lg:[20],sn:[14],ny:[14],ki:[17],luo:[15],om:[13],fr:[18],es:[14],pt:[18],de:[14],it:[15],ru:[15],ar:[11],hi:[18],vi:[21],tl:[25]}};
if(typeof module!='undefined')module.exports=ACTS;
