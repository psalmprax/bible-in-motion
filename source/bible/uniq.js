const{direct,ALL}=require('./direct.js'),CH=require('./chapters.js'),B=require('./books.json');const fs=require('fs'),E=fs.readFileSync('engine.js','utf8');
const FIG=eval("(()=>{const FAR=0,SEA=1,GND=2;"+E.match(/const FIG=\{[\s\S]*?\};/)[0]+"return FIG})()");
const cnt=k=>{const m={};k.forEach(x=>m[x]=(m[x]||0)+1);return m},rep=(n,k)=>{const m=cnt(k),v=Object.entries(m).sort((a,b)=>b[1]-a[1]);console.log(n,'total',k.length,'distinct',v.length,'used once',v.filter(x=>x[1]==1).length,'top',v.slice(0,6).map(x=>x.join(' x')).join(' ; '))};
const c=[];for(const b in CH)CH[b].forEach(x=>c.push([x.place,x.hour,[...x.cast].sort()].join('|')));rep('chapters',c);
rep('stories',ALL.map(x=>[x.place,x.hour,[...x.cast].sort()].join('|')));
rep('place+hour (chapters)',c.map(x=>x.split('|').slice(0,2).join('|')));
const pic=[],look=[],per=[];for(const[b,,n]of B){const T=JSON.parse(fs.readFileSync(`site/text/${b}-en.json`));for(let i=1;i<=n;i++){let last='';const s=new Set;for(const z of direct(b,i,T[i-1],FIG)){const j=JSON.stringify(z[0][1]);const q=z[0][1],{seed,...x}=q.x,l=q.m+JSON.stringify(x)+Object.keys(q.s).sort();s.add(l);if(j!=last){pic.push(j);look.push(l)}last=j}per.push(s.size)}}
rep('exact pictures',pic.map(x=>x.length+x));const m=cnt(look),v=Object.values(m).sort((a,b)=>b-a);console.log('looks shown',look.length,'distinct',v.length,'once',v.filter(x=>x==1).length,'top',v.slice(0,5));per.sort((a,b)=>a-b);console.log('looks per chapter median',per[per.length>>1],'only one',per.filter(x=>x==1).length)
