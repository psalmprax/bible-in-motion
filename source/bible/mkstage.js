/* builds text/st0..9.json: for each verse only the words the staging reacts to, then checks that every scene comes out the same */
const fs=require('fs'),zlib=require('zlib'),{direct}=require('./direct.js'),B=require('./books.json'),E=fs.readFileSync('engine.js','utf8');
const FIG=eval('(()=>{const FAR=0,SEA=1,GND=2;'+E.match(/const FIG=\{[\s\S]*?\};/)[0]+'return FIG})()');
const PK=JSON.parse(fs.readFileSync('pub/index.html','utf8').match(/const PK=(\{.*?\})/)[1]);
let on=false,seen;const T0=RegExp.prototype.test,X0=RegExp.prototype.exec;
RegExp.prototype.test=function(s){const r=T0.call(this,s);if(on&&r&&seen.has(s)){const m=X0.call(new RegExp(this.source,this.flags.replace('g','')),s);const look=/\(\?[=!<]/.test===undefined?0:this.source.includes('(?=')||this.source.includes('(?!')||this.source.includes('(?<');seen.get(s).push([m.index,m.index+m[0].length,look])}return r};
const out={},J=JSON.stringify;let full=0,bytes=0;
for(const[b,,n]of B){const V=JSON.parse(fs.readFileSync(`site/text/${b}-en.json`));out[b]=[];for(let c=1;c<=n;c++){const v=V[c-1];seen=new Map(v.map(t=>[t,[]]));on=true;const ref=direct(b,c,v,FIG).map(J);on=false;
 let S=v.map(t=>{const sp=seen.get(t);if(!t||!sp.length)return'';const k=new Uint8Array(t.length);for(let[a,z,look]of sp){if(look){for(let w=0;w<2;w++){a=t.lastIndexOf(' ',a-2)+1;const e=t.indexOf(' ',z+1);z=e<0?t.length:e}}while(a>0&&/\w/.test(t[a-1]))a--;while(z<t.length&&/\w/.test(t[z]))z++;k.fill(1,a,z)}let o='',g=0;for(let i=0;i<t.length;i++)if(k[i]){if(g&&o)o+='·';o+=t[i];g=0}else g=1;return o.replace(/·/g,' . ')});
 for(let pass=0;pass<4;pass++){const now=direct(b,c,S,FIG).map(J);let bad=0;now.forEach((x,i)=>{if(x!=ref[i]){bad++;for(const q of[i,i-1,i+1])if(v[q]!==undefined&&S[q]!=v[q]){S[q]=v[q];full++}}});if(!bad)break;if(pass==3){console.log('still different',b,c);S=v}}
 out[b].push(S)}}
let same=0,diff=0;for(const[b,,n]of B){const V=JSON.parse(fs.readFileSync(`site/text/${b}-en.json`));for(let c=1;c<=n;c++){const a=direct(b,c,V[c-1],FIG).map(J),z=direct(b,c,out[b][c-1],FIG).map(J);a.forEach((x,i)=>x==z[i]?same++:diff++)}}
{const s=J(out);fs.writeFileSync('pub/text/stage.json',s);bytes=zlib.gzipSync(s).length}
console.log('verses identical',same,'different',diff,'| kept whole',full,'| size',(bytes/1e6).toFixed(2),'MB instead of 1.21');
