import re,os,json,glob,hashlib,shutil,asyncio
from playwright.async_api import async_playwright
F='/home/claude/fonts/';css='';fs=[]
R={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD','latin-ext':'U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02CC,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+2C60-2C7F,U+A720-A7FF','vietnamese':'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'}
for d,fam,ws in(('f/package/files/figtree','Figtree',(400,500,600)),('g/package/files/gentium-book-plus','Gentium Book Plus',(400,700))):
    for w in ws:
        for s,u in R.items():
            p=f'{F}{d}-{s}-{w}-normal.woff2'
            if os.path.exists(p):n=os.path.basename(p);shutil.copy(p,'pwa/fonts/'+n);fs.append('fonts/'+n);css+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(fonts/{n}) format('woff2');unicode-range:{u}}}"
h=open('pub/index.html').read()
h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',f'''<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0b1118"><link rel="icon" href="icons/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="icons/apple-touch-icon.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Bible in Motion"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><style>{css}</style>''',h)
h=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="The whole Bible as moving pictures, in 24 languages.">',h)
h=h.replace('</script></body></html>',"""
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
</script></body></html>""")
assert 'googleapis' not in h
open('pwa/index.html','w').write(h)
json.dump({"id":"./","name":"Bible in Motion","short_name":"Bible in Motion","description":"The whole Bible as moving pictures, in 24 languages.","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#0b1118","theme_color":"#0b1118","lang":"en","categories":["books","education"],"icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open('pwa/manifest.webmanifest','w'),indent=1)
sv=open('/home/claude/logo/sunrise.svg').read();open('pwa/icons/icon.svg','w').write(sv)
async def ic():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,z,k in(('icon-192',192,1),('icon-512',512,1),('apple-touch-icon',180,1),('maskable-512',512,.86),('store-1024',1024,1)):
            x=await b.new_page(viewport={'width':z,'height':z})
            # maskable: same background, book drawn a little smaller so a round mask never cuts it
            v=sv if k==1 else re.sub(r'(<rect [^>]*/>)(.*)</svg>',lambda m:f'{m[1]}<g transform="translate({256*(1-k)} {256*(1-k)+4}) scale({k})">{m[2]}</g></svg>',sv,flags=re.S)
            await x.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{z}px;height:{z}px}}</style>{v}');await x.screenshot(path=f'pwa/icons/{n}.png');await x.close()
        await b.close()
asyncio.run(ic());shutil.move('pwa/icons/store-1024.png','/home/claude/logo/store-1024.png')
core=['./','engine.js','anims.js','direct.js','acts.js','chapters.js','beats.js','plus.js','manifest.webmanifest','icons/icon-192.png']+fs+[f'text/kj{i}.json' for i in range(10)]+['text/stage.json','text/langs.json','text/beats.json']+[a for a in sorted('art/'+os.path.basename(p) for p in glob.glob('pwa/art/*')) if '_' not in a]
extra=[a for a in sorted('art/'+os.path.basename(p) for p in glob.glob('pwa/art/*')) if '_' in a]
H=hashlib.sha1();[H.update(open(p,'rb').read()) for p in sorted(glob.glob('pwa/**/*.*',recursive=True)) if not p.endswith('sw.js')]
open('pwa/sw.js','w').write(f"""/* Keeps the app working without internet. The King James text and all still pictures are saved at install; other languages and the modern English are saved as they are read. */
const V='bim-{H.hexdigest()[:10]}',CORE={json.dumps(core)},EXTRA={json.dumps(extra)};
self.addEventListener('install',e=>e.waitUntil((async()=>{{const c=await caches.open(V);await c.addAll(CORE.map(u=>new Request(u,{{cache:'reload'}})));await self.skipWaiting()}})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{{for(const k of await caches.keys())if(k.startsWith('bim-')&&k!=V)await caches.delete(k);await self.clients.claim();
 /* the moving strips follow once the app is already usable */
 const c=await caches.open(V),n=navigator.connection;if(n&&(n.saveData||/2g/.test(n.effectiveType||'')))return; /* not on a data saver: each strip is then kept when first seen */
 for(const u of EXTRA)if(!await c.match(u))await c.add(u).catch(()=>{{}})}})()));
self.addEventListener('fetch',e=>{{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
 e.respondWith((async()=>{{const c=await caches.open(V),hit=await c.match(e.request.mode=='navigate'?'./':e.request,{{ignoreSearch:true}});if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}})())}});
""")
print(len(core),'files saved offline')
