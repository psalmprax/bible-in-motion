/* Twelve stories played by actors: they face each other, speak, weep, embrace. Real View only.
   Each verse is a list of moments: [how far through the verse, scene]. */
if(typeof HDS!='undefined')(x=>{for(const k in x)if(k.includes('.'))ACTS[k]={...ACTS[k],...x[k]}})((()=>{const o={};
const env={field:{ground:1,mtn:.5,bloom:.5,rp:'field'},garden:{ground:1,mtn:.3,bloom:1.4,rp:'garden'},meadow:{ground:1,mtn:.4,bloom:1,rp:'meadow'},mount:{ground:1,mtn:.95,dry:.6,rp:'mount'},camp:{ground:1,mtn:.4,dry:.5,rp:'camp'},desert:{ground:1,mtn:.4,dry:1,rp:'desert'},pit:{room:1,mt:'#56524f',ground:0,mtn:0},village:{ground:1,mtn:.3,rp:'village'},road:{ground:1,mtn:.4,rp:'road'},city:{ground:1,rp:'jerusalem'},babylon:{ground:1,rp:'babylon'},egypt:{ground:1,dry:.8,rp:'egypt'},palace:{room:1,gold:1,mt:'#ab8f6b',ground:0,mtn:0},room:{room:1,ground:0,mtn:0},redsea:{},temple:{ground:1,rp:'temple'}};
const CL=[0,-.50,.80],FU=[0,-.215,.44];
/* S(place, hour, who, how, changes): who is a name, or {name:[across, up, size]} */
const S=(p,m,who,h={},x={},seed=2)=>{const s={};for(const[n,q]of Object.entries(typeof who=='string'?{[who]:0}:who))s[n]=q||FIGQ[n]||(HDS[n]?.[4]?CL:FU);return{m,x:{seed,...env[p],...(m=='storm'?{wave:0}:{}),...x},s,c:[1,0,0,1.10,0,.01,9],...h}};
const FIGQ={danread:[0,-.43,.69],letgo:[0,-.46,.74],elderson:[0,-.46,.74],glory:[0,.16,.55],lamb:[.05,-.13,.10],flock:[.0,-.13,.22]};
const IN=(z=1.12,t=8,x=0,y=.01)=>({c:[1,0,0,z,x,y,t]}),OUT=(z=1.16,t=8,x=0)=>({c:[z,x,.01,1,0,0,t]}),PAN=(a,t=7,z=1)=>({c:[z,-a,0,z,a,0,t]});
const END=(n,more={})=>({a:{[n]:[['play',0,.01,'x']],...more}}),HOLD=n=>({a:{[n]:[['play',9999,1,'x',1,1]]}}),part=(n,a,b,t,d=.2)=>({a:{[n]:[['play',d,t,a+'-'+b,1,1]]}}),q=(...n)=>({q:n.map(k=>typeof k=='string'?[k,.1]:k)});
/* ---------- Genesis 2: the first man and woman ---------- */
{const v={},G=(m,w,h,x)=>S('garden',m,w,h,{...x},3.4);
 v[7]=[[0,G('dawn',{adam:0,glory:[.02,.02,.60]},{...HOLD('adam'),...q('light'),c:[1.25,0,-.03,1.12,0,-.02,5]},{fog:.6,glow:1.1})],[.42,G('dawn',{adam:0,glory:[.02,.02,.60]},{...q('light'),c:[1.12,0,-.02,1,0,.02,6]},{glow:1.3,fog:.4})]];
 v[8]=[[0,G('dawn',{adam:[-.02,-.18,.37]},{...END('adam'),c:[1,0,.02,1.15,0,0,8]},{birds:1})]];
 v[15]=[[0,G('day',{adam:[.05,-.19,.39],tree:[-.14,-.08,.45]},{...END('adam'),...IN(1.12)})]];
 v[16]=[[0,G('day',{adam:[.05,-.19,.39],tree:[-.14,-.08,.45],glory:[-.12,.16,.4]},{...END('adam'),...q('light'),c:[1.05,-.03,.03,1.15,0,0,9]},{glow:1})]];
 v[17]=[[0,G('evening',{adam:[.07,-.19,.39],tree:[-.10,-.08,.50],snake:[-.12,-.17,.08]},{...END('adam'),c:[1.35,-.07,.02,1.08,0,.01,10]})]];
 v[18]=[[0,G('evening',{adam:[0,-.17,.35]},{...END('adam'),c:[1,0,0,1.22,0,.01,9]})]];
 v[19]=[[0,G('day',{adam:[.10,-.20,.41],lion:[-.10,-.12,.20],deer:[.0,-.09,.18],eagle:[-.05,.20,.13]},{...END('adam',{lion:[['go',0,4,-.35]],deer:[['go',.6,4,-.4]]}),f:{lion:1,deer:1},...OUT(1.12)},{birds:1})]];
 v[20]=[[0,G('day',{adam:[.10,-.20,.41],flock:[-.09,-.14,.20],camel:[-.02,-.08,.24],dove:[-.05,.16,.09]},{...END('adam',{flock:[['go',0,4.5,-.4]],camel:[['go',.8,5,-.45]]}),f:{flock:1,camel:1},...IN(1.12)})],[.62,G('evening',{adam:[0,-.18,.37]},{...END('adam'),...IN(1.2,6)})]];
 v[21]=[[0,G('night',{adam:0,glory:[0,.06,.5]},{a:{adam:[['play',0,3,'.35-0',1,1]]},...q('light'),...IN(1.12)},{stars:1,fog:.4})]];
 v[22]=[[0,G('dawn',{adameve:0,glory:[0,.18,.6]},{...q('light'),...OUT(1.14)},{glow:1.3,fog:.3})]];
 v[23]=[[0,G('dawn','adameve',{c:[1.12,.02,0,1.02,0,0,9]},{glow:1})]];v[24]=[[0,G('day','adameve',IN(1.1,10),{birds:1})]];v[25]=[[0,G('evening','adameve',OUT(1.12))]];
 o['gen.2']=v}
/* ---------- Genesis 4: Cain and Abel ---------- */
{const v={},F=(m,w,h,x)=>S('field',m,w,h,x,5.1),D=(m,w,h,x)=>S('desert',m,w,h,x,4.2);
 v[1]=[[0,F('dawn','adameve',IN(1.1))]];
 v[2]=[[0,S('meadow','day',{shepherd:[-.10,-.12,.26],flock:[.06,-.13,.22]},{a:{flock:[['go',0,4,.3]]},c:[1.2,-.03,0,1.05,0,0,6]},{},5.1)],[.58,F('day',{oxen:[-.03,-.12,.30]},{a:{oxen:[['go',0,6,-.3]]},f:{oxen:1},c:[1.1,0,0,1.2,0,0,7]})]];
 v[3]=[[0,F('evening','caingift',{c:[1.05,0,0,1.25,-.02,.03,7]})]];
 v[4]=[[0,S('meadow','dawn','abelgift',{c:[1.22,.02,.0,1.05,0,.02,7]},{},5.1)],[.55,S('meadow','dawn',{abelgift:0,glory:[.08,.10,.55]},{...q('light'),c:[1.05,0,.02,1.2,-.02,.02,7]},{glow:1.25},5.1)]];
 v[5]=[[0,F('evening','caingift',{c:[1.1,0,0,1.3,-.05,.05,5]},{cloud:.8})],[.44,F('evening','cainface',{c:[1,0,0,1.18,0,.02,6]},{cloud:.8})]];
 v[6]=[[0,F('evening','cainface',{...END('cainface'),...q('light'),c:[1.18,0,.02,1.08,0,.01,6]},{cloud:.8})]];
 v[7]=[[0,F('evening',{cainface:0,glory:[.10,.20,.5]},{...END('cainface'),c:[1.05,0,.01,1.22,0,.02,12]},{cloud:.7,storm:.1})]];
 v[8]=[[0,F('day','cainabel',{c:[1.08,.02,0,1,0,0,6]})],[.46,F('evening','cainstrike',{...HOLD('cainstrike'),c:[1,0,0,1.10,0,.02,4]},{cloud:.8})],[.70,F('evening','cainstrike',{a:{cainstrike:[['play',.1,1.5,'x']]},c:[1.1,0,.02,1.35,-.06,.05,2.2]},{cloud:.9})],[.88,F('storm',{},{q:[['thud',0],['rumble',.3]],c:[1.05,0,.03,1,0,0,4]},{quake:1,birds:1,rain:0})]];
 v[9]=[[0,F('evening',{glory:[0,.14,.6]},{...q('light'),c:[1,0,.03,1.08,0,.02,4]},{storm:.2,cloud:.8})],[.38,F('evening','cainface',{...END('cainface'),c:[1.22,0,.02,1.06,0,.01,7]},{cloud:.8})]];
 v[10]=[[0,F('evening','abeldown',{c:[1.35,.05,-.09,1.0,0,.02,8]},{cloud:.9,storm:.2})]];
 v[11]=[[0,F('storm','abeldown',{q:[['rumble',.2]],c:[1.0,0,0,1.22,-.03,.04,9]},{rain:0})]];
 v[12]=[[0,D('storm','caincry',{c:[1.1,0,0,1,0,0,9]},{rain:0})]];v[13]=[[0,D('evening','caincry',{c:[1,0,0,1.2,0,.02,6]},{cloud:.8})]];
 v[14]=[[0,D('evening','caincry',{c:[1.2,0,.02,1,0,0,12]},{cloud:.8})]];v[15]=[[0,D('evening',{caincry:0,glory:[-.10,.2,.55]},{...q('light'),c:[1,0,0,1.12,-.02,.02,10]},{glow:1.2})]];
 v[16]=[[0,D('evening',{prophet:[.02,-.10,.24]},{a:{prophet:[['away',.2,9,.10,.45,.04]]},q:[['steps',.2],['steps',3]],c:[1.2,0,0,1.0,0,0,9]})]];
 o['gen.4']=v}
/* ---------- Genesis 22: Abraham and Isaac ---------- */
{const v={},K=(m,w,h,x)=>S('camp',m,w,h,x,1.2),M=(m,w,h,x)=>S('mount',m,w,h,x,1.2);
 v[1]=[[0,K('night',{abraham:[-.02,-.13,.28],glory:[.06,.14,.6]},{...q('light'),c:[1.05,0,.03,1.35,0,0,8]},{stars:1})]];
 v[2]=[[0,K('night',{abraham:[-.02,-.13,.28],glory:[.06,.14,.6]},{c:[1.4,0,0,1.2,0,.02,5]},{stars:1})],[.35,K('night','isaacask',{c:[1,0,0,1.10,-.03,.02,9]},{stars:1})]];
 v[3]=[[0,K('dawn',{abisaac:[-.02,-.20,.41],donkey:[.14,-.10,.19]},{f:{donkey:1},a:{abisaac:[['go',0,8,-.12]]},q:[['steps',.3],['steps',3]],c:[1.1,0,0,1,0,0,8]},{birds:1})]];
 v[4]=[[0,M('day',{abisaac:[-.06,-.14,.29]},{a:{abisaac:[['go',0,7,-.14]]},c:[1.15,-.03,-.02,1,0,.03,7]})]];
 v[5]=[[0,M('day',{abisaac:[-.04,-.20,.41],donkey:[.15,-.09,.17],shepherd:[.10,-.085,.18]},{c:[1.0,0,0,1.18,-.04,.02,9]})]];
 v[6]=[[0,M('day',{abisaac:0},{a:{abisaac:[['go',0,9,-.16]]},q:[['steps',.2],['steps',2.6]],c:[1.0,0,0,1.15,.01,.02,9]})]];
 v[7]=[[0,M('day','isaacask',{c:[1.0,0,0,1.14,.02,.0,9]})],[.55,M('day','isaacask',{c:[1.14,.03,0,1.16,-.04,.03,7]})]];
 v[8]=[[0,M('day','isaacask',{c:[1.12,-.03,.02,1,0,0,6]})],[.70,M('day',{abisaac:[.0,-.18,.37]},{a:{abisaac:[['away',0,6,.10,.8,.03]]},q:[['steps',.1]],c:[1.05,0,0,1,0,0,5]})]];
 v[9]=[[0,M('evening',{altar:[.04,-.17,.24],abraham:[-.09,-.16,.33]},{f:{abraham:1},c:[1.15,0,0,1,0,0,6]})],[.50,M('evening','abraise',{...HOLD('abraise'),c:[1.22,.08,-.03,1.0,.02,0,8]},{cloud:.7})]];
 v[10]=[[0,M('evening','abraise',{...part('abraise',0,.5,3.2,.6),q:[['rumble',.4]],c:[1,.02,0,1.1,.02,.03,6]},{cloud:.85,storm:.15})]];
 v[11]=[[0,M('dawn',{abraise:0,angelR:[.13,.13,.20],glory:[.12,.16,.5]},{...part('abraise',.5,1,1.6,.5),...q('light'),c:[1.12,.02,.03,1,.02,.03,5]},{glow:1.4})]];
 v[12]=[[0,M('dawn',{abraise:0,angelR:[.13,.13,.20],glory:[.12,.16,.5]},{...END('abraise'),c:[1,0,.03,1.12,0,.02,9]},{glow:1.3})]];
 v[13]=[[0,M('dawn',{bush:[.02,-.13,.26],lamb:[-.03,-.14,.15]},{a:{lamb:[['shake',.3,3]]},c:[1.5,-.02,-.02,1.1,0,0,6]})],[.62,M('dawn',{altar:[0,-.17,.26],fire:[0,-.02,.26]},{...q('whoosh'),c:[1.2,0,0,1,0,0,6]})]];
 v[14]=[[0,M('dawn','abembrace',{c:[1,0,0,1.14,0,.02,9]},{glow:1.1})]];
 v[15]=[[0,M('dawn',{angel:[.0,.05,.32],glory:[0,.10,.7]},{...q('light'),c:[1,0,.03,1.12,0,.03,7]},{glow:1.3})]];
 v[16]=[[0,M('dawn','abembrace',{c:[1.14,0,.02,1,0,0,9]},{glow:1.1})]];
 v[17]=[[0,M('night',{abraham:[-.02,-.13,.28]},{c:[1.1,0,-.02,1,0,.12,8]},{stars:1})]];
 v[18]=[[0,M('dawn','abembrace',{c:[1.05,0,0,1.14,0,.02,9]},{glow:1.1,birds:1})]];
 v[19]=[[0,M('evening',{abisaac:[.02,-.18,.37]},{a:{abisaac:[['away',0,9,.12,.6,.06]]},q:[['steps',.2],['steps',3]],c:[1.1,0,0,1,0,0,9]})]];
 o['gen.22']=v}
/* ---------- Genesis 37: Joseph and his brothers ---------- */
{const v={},K=(m,w,h,x)=>S('camp',m,w,h,x,2.6),D=(m,w,h,x)=>S('desert',m,w,h,x,2.6),B3=[0,-.45,.72];
 v[2]=[[0,S('meadow','day',{flock:[.03,-.14,.24],shepherd:[-.12,-.12,.26]},{c:[1.15,0,0,1,0,0,6]},{},2.6)],[.55,K('day','josdream',IN(1.1,7))]];
 v[3]=[[0,K('day','coatgift',{c:[1.0,0,0,1.25,.03,.03,8]})]];
 v[4]=[[0,K('evening',{brothers:B3},PAN(.10,7))]];
 v[5]=[[0,K('evening','josdream',IN(1.12,5))],[.58,K('evening',{brothers:B3},PAN(-.10,6))]];
 v[6]=[[0,K('evening','josdream',IN(1.14,6))]];
 v[7]=[[0,S('field','dawn',{wheat:[.0,-.12,.34],glory:[0,.12,.6]},{...q('light'),c:[1.25,0,0,1,0,.02,9]},{glow:1.4,fog:.6},2.6)]];
 v[8]=[[0,K('evening',{brothers:B3},{c:[1.15,-.10,.01,1.1,.05,.01,8]})]];
 v[9]=[[0,K('night','josdream',{c:[1,0,0,1.08,0,.02,4]},{stars:1})],[.45,S('camp','night',{star:[.05,.26,.16],kneel:[-.02,-.12,.14]},{...q('light'),c:[1,0,.08,1.08,0,.12,7]},{stars:1.3},2.6)]];
 v[10]=[[0,K('evening','josdream',IN(1.08,4))],[.32,K('evening','coatgift',{c:[1.25,-.06,.05,1.35,-.08,.07,7]})]];
 v[11]=[[0,K('evening',{brothers:B3},PAN(.10,6,1.08))]];
 v[13]=[[0,K('day','coatgift',{c:[1.3,-.06,.05,1.05,0,0,8]})]];v[14]=[[0,K('day','coatgift',{c:[1.05,0,0,1.3,.05,.04,7]})],[.72,K('day',{joseph:[.05,-.12,.27]},{a:{joseph:[['away',0,6,.14,.6,.04]]},q:[['steps',.1]],c:[1.1,0,0,1,0,0,6]})]];
 v[18]=[[0,D('day',{joseph:[.03,-.065,.13]},{a:{joseph:[['go',0,8,.05,.6]]},c:[1.35,.02,.0,1.2,.02,0,5]})],[.48,D('day',{brothers:B3},PAN(-.10,6))]];
 v[19]=[[0,D('day',{brothers:B3},{c:[1.12,.08,.01,1.18,.02,.01,5]})]];v[20]=[[0,D('evening',{brothers:B3},PAN(.10,9))]];
 v[21]=[[0,D('evening',{brothers:B3},{c:[1.05,-.11,0,1.2,-.13,.01,7]})]];v[22]=[[0,D('evening',{brothers:B3},{c:[1.2,-.13,.01,1.1,-.10,0,5]})],[.55,D('evening',{well:[.02,-.14,.30]},{c:[1.0,0,0,1.5,.01,-.02,7]})]];
 v[23]=[[0,D('evening','stript',{q:[['whoosh',.3]],c:[1.0,0,0,1.25,0,.04,7]})]];
 v[24]=[[0,S('pit','night','joscry',{q:[['thud',.1]],c:[1.18,0,.04,1,0,0,7]},{},2.6)]];
 v[25]=[[0,D('day',{brothers:B3},PAN(.09,5))],[.45,D('day',{camel:[.02,-.12,.31],caravan2:0},{a:{camel:[['go',0,7,-.5]]},f:{camel:1},q:[['steps',.2],['steps',3]],c:[1,0,0,1.12,0,0,7]})]];
 v[25][1][1].s={camel:[.02,-.12,.31]};
 v[26]=[[0,D('day',{brothers:B3},{c:[1.1,.11,0,1.22,.13,.01,8]})]];v[27]=[[0,D('day',{brothers:B3},{c:[1.2,.13,.01,1.02,0,0,9]})]];
 v[28]=[[0,D('evening',{camel:[.02,-.12,.31]},{a:{camel:[['go',0,5,-.5]]},f:{camel:1},q:[['steps',.2]],...IN(1.1,5)})],[.34,S('pit','evening','joscry',{c:[1,0,0,1.14,0,.03,5]},{},2.6)],[.62,D('evening',{joseph:[.10,-.11,.24],camel:[-.06,-.10,.27],coins:[-.02,-.17,.12]},{a:{camel:[['away',.5,8,-.3,.8,.02]],joseph:[['away',.5,8,-.25,.8,.02]]},f:{camel:-1,joseph:-1},c:[1.15,0,0,1,0,0,7]})]];
 v[30]=[[0,D('evening',{brothers:B3},{c:[1.05,-.11,0,1.22,-.13,.01,6]})]];
 v[32]=[[0,K('evening','jacobmourn',{c:[1.22,.0,-.06,1.05,0,0,8]})]];
 v[33]=[[0,K('evening','jacobmourn',{q:[['rumble',.2]],c:[1.0,0,0,1.2,0,.03,8]},{cloud:.8})]];v[34]=[[0,K('night','jacobmourn',{c:[1.2,0,.03,1,0,0,8]},{cloud:.5})]];v[35]=[[0,K('night','jacobmourn',{c:[1,0,0,1.14,0,.02,10]},{rain:.4,storm:.2})]];
 o['gen.37']=v}
/* ---------- Genesis 45: Joseph makes himself known ---------- */
{const v={},P=(m,w,h,x)=>S('palace',m,w,h,x,3),B3=[0,-.45,.72];
 v[1]=[[0,P('day','josegypt',{c:[1,0,0,1.16,0,.02,7]})]];v[2]=[[0,P('day','josegypt',{c:[1.18,0,.03,1.06,0,.01,6]})]];
 v[3]=[[0,P('day','josegypt',{c:[1.05,0,0,1.18,0,.02,6]})],[.55,P('day',{brothers:B3},PAN(.10,6))]];v[4]=[[0,P('day',{brothers:B3},PAN(-.09,5))],[.42,P('day','josegypt',{c:[1.02,0,0,1.14,0,.02,8]})]];
 for(const[k,z]of[[5,1.12],[7,1.16],[8,1.1],[9,1.14],[11,1.1],[13,1.12]])v[k]=[[0,P(k>9?'evening':'day','josegypt',k%2?IN(z,10):OUT(z,10))]];
 v[12]=[[0,P('evening','joembrace',{c:[1.0,0,0,1.15,0,.03,8]})]];v[14]=[[0,P('evening','joembrace',{...q('light'),c:[1.05,0,0,1.55,0,.11,9]})]];v[15]=[[0,P('evening','joembrace',{c:[1.5,0,.10,1,0,.01,9]})]];
 o['gen.45']=v}
/* ---------- Exodus 5 and 7: Moses before Pharaoh ---------- */
{const v={},w={},P=(m,x,h,y)=>S('palace',m,x,h,y,3.3);
 v[1]=[[0,P('day','letgo',{c:[1,0,0,1.14,-0.03,0.02,9]})]];v[2]=[[0,P('day','pharno',{c:[1.05,0,0,1.4,0,.08,8]})]];v[3]=[[0,P('day','letgo',{c:[1.14,-0.03,0.02,1,0,0,11]})]];
 v[4]=[[0,P('day','pharno',{c:[1.4,0,.08,1.15,0,.03,8]})]];v[5]=[[0,P('evening','pharno',{c:[1.1,0,.02,1.35,0,.07,8]})]];v[6]=[[0,P('evening','pharno',{c:[1.3,0,.06,1.1,0,.02,7]})]];v[9]=[[0,P('evening','pharno',{c:[1.05,0,.01,1.45,0,.09,8]})]];
 w[10]=[[0,P('day','letgo',{c:[1.05,0,0,1.12,0,0.01,6]})],[.55,P('day','rodcast',{q:[['whoosh',1.0],['thud',1.7]],c:[1.0,0,0,1.08,.02,-.01,4]})],[.84,P('day',{snake:[.05,-.16,.20]},{...q('rush'),c:[1.2,.02,-.03,1.5,.03,-.05,5]})]];
 w[11]=[[0,P('day','pharno',{c:[1.1,0,.02,1.35,0,.07,8]})]];w[12]=[[0,P('day',{snake:[-.02,-.15,.24]},{a:{snake:[['shake',.4,3]]},c:[1.45,-.02,-.04,1.15,0,0,6]})],[.62,P('day','letgo',IN(1.12,5))]];
 w[13]=[[0,P('evening','pharno',{q:[['rumble',.2]],c:[1.05,0,.01,1.5,0,.10,8]})]];
 o['exo.5']=v;o['exo.7']=w}
/* ---------- Ruth 1 and 2 ---------- */
{const v={},w={},R=(m,x,h,y)=>S('road',m,x,h,y,2.2),F=(m,x,h,y)=>S('field',m,x,h,y,2.2),V=(m,x,h,y)=>S('village',m,x,h,y,2.2);
 v[8]=[[0,R('day','cling',{c:[1.0,0,0,1.15,-.02,.03,8]})]];v[9]=[[0,R('day','cling',{c:[1.35,-.05,.07,1.05,0,0,8]})]];v[10]=[[0,R('day','ruthvow',IN(1.08,6))]];
 v[11]=[[0,R('day','ruthvow',{c:[1.05,.02,0,1.16,.05,.02,9]})]];v[12]=[[0,R('evening','ruthvow',{c:[1.16,.05,.02,1.04,0,0,10]})]];v[13]=[[0,R('evening','ruthvow',{c:[1.0,0,0,1.18,.05,.02,11]})]];
 v[14]=[[0,R('evening','cling',{q:[['rumble',9]],c:[1.0,0,0,1.0,.03,0,4]})],[.52,R('evening','cling',{c:[1.15,-.03,.03,1.6,-.07,.11,7]})]];
 v[15]=[[0,R('evening','ruthvow',{c:[1.14,.05,.02,1.06,.0,0,7]})]];v[16]=[[0,R('evening','ruthvow',{...q('light'),c:[1.0,0,0,1.22,-.05,.03,13]},{glow:1.1})]];v[17]=[[0,R('dawn','ruthvow',{c:[1.22,-.05,.03,1.04,0,0,10]},{glow:1.2})]];
 v[18]=[[0,R('dawn','cling',{c:[1.45,-.06,.08,1.1,-.02,.01,8]},{glow:1.1,birds:1})]];
 v[19]=[[0,R('day',{ruth:[-.06,-.13,.27],mary:[.03,-.135,.27]},{a:{ruth:[['go',0,6,-.3]],mary:[['go',.1,6,-.3]]},f:{ruth:1,mary:1},q:[['steps',.2],['steps',2.4]],c:[1.1,0,0,1,0,0,6]})],[.55,V('evening','amazed',PAN(.10,7))]];
 v[19][1][1].s.amazed=[0,-.45,.72];
 v[20]=[[0,V('evening','ruthvow',{c:[1.05,.03,0,1.2,.06,.02,8]})]];v[21]=[[0,V('evening','ruthvow',{c:[1.2,.06,.02,1.02,0,0,10]})]];
 w[2]=[[0,V('dawn','ruthvow',IN(1.1,8))]];w[3]=[[0,F('day','glean',{c:[1.0,0,0,1.2,-.02,.02,8]},{birds:1})]];w[4]=[[0,F('day',{prophet:[.09,-.11,.24],glean:[-.07,-.12,.25]},{a:{prophet:[['go',0,5,.25]]},f:{prophet:-1},c:[1.2,.04,0,1.05,0,0,7]})]];
 w[7]=[[0,F('day','glean',{c:[1.2,-.02,.02,1,0,0,9]})]];w[8]=[[0,F('day','boazruth',{c:[1.0,0,0,1.18,.0,.03,10]})]];w[9]=[[0,F('day','boazruth',{c:[1.4,-.07,.08,1.15,0,.02,10]})]];
 w[10]=[[0,F('day','boazruth',{c:[1.45,.07,-.02,1.15,.02,.0,9]})]];w[11]=[[0,F('evening','boazruth',{c:[1.4,-.07,.08,1.1,0,.01,12]})]];w[12]=[[0,F('evening',{boazruth:0,glory:[0,.2,.6]},{...q('light'),c:[1.05,0,.01,1.25,0,.03,10]},{glow:1.2})]];w[13]=[[0,F('evening','boazruth',{c:[1.5,.07,-.01,1.2,.03,.0,8]})]];
 w[15]=[[0,F('day','glean',{c:[1.05,0,0,1.18,0,.02,9]})]];w[16]=[[0,F('day',{glean:0},{c:[1.35,.02,-.02,1.05,0,0,8]})]];w[17]=[[0,F('evening','glean',{c:[1.0,0,0,1.22,-.02,.02,8]},{glow:1.1})]];
 for(const[k,z]of[[18,1.1],[19,1.14],[20,1.12],[21,1.08],[22,1.12]])w[k]=[[0,S('room','evening','ruthvow',k%2?IN(z,10):OUT(z,10),{},2.2)]];
 o['rut.1']=v;o['rut.2']=w}
/* ---------- 1 Kings 18: fire on Carmel ---------- */
{const v={},M=(m,w,h,x)=>S('mount',m,w,h,x,1.2),FI=[.10,-.075,.30];
 v[17]=[[0,S('desert','day',{ahab_:0},{},{},1.2)]];delete v[17];
 v[18]=[[0,S('desert','day','elijahcall',IN(1.12,9),{},1.2)]];v[19]=[[0,S('desert','day','elijahcall',{c:[1.14,0,.01,1.02,0,0,9]},{},1.2)]];
 v[21]=[[0,M('day','elijahcall',{c:[1.0,0,0,1.18,0,.02,9]})],[.72,M('day',{crowd:[0,-.14,.42]},{c:[1.25,-.04,0,1.05,.02,0,6]})]];v[22]=[[0,M('day','elijahcall',OUT(1.15,8))]];v[24]=[[0,M('day','elijahcall',{c:[1.02,0,0,1.18,0,.02,10]})]];v[25]=[[0,M('day','elijahcall',{c:[1.15,.02,0,1.05,-.02,0,8]})]];
 v[26]=[[0,M('day','baaldance',{q:[['steps',0],['steps',2]],c:[1.0,0,0,1.15,0,.02,9]})]];v[27]=[[0,M('day','elijahcall',{c:[1.0,0,0,1.14,0,.01,5]})],[.42,M('day',{elijahcall:0},{c:[1.2,.02,.03,1.1,-.02,.02,8]})]];
 v[28]=[[0,M('evening','baaldance',{q:[['steps',0],['rumble',1]],c:[1.35,-.10,.05,1.35,.10,.05,8]},{cloud:.8})]];v[29]=[[0,M('evening','baaldance',{q:[['steps',0]],c:[1.2,0,.03,1,0,0,9]})]];
 v[30]=[[0,M('evening','elijahcall',{c:[1.05,0,0,1.15,0,.01,7]})]];v[31]=[[0,M('evening',{stones:[.0,-.16,.30]},{c:[1.4,0,-.03,1.05,0,0,8]})]];v[32]=[[0,M('evening','elijahpray',{...HOLD('elijahpray'),c:[1.4,.07,-.05,1.05,0,0,8]})]];
 v[33]=[[0,M('evening',{altar:[0,-.18,.30],oxen:[-.12,-.10,.22]},{c:[1.1,0,0,1.3,0,0,6]})],[.55,M('evening','pourwater',{...q('rush'),c:[1.05,0,0,1.25,-.02,.03,7]})]];v[34]=[[0,M('evening','pourwater',{...q('rush'),c:[1.45,-.02,.02,1.1,0,0,9]})]];v[35]=[[0,M('evening','pourwater',{...q('rush'),c:[1.2,.02,-.02,1.5,.03,-.03,7]},{ground:.97})]];
 v[36]=[[0,M('evening','elijahpray',{c:[1.0,0,0,1.18,-.03,.05,11]})]];v[37]=[[0,M('evening','elijahpray',{c:[1.5,-.08,.12,1.1,0,.03,9]},{cloud:.7})]];
 v[38]=[[0,M('night',{elijahpray:0,pillar:[.10,-.10,.95,1]},{q:[['light',0],['whoosh',.1],['crash',.5]],a:{pillar:[['show',0,.35]]},c:[1.0,0,.08,1.05,0,.05,2.6]},{stars:.5,quake:1,glow:1.2})],[.30,M('night',{elijahpray:0,fire:FI},{q:[['whoosh',0],['rumble',.4]],a:{fire:[['show',0,.4]]},c:[1.05,0,.05,1.3,.05,-.02,8]},{stars:.6})]];
 v[39]=[[0,M('night',{falldown:0,altar:[0,-.10,.17],fire:[0,.022,.17]},{q:[['thud',1.2]],c:[1.0,0,0,1.2,0,-.04,6]},{stars:.6})]];v[40]=[[0,M('night','elijahcall',{c:[1.02,0,0,1.14,0,.02,8]},{stars:.6})]];
 o['1ki.18']=v}
/* ---------- Esther 5 and 7 ---------- */
{const v={},w={},P=(m,x,h,y)=>S('palace',m,x,h,y,3.7);
 v[1]=[[0,P('day','estherface',{c:[1.0,0,0,1.16,0,.02,8]})],[.62,P('day','estherking',{...HOLD('estherking'),c:[1.15,.03,.02,1,0,0,6]})]];v[2]=[[0,P('day','estherking',{...HOLD('estherking'),c:[1.0,0,0,1.12,.05,.03,5]})],[.45,P('day','estherking',{...q('light'),c:[1.1,.0,.02,1.3,-.03,.05,7]})]];
 v[3]=[[0,P('day','estherking',{...END('estherking'),c:[1.5,.08,.05,1.3,.06,.04,8]})]];v[4]=[[0,P('day','estherface',{c:[1.12,0,.01,1.0,0,0,8]})]];
 v[6]=[[0,P('evening','banquet',{c:[1.0,0,0,1.3,0,.05,8]})]];v[7]=[[0,P('evening','estherface',IN(1.12,6))]];v[8]=[[0,P('evening','estherface',{c:[1.12,0,.01,1.0,0,0,9]})]];
 w[1]=[[0,P('evening','banquet',{c:[1.35,0,.05,1.0,0,0,7]})]];w[2]=[[0,P('evening','banquet',{c:[1.1,0,.01,1.5,0,.08,9]})]];w[3]=[[0,P('evening','estherface',{c:[1.0,0,0,1.14,0,.02,9]})]];w[4]=[[0,P('evening','estherface',{q:[['rumble',2]],c:[1.14,0,.02,1.26,0,.04,12]})]];
 w[5]=[[0,P('evening','kingrage',{q:[['thud',.2]],c:[1.0,0,0,1.18,0,.02,6]})]];w[6]=[[0,P('evening','estherface',{c:[1.05,0,0,1.22,0,.03,4]})],[.55,P('evening','haman',{q:[['rumble',.1]],c:[1.0,0,0,1.35,.06,.0,6]})]];
 w[7]=[[0,P('night','kingrage',{q:[['steps',.1]],c:[1.16,0,.02,1.04,0,0,6]})],[.52,P('night','haman',{c:[1.3,.05,0,1.05,0,0,8]})]];w[8]=[[0,P('night','haman',{c:[1.05,0,0,1.25,.04,.02,7]})],[.52,P('night','kingrage',{q:[['thud',.1]],c:[1.05,0,0,1.24,0,.03,6]})]];w[9]=[[0,P('night','kingrage',{c:[1.2,0,.02,1.0,0,0,9]})]];
 o['est.5']=v;o['est.7']=w}
/* ---------- Daniel 5: the writing on the wall ---------- */
{const v={},P=(m,x,h,y)=>S('palace',m,x,h,y,4.1),BF=[0,-.20,.40],WH=[0,.03,.52],UP=[.0,.18,.42];
 v[1]=[[0,P('evening',{belfeast:BF},{c:[1.0,0,0,1.25,0,.06,8]})]];v[2]=[[0,P('evening',{belfeast:BF},{c:[1.7,-.02,.11,1.35,0,.07,9]})]];v[3]=[[0,P('evening',{belfeast:BF},{c:[1.35,-.09,.06,1.35,.09,.06,9]})]];v[4]=[[0,P('evening',{belfeast:BF},{c:[1.35,.09,.06,1.05,0,0,8]})]];
 v[5]=[[0,P('night',{wallhand:WH},{q:[['whoosh',0],['rumble',.6]],c:[1.14,.02,.05,1.0,0,.05,4]})]];v[6]=[[0,P('night','belfear',{q:[['thud',.3]],c:[1.0,0,0,1.18,0,.02,7]})]];v[7]=[[0,P('night','belfear',{c:[1.18,0,.02,1.0,0,0,10]})]];
 v[8]=[[0,P('night',{wallhand:WH,crowd:[0,-.17,.36]},{...END('wallhand'),c:[1.0,0,.02,1.15,0,.05,7]})]];v[9]=[[0,P('night','belfear',{c:[1.05,0,0,1.2,0,.02,7]})]];
 v[13]=[[0,P('night','danread',{c:[1,0,0,1.1,0.03,0.01,9]})]];v[14]=[[0,P('night','danread',{c:[1.15,0.03,0.01,1.05,0.03,0,8]})]];v[16]=[[0,P('night','danread',{c:[1.1,0.03,0.01,1,0,0,11]})]];
 v[17]=[[0,P('night','danread',{c:[1.05,-0.03,0,1.16,-0.03,0.02,10]})]];v[18]=[[0,P('night','danread',{c:[1.15,-0.03,0.01,1.02,0,0,10]})]];v[20]=[[0,P('night','danread',{c:[1,0,0,1.14,-0.03,0.02,9]})]];v[22]=[[0,P('night','danread',{c:[1.12,0.03,0.01,1.18,-0.03,0.02,8]})]];v[23]=[[0,P('night','danread',{q:[['rumble',2]],c:[1,0,0,1.18,0.03,0.02,14]})]];
 v[24]=[[0,P('night',{wallhand:WH},{q:[['whoosh',0]],c:[1.0,0,.04,1.10,0,.06,6]})]];v[25]=[[0,P('night',{wallhand:WH},{...END('wallhand'),q:[['rumble',.1],['light',.2]],c:[1.12,.01,.06,1.0,0,.05,8]})]];
 for(const[k,x]of[[26,0],[27,.03],[28,-.03]])v[k]=[[0,P('night',{danread:0,wallhand:UP},{...END('wallhand'),...q('thud'),c:[1.0,0,0,1.10,x,.03,7]})]];v[27].push([.5,P('night',{scales:[0,-.13,.28]},{c:[1.1,0,0,1.3,0,0,5]})]);
 v[29]=[[0,P('night','danread',{c:[1.12,-0.03,0.02,1,0,0,8]})]];v[30]=[[0,P('night','belfear',{q:[['rumble',0],['crash',2.4]],c:[1.0,0,0,1.25,0,.03,5]})]];
 o['dan.5']=v}
/* ---------- Luke 15: the son who came home ---------- */
{const v={},V=(m,w,h,x)=>S('village',m,w,h,x,1.4),F=(m,w,h,x)=>S('desert',m,w,h,x,1.4),R=(m,w,h,x)=>S('road',m,w,h,x,1.4),I=(m,w,h,x)=>S('room',m,w,h,x,1.4);
 v[11]=[[0,V('day','askfather',{c:[1.1,.0,0,1.0,0,0,6]})]];v[12]=[[0,V('day','askfather',{c:[1.0,0,0,1.14,-.03,.02,9]})]];
 v[13]=[[0,R('day',{joseph:[.03,-.13,.28]},{a:{joseph:[['away',.1,7,.10,.6,.04]]},q:[['steps',.2],['steps',2.4]],c:[1.1,0,0,1,0,0,7]})],[.62,S('babylon','night',{coins:[.0,-.15,.24]},{c:[1.0,0,.04,1.25,0,0,7]},{},1.4)]];
 v[14]=[[0,F('day','sonlow',{c:[1.0,0,.02,1.3,0,-.06,8]})]];v[15]=[[0,F('evening',{sonlow:[-.02,-.20,.42],pigs:[.10,-.11,.20]},{a:{pigs:[['go',0,5,.25]]},c:[1.1,.03,-.02,1.0,0,.02,8]})]];v[16]=[[0,F('evening',{sonlow:[-.06,-.22,.46],pigs:[.11,-.13,.24]},{c:[1.05,0,0,1.4,-.06,-.08,9]})]];
 v[17]=[[0,F('evening','sonsay',{c:[1.0,0,0,1.14,0,.02,9]})]];v[18]=[[0,F('evening','sonsay',{...q('light'),c:[1.14,0,.02,1.02,0,0,9]},{glow:1.1})]];v[19]=[[0,F('dawn','sonsay',{c:[1.04,0,0,1.18,0,.02,8]},{glow:1.1})]];
 v[20]=[[0,R('dawn',{sonsay:[.0,-.095,.18]},{c:[1,0,0,1,0,0,3]},{glow:1.1})],[.30,R('dawn','runembrace',{q:[['steps',.1],['light',1.8]],c:[1.0,.03,0,1.2,.0,.04,5]},{glow:1.2,birds:1})]];
 v[20][0]=[0,R('dawn',{joseph:[-.02,-.07,.15],house:[.10,-.05,.26]},{a:{joseph:[['go',0,7,-.10,.8]]},f:{joseph:1},c:[1.35,0,0,1.15,0,0,6]},{glow:1.1})];
 v[21]=[[0,R('dawn','sonsay',{c:[1.0,0,0,1.18,0,.02,8]},{glow:1.1})]];v[22]=[[0,R('dawn','runembrace',{...END('runembrace'),c:[1.6,.0,.12,1.15,0,.03,9]},{glow:1.2})]];
 v[23]=[[0,I('evening','homefeast',{c:[1.0,0,0,1.3,0,.05,8]})]];v[24]=[[0,I('evening','homefeast',{...q('light'),c:[1.7,.04,.10,1.15,0,.02,10]})]];
 v[28]=[[0,V('evening','elderson',{c:[1.0,0,0,1.16,-.06,.02,8]})]];v[29]=[[0,V('evening','elderson',{c:[1.16,-.06,.02,1.05,0,0,12]})]];v[30]=[[0,V('evening','elderson',{c:[1.05,0,0,1.2,-.07,.02,9]})]];v[31]=[[0,V('evening','elderson',{c:[1.1,.04,.01,1.2,.07,.02,8]})]];v[32]=[[0,V('evening','elderson',{c:[1.2,.07,.02,1.05,.02,0,5]})],[.5,I('evening','homefeast',{...q('light'),c:[1.4,0,.06,1.0,0,0,8]})]];
 o['luk.15']=v}
/* ---------- The Last Supper ---------- */
{const v={},w={},I=(m,x,h,y)=>S('room',m,x,h,y,6.2),SU=[0,-.17,.38],S1=[0,-.15,.30];
 const wide=(h)=>I('night',{supper:SU},h),bread=h=>I('night','breadbreak',h),cup=h=>I('night','cupraise',h),jd=h=>I('night','isiti',h);
 v[14]=[[0,I('night',{supper:S1},{c:[1.0,0,0,1.25,0,.04,8]})]];v[15]=[[0,wide({c:[1.3,0,.06,1.65,0,.12,9]})]];v[16]=[[0,wide({c:[1.45,-.11,.08,1.45,.11,.08,9]})]];v[17]=[[0,cup({c:[1.0,0,0,1.14,0,.01,9]})]];v[18]=[[0,cup({c:[1.14,0,.01,1.02,0,0,8]})]];
 v[19]=[[0,bread({...q(['light',1.8]),c:[1.0,0,0,1.14,0,.0,9]})]];v[20]=[[0,cup({...q('light'),c:[1.04,0,0,1.18,0,.02,9]})]];v[21]=[[0,jd({c:[1.0,0,0,1.14,.05,.02,7]})]];v[22]=[[0,jd({c:[1.14,-.05,.02,1.04,0,0,8]})]];v[23]=[[0,wide({c:[1.5,.11,.08,1.5,-.11,.08,8]})]];
 w[20]=[[0,I('night',{supper:S1},{c:[1.0,0,0,1.25,0,.04,7]})]];w[21]=[[0,wide({c:[1.3,0,.06,1.6,0,.11,8]})]];w[22]=[[0,wide({c:[1.55,-.12,.09,1.55,.12,.09,10]})]];w[23]=[[0,jd({c:[1.0,0,0,1.12,-.04,.02,8]})]];w[24]=[[0,jd({c:[1.12,-.05,.02,1.0,0,0,10]})]];w[25]=[[0,jd({q:[['rumble',.2]],c:[1.05,.03,0,1.2,.07,.02,8]})]];
 w[26]=[[0,bread({...q(['light',1.8]),c:[1.0,0,0,1.14,0,0,9]})]];w[27]=[[0,cup({...q('light'),c:[1.0,0,0,1.12,0,.01,8]})]];w[28]=[[0,cup({c:[1.14,0,.01,1.22,0,.03,9]})]];w[29]=[[0,I('night',{supper:S1},{c:[1.7,0,.12,1.0,0,0,10]})]];
 w[17]=[[0,S('village','day','peterspeaks',{c:[1.0,0,0,1.12,0,.01,9]})]];w[18]=[[0,S('city','evening',{jesus:[0,-.15,.32]},{c:[1.0,0,.02,1.25,0,0,9]},{},2.4)]];w[19]=[[0,I('evening',{table:[0,-.16,.30]},{c:[1.0,0,0,1.3,0,0,7]})]];
 o['luk.22']=v;o['mat.26']=w}
/* ---------- Acts 2: Pentecost ---------- */
{const v={},I=(m,x,h,y)=>S('room',m,x,h,y,6.2),J=(m,x,h,y)=>S('city',m,x,h,y,2.4),U=[0,-.165,.345],K=.345/1.95,fl=(x,h)=>[x*K,-.165+h*K,.052];
 const FL={fire:fl(0,1.30),fire2:fl(-.56,1.84),fire3:fl(.55,1.77),fire4:fl(-1.00,1.79),fire5:fl(1.03,1.83)},B4=[0,-.45,.72];
 v[1]=[[0,I('dawn',{upperroom:U},{c:[1.0,0,0,1.18,0,.03,7]})]];
 v[2]=[[0,I('dawn',{upperroom:U,glory:[0,.24,.5]},{q:[['rush',0],['whoosh',.6],['rumble',.3]],c:[1.18,0,.05,1.0,0,.02,6]},{quake:1,glow:1})]];
 v[3]=[[0,I('dawn',{upperroom:U,...FL,glory:[0,.24,.55]},{q:[['light',0],['whoosh',.3]],a:Object.fromEntries(Object.keys(FL).map((n,i)=>[n,[['show',.2+i*.25,.7]]])),c:[1.0,0,.03,1.2,0,.06,8]},{glow:1.1})]];
 v[4]=[[0,I('dawn',{upperroom:U,...FL},{...q('light'),c:[1.45,-.09,.09,1.45,.09,.09,9]},{glow:1.1})]];
 v[6]=[[0,J('day',{crowd:[0,-.15,.42]},{c:[1.0,0,0,1.15,0,0,5]})],[.45,J('day',{amazed:B4},PAN(.10,8))]];v[7]=[[0,J('day',{amazed:B4},PAN(-.10,8,1.05))]];v[8]=[[0,J('day',{amazed:B4},{c:[1.15,.10,.01,1.12,-.02,.01,7]})]];
 v[12]=[[0,J('day',{amazed:B4},PAN(.10,8,1.08))]];v[14]=[[0,J('day','peterspeaks',{q:[['light',.2]],c:[1.0,0,0,1.14,0,.02,9]})]];v[15]=[[0,J('day','peterspeaks',{c:[1.14,0,.02,1.02,0,0,9]})]];v[16]=[[0,J('day','peterspeaks',IN(1.1,6))]];
 for(const[k,a,b]of[[18,1.12,1.0],[22,1.0,1.12],[23,1.12,1.02],[24,1.0,1.14],[29,1.1,1.0],[32,1.0,1.15],[36,1.05,1.2],[38,1.0,1.12],[39,1.12,1.0]])v[k]=[[0,J(k>30?'evening':'day','peterspeaks',{c:[a,0,(a-1)*.12,b,0,(b-1)*.12,10]},k==24||k==32?{glow:1.1}:{})]];
 v[37]=[[0,J('evening',{amazed:B4},PAN(.10,8,1.06))]];
 o['act.2']=v}
/* ---------- the same moments where they come again ---------- */
{const put=(ref,f)=>{const[k,vs]=ref.split(':'),t=ACTS[k]||{},c=o[k]??={};let n=0;for(const p of vs.split(',')){const[x,y]=p.split('-').map(Number);for(let v=x;v<=(y||x);v++)if(!t[v]&&!c[v])c[v]=[[0,f(n++,v)]]}},
 cam=(n,z=1.14,x=0)=>({c:n%2?[z,x,(z-1)*.15,1,0,0,9]:[1,0,0,z,x,(z-1)*.15,9]}),sc=(p,m,w,z,x,X,sd)=>n=>S(p,m,w,cam(n,z,typeof x=='number'?x:0),X||{},sd||2);
 const B=[0,-.45,.72],SU=[0,-.17,.38];
 put('gen.1:26',n=>S('garden','dawn',{adam:[0,-.18,.37],glory:[.05,.14,.6]},{...HOLD('adam'),...q('light'),c:[1.2,0,-.02,1.0,0,.02,10]},{glow:1.4,fog:.5},3.4));put('gen.1:27-28',n=>S('garden','dawn',{adameve:0,glory:[0,.18,.6]},{...q('light'),...cam(n,1.12)},{glow:1.25,birds:1},3.4));
 put('gen.3:20',sc('garden','evening','adameve',1.1));put('gen.5:1-2',sc('garden','day','adameve',1.12));
 put('gen.8:20',n=>S('mount','dawn',{elijahpray:0,fire:[.10,-.075,.24]},{...q('light'),...cam(n,1.15)},{bow:1,glow:1.1},1.2));
 for(const r of['gen.12:7-8','gen.13:18','gen.26:25','gen.35:7'])put(r,sc('camp',/12|35/.test(r)?'evening':'dawn','elijahpray',1.16));
 put('gen.42:24',sc('palace','day','josegypt',1.18));put('gen.43:30',sc('palace','evening','josegypt',1.2));put('gen.50:17',sc('palace','evening','josegypt',1.16));
 for(const r of['exo.8:8-9,25-28','exo.9:27-29','exo.10:3,16,24-26,28-29','exo.11:4,8','exo.12:31'])put(r,(n,v)=>S('palace',/12|11|10:2/.test(r)?'night':n%2?'evening':'day','letgo',{c:n%2?[1.05,.03,0,1.16,.06,.02,9]:[1,0,0,1.15,-.06,.02,9]},{},3.3));
 for(const r of['exo.8:15,32','exo.9:7,34','exo.10:20,27'])put(r,n=>S('palace','evening','pharno',{q:[['rumble',.2]],c:[1.05,0,.01,1.45,0,.09,8]},{},3.3));
 put('exo.32:6,18-19',n=>S('camp','evening',{baaldance:0,calf:[.0,-.12,.22]},{q:[['steps',.1]],...cam(n,1.15)},{},2));
 for(const[r,p,m]of[['lev.9:24','camp','day'],['num.16:22','camp','evening'],['num.20:6','camp','day'],['2ch.7:3','temple','day'],['2ch.20:18','city','day'],['neh.8:6','city','dawn']])put(r,n=>S(p,m,{falldown:0,glory:[0,.18,.6]},{q:[['light',0],['thud',1.4]],c:[1,0,.03,1.18,0,-.02,8]},{glow:1.2}));
 put('mat.17:6',n=>S('mount','dawn',{falldown:0,glory:[0,.18,.6]},{q:[['light',0],['thud',1.4]],c:[1,0,.03,1.18,0,-.02,8]},{glow:1.3}));
 put('rut.3:1-5,16-18',n=>S('room',n%2?'evening':'day','ruthvow',cam(n,1.14),{},2.2));put('rut.3:9-11',n=>S('field','night','boazruth',{c:n%2?[1.4,-.07,.08,1.1,0,.01,9]:[1.05,0,0,1.35,.05,.02,9]},{stars:1},2.2));put('rut.4:13',sc('village','dawn','boazruth',1.2));
 put('1ki.17:1',sc('palace','day','elijahcall',1.15));put('1ki.21:20',sc('field','evening','elijahcall',1.15));
 put('est.1:12',sc('palace','evening','kingrage',1.18));put('est.2:17',n=>S('palace','day','estherking',{...END('estherking'),...q('light'),c:[1.0,0,0,1.35,.0,.05,9]},{},3.7));put('est.4:16',sc('palace','evening','estherface',1.18));put('est.8:3,5-6',sc('palace','day','estherface',1.16));put('est.8:4',n=>S('palace','day','estherking',{...q('light'),c:[1.0,0,0,1.25,0,.04,8]},{},3.7));
 put('dan.4:19,24-27',(n)=>S('palace',n>2?'evening':'day','danread',cam(n,1.12,n%4?-.05:.05),{},4.1));put('mat.2:16',sc('palace','night','kingrage',1.2));
 for(const[r,m]of[['mat.12:23','day'],['mrk.1:27','day'],['mrk.2:12','day'],['luk.4:36','day'],['luk.5:26','evening'],['luk.9:43','day']])put(r,n=>S(/1:27|4:36/.test(r)?'city':'village',m,{amazed:B},PAN(r.length%2?.10:-.10,8,1.05)));
 for(const r of['mat.14:19','mat.15:36','mrk.6:41','mrk.8:6','luk.9:16','jhn.6:11'])put(r,n=>S('meadow',/14|6:41/.test(r)?'evening':'day','breadbreak',{...q(['light',1.8]),...cam(n,1.12)}));put('jhn.6:35,48,51',n=>S('city','day','breadbreak',{...q('light'),...cam(n,1.16)},{glow:1.1},2.4));
 put('mrk.14:17,20',n=>S('room','night',{supper:n?SU:[0,-.15,.30]},cam(n,1.3),{},6.2));put('mrk.14:18',n=>S('room','night',{supper:SU},{c:[1.3,0,.06,1.6,0,.11,8]},{},6.2));put('mrk.14:19,21',sc('room','night','isiti',1.14,.04,0,6.2));put('mrk.14:22',n=>S('room','night','breadbreak',{...q(['light',1.8]),...cam(n)},{},6.2));put('mrk.14:23-25',n=>S('room','night','cupraise',{...q('light'),...cam(n)},{},6.2));
 put('jhn.13:21-22,24',n=>S('room','night',{supper:SU},{c:n%2?[1.5,-.11,.08,1.5,.11,.08,9]:[1.2,0,.04,1.6,0,.11,9]},{},6.2));put('jhn.13:26-27',sc('room','night','isiti',1.16,.05,0,6.2));
 put('1co.11:23-24',n=>S('room','night','breadbreak',{...q(['light',1.8]),...cam(n)},{},6.2));put('1co.11:25-26',n=>S('room','night','cupraise',{...q('light'),...cam(n)},{},6.2));put('luk.24:30',n=>S('room','evening','breadbreak',{...q(['light',1.8]),c:[1.0,0,0,1.18,0,.02,8]},{},6.2));
 put('luk.18:13',n=>S('temple','evening','sonsay',{c:[1.0,0,0,1.18,0,.02,9]}));
 put('act.1:13-14',n=>S('room','evening',{upperroom:[0,-.165,.345]},cam(n,1.25),{},6.2));put('act.1:15-16,20-22',n=>S('room','day','peterspeaks',cam(n,1.12),{},6.2));put('act.3:10',n=>S('temple','day',{amazed:B},PAN(.10,8)));put('act.3:12-13,15-16,18-19',n=>S('temple','day','peterspeaks',cam(n,1.14)));
 put('act.4:8,10,12',n=>S('palace','day','peterspeaks',cam(n,1.14)));put('act.4:31',n=>S('room','evening',{upperroom:[0,-.165,.345],glory:[0,.24,.5]},{q:[['rumble',0],['rush',.3]],c:[1.18,0,.04,1,0,.02,7]},{quake:1,glow:1},6.2));put('act.5:29',sc('palace','day','peterspeaks',1.15));put('act.10:34-36,38,40,42-43',n=>S('room','day','peterspeaks',cam(n,1.14)));o['1sa']={...(ACTS['1sa']||{}),...(o['1sa']||{})};const putx=(ref,f)=>{const[k,vs]=ref.split(':'),c=o[k]??={};let n=0;for(const p of vs.split(',')){const[x,y]=p.split('-').map(Number);for(let v=x;v<=(y||x);v++)c[v]=[[0,f(n++,v)]]}};putx('1sa.17:8-11',sc('field','day','goliathcry',1.2));putx('1sa.17:40-48',sc('field','day','davidrun',1.25));o['gen']={...(ACTS['gen']||{}),...(o['gen']||{})};o['luk']={...(ACTS['luk']||{}),...(o['luk']||{})};putx('gen.8:20-22',sc('field','day','noahpray',1.2));putx('gen.9:12-16',sc('field','day','noahrainbow',1.2));putx('luk.2:6-7,16',sc('village','day','manger',1.2));putx('luk.10:30-35',sc('road','day','samaritan',1.2));o['jhn']={...(ACTS['jhn']||{}),...(o['jhn']||{})};putx('jhn.20:11-16',sc('field','day','emptytomb',1.2));o['jon']={...(ACTS['jon']||{}),...(o['jon']||{})};putx('jon.4:5-8',sc('field','day','gourd',1.2));putx('gen.28:12-13',sc('desert','evening','ladder',1.2));o['mrk']={...(ACTS['mrk']||{}),...(o['mrk']||{})};o['dan']={...(ACTS['dan']||{}),...(o['dan']||{})};putx('dan.6:16-17,22-23',sc('pit','day','liondens',1.2));o['mat']={...(ACTS['mat']||{}),...(o['mat']||{})};o['luk']=o['luk'];putx('luk.19:4-6',sc('road','day','zacch',1.2));}
/* ---------- Matthew 14: walking on the water, with the finer figures on the real sea ---------- */
{const W=ACTS['mat.14'],v={},sea=(who,h={},r={})=>({...W[27][0][1],a:{},f:{},g:.3,...h,s:who.pfear===0?{pfear:[.02,-.50,.80]}:who,x:{...W[27][0][1].x,...r}}),BT=[-.17,-.03,.20],J=(x,y,z)=>({boat:BT,jwater:[x,y,z],glory:[x,y+z*.565,.13]});
 v[25]=[W[25][0],[.36,sea({boat:[-.13,-.04,.22],jwater:[.09,-.10,.26]},{a:{jwater:[['show',0,1.6]]},g:.4,q:[['light',.2]],c:[1.05,0,.02,1.35,.06,.02,8]},{wave:.5})]];
 v[27]=[[0,sea(J(.03,-.17,.42),{g:.45,...q('light'),c:[1.0,0,.03,1.55,.03,.12,9]},{wave:.35,glow:1.2})]];
 v[28]=[[0,sea({pfear:0},{c:[1.0,0,.0,1.12,0,.02,8]},{wave:.6})]];
 v[29]=[[0,sea(J(.02,-.17,.42),{g:.5,...q('light'),c:[1.5,.03,.12,1.15,.02,.05,5]},{wave:.35,glow:1.2})],W[29][1]];
 v[30]=[[0,sea({pfear:0},{q:[['whoosh',0],['rumble',.7]],c:[1.02,0,0,1.22,0,.04,6]},{wave:.9,storm:.8,rain:.6})],[.55,W[30][1][1]]];
 v[31]=[[0,sea({caught:[0,-.19,.44],glory:[-.035,.045,.13]},{g:.55,q:[['light',.5],['rush',.1]],c:[1.0,0,.03,1.22,0,.05,6]},{wave:.55,storm:.3,glow:1.2})],[.5,sea({caught:[0,-.19,.44],glory:[-.035,.045,.13]},{g:.6,c:[1.55,-.02,.13,1.35,0,.09,8]},{wave:.3,glow:1.25})]];
 o['mat.14']={...(o['mat.14']||{}),...v};}
/* ---------- the matched verses in acts3.js ---------- */
if(typeof M3!='undefined'){const W3={amazed:[0,-.45,.72],brothers:[0,-.45,.72],supper:[0,-.17,.38],upperroom:[0,-.165,.345]},ONE={abraise:1,cainstrike:1,adam:1,runembrace:1};
 for(const k in M3){const t=ACTS[k]||{},c=o[k]??={};let n=0;for(const[x,y,p,h,s]of M3[k])for(let v=x;v<=y;v++){n++;if(t[v]||c[v])continue;if(s=='walkwater'){const w=o['mat.14'];c[v]=n%3==1?w[25]:n%3==2?w[27]:[[0,ACTS['mat.14'][32][0][1]]];continue}if(s=='stormcalm'){c[v]=ACTS['mrk.4'][n%2?39:41];continue}if(s=='noahark'){c[v]=ACTS['gen.7'][[7,8,9][n%3]];continue}const z=W3[s],pan=s=='amazed'||s=='brothers',w=pan?1.08:s=='supper'?1.4:s=='upperroom'?1.25:1.14,e=(w-1)*.15;
  c[v]=[[0,S(p,h,z?{[s]:z}:s,{...(pan?PAN(n%2?.10:-.10,9,w):{c:n%2?[1,0,0,w,0,e,9]:[w,0,e,1,0,0,9]}),...(ONE[s]?{a:{[s]:[['play',0,.01,'x']]}}:{})},{},p=='room'?6.2:2.6)]]}}}
return o})());
