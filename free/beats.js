/* The assistant director. mkbeats.js has read all 31,102 verses and noted who speaks, bows, trembles, rises, or comes in, and at which word.
   Here those notes become moments: figures enter on their own name, the camera turns to whoever is speaking, and long verses change shot where the reader breathes. */
let BEATS=null;const enliven=(()=>{const SN=['rumble','rush','whoosh','thud','crash','steps'],EASE={G:1.1,'*':1.5};
const parse=(s,N)=>{const o=[];let i=0;while(i<s.length){const k=s[i],p=parseInt(s.slice(i+1,i+3),36)/1295;i+=3;if(k=='"')o.push([p,k,SN[+s[i++]]]);else if(k=='G'||k=='*')o.push([p,k]);else{o.push([p,k,N[parseInt(s.slice(i,i+2),36)]]);i+=2}}return o};
return(Z,b,c,i,text,FIG)=>{if(!BEATS||Z.length>1)return Z;const z=Z[0][1];if(z.a||z.c)return Z;const row=(BEATS.r??={})[b+c]??=(BEATS.b[b]?.[c-1]||'').split(';'),S=z.s||{},ops=parse(row[i]||'',BEATS.n).filter(o=>!o[2]||o[1]=='"'||S[o[2]]),W=text.split(' '),n=W.length;
 /* where this language pauses */
 const brk=[];W.forEach((w,j)=>{if(j>2&&j<n-3&&/[,;:.?!،؛؟।…»”]$/.test(w))brk.push([(j+1)/n,/[;:.?!؟।]/.test(w)?1:0])});
 const near=p=>{const q=brk.reduce((a,x)=>Math.abs(x[0]-p)<Math.abs(a-p)?x[0]:a,9);return Math.abs(q-p)<.05?q:p};
 const T=ops.map(o=>({p:o[0],o:[o]})),want=n>34?3:n>20?2:n>10?1:0;
 for(let q=1;q<=want;q++){const m=q/(want+1),gap=Math.max(.13,5/n),k=brk.filter(x=>Math.abs(x[0]-m)<.24&&!T.some(t=>Math.abs(t.p-x[0])<gap)).sort((a,x)=>Math.abs(a[0]-m)-a[1]*.08-(Math.abs(x[0]-m)-x[1]*.08))[0];if(k)T.push({p:k[0],o:[[k[0],'>']]})}
 if(!T.length)return Z;T.sort((a,x)=>a.p-x.p);
 /* moments that fall on almost the same word happen together */
 const M=[];for(const t of T){const l=M.at(-1);if(l&&t.p-l.p<Math.max(.07,2.5/n))l.o.push(...t.o);else M.push(t)}
 const P=Object.keys(S).filter(f=>FIG[f][0]==2&&FIG[f][1]!=14&&FIG[f][1]!=1),kin=t=>P.filter(f=>t.includes(FIG[f][1])),solo=kin([2,15,17]).length?kin([2,15,17]):kin([9]),hide=new Set(ops.filter(o=>o[1]=='+').map(o=>o[2]));if(hide.size&&hide.size>=Object.keys(S).length)hide.delete([...hide][0]);
 const cut=(o,h)=>Object.fromEntries(Object.entries(o).filter(([f])=>!h.has(f))),out=[[0,hide.size?{...z,s:cut(S,hide)}:z]];let h=(b.charCodeAt(0)*7+c*13+i*5)%97,last=null;
 for(const m of M){const a={},q=[...(z.q||[])].slice(0,0),x={...z.x};let k=null,r;
  for(const[,op,f]of m.o){const side=f&&S[f]?(S[f][0]<0?-1:1):1;
   if(op=='+'&&hide.has(f)){hide.delete(f);const g=FIG[f][1];a[f]=[2,9,14,16].includes(g)&&FIG[f][0]==2?[['go',0,g==9?2:2.6,side*.34],['show',0,.5]]:[['show',.05,1.3]];if(g!=14)k=['near',f]}
   else if(op=='!'){a[f]=[['say',0,3.4]];k=[last==f||FIG[f][1]==14?'near':'close',f];last=f}
   else if(op=='~')a[f]=[['start',0,2.4,-side],['shake',.3,2.6]],k??=['near',f];
   else if(op=='v')a[f]=[['bow',0,4.2,-side]],k??=['near',f];
   else if(op=='^')a[f]=f=='moses'?[['play',0,1.6,'raise',1]]:[['lift',0,1.8]],k??=['near',f];
   else if(op=='.')a[f]=[['start',0,1.8,side],['shake',0,.8]];
   else if(op=='x')a[f]=[['strike',0,.9,-side]],k??=['near',f];
   else if(op=='"')q.push([f,0]);
   else if(op=='G'){m.g=.55;r={glow:1};k=['tilt',null,1]}
   else if(op=='*'){m.g=.8;r={glow:.6};q.push(['light',0]);k??=['wide',null]}}
  if(!k){h++;const f=solo.length?solo[(h>>1)%solo.length]:Object.keys(S).find(f=>FIG[f][1]==14&&!hide.has(f))||P[0];k=f?[['close','wide','near','drift'][h%4],f,h%2?1:-1]:[['drift','wide','tilt'][h%3],null,h%2?1:-1]}
  const o={...z,x,s:cut(S,hide),k};if(Object.keys(a).length)o.a=a;if(q.length)o.q=q;else delete o.q;if(r)o.r=r;if(m.g)o.g=m.g;out.push([m.p,o])}
 return out}})();if(typeof module!='undefined')module.exports={enliven,use:b=>BEATS=b};
