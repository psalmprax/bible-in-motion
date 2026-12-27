import os,re,gzip,base64
R='desk/web/';h=open(R+'index.html',encoding='utf8').read();b=lambda x:base64.b64encode(x).decode()
h=re.sub(r"url\((fonts/[^)]+)\)",lambda m:"url(data:font/woff2;base64,"+b(open(R+m[1],'rb').read())+")",h)
D=[]
for d in('text','i18n','art'):
    for f in sorted(os.listdir(R+d)):
        x=open(R+d+'/'+f,'rb').read();D.append(f'<script type="text/plain" data-f="{d}/{f}">{b(x if d=="art" else gzip.compress(x,9))}</script>')
shim="""<script>/* everything is inside this one file: these two lines hand the page its own data instead of asking a server */
{const M={};for(const s of document.querySelectorAll('script[data-f]'))M[s.dataset.f]=s;const F=window.fetch.bind(window);
window.fetch=async(u,o)=>{const k=String(u.url||u),s=M[k];if(!s)return /^(text|i18n)\\//.test(k)?new Response('',{status:404}):F(u,o);const y=atob(s.textContent),a=new Uint8Array(y.length);for(let i=0;i<y.length;i++)a[i]=y.charCodeAt(i);return new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('gzip')),{headers:{'content-type':'application/json'}})};
const P=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{get(){return P.get.call(this)},set(v){const s=M[v];P.set.call(this,s?'data:image/webp;base64,'+s.textContent:v)}})}</script>"""
i=h.index('<script src="anims.js">');js=lambda m:'<script>'+open(R+m[1],encoding='utf8').read().replace('</script','<\\/script')+'</script>'
body=re.sub(r'<script src="(\w+\.js)"></script>',js,h[i:]);h=h[:i]+'\n'.join(D)+shim+body
open('Bible-in-Motion.html','w',encoding='utf8').write(h);print('%.1f MB'%(os.path.getsize('Bible-in-Motion.html')/1e6),len(D),'files; still external:',re.findall(r'(?:src|href)="(?!https?:|data:|#)[^"]+"',h[:i])[:5],re.findall(r'charset="?[\w-]+',h[:600]))
