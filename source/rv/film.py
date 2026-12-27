import asyncio,sys,base64,subprocess,json,re,glob
from playwright.async_api import async_playwright
R=[('gen',2,8,'And the LORD God planted a garden eastward in Eden'),('gen',12,1,'Unto a land that I will shew thee'),('exo',14,22,'The children of Israel went into the midst of the sea upon the dry ground'),('num',2,2,'Every man of the children of Israel shall pitch by his own standard'),('rut',2,3,'And she went, and came, and gleaned in the field after the reapers'),('1sa',17,48,'David hasted, and ran toward the army to meet the Philistine'),('2sa',5,7,'Nevertheless David took the strong hold of Zion'),('2ch',7,1,'The glory of the LORD filled the house'),('psa',23,2,'He maketh me to lie down in green pastures'),('dan',5,5,'In the same hour came forth fingers of a man’s hand, and wrote'),('jon',1,4,'But the LORD sent out a great wind into the sea'),('luk',2,8,'Shepherds abiding in the field, keeping watch over their flock by night'),('mat',5,1,'And seeing the multitudes, he went up into a mountain'),('jhn',21,4,'When the morning was now come, Jesus stood on the shore'),('act',16,25,'And at midnight Paul and Silas prayed, and sang praises unto God'),('mat',28,6,'He is not here: for he is risen, as he said'),('rev',21,2,'And I John saw the holy city, new Jerusalem, coming down from God')]
N=dict(gen='Genesis',exo='Exodus',num='Numbers',rut='Ruth',psa='Psalm',dan='Daniel',jon='Jonah',luk='Luke',mat='Matthew',jhn='John',act='Acts',rev='Revelation',**{'1sa':'1 Samuel','2sa':'2 Samuel','2ch':'2 Chronicles'})
K={}
for f in glob.glob('app/text/kj?.json'):K.update(json.load(open(f)))
w=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('’','').replace("'",''))
for b,c,v,t in R:
    s=w(K[b][c-1][v-1])
    if w(t).strip() not in s:print('CHECK',b,c,v,'|',t,'|',K[b][c-1][v-1])
if 'check' in sys.argv:sys.exit()
W,H,F,S=720,1280,24,float(sys.argv[1]) if len(sys.argv)>1 else 3.6
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':W//2,'height':H//2});x.on('pageerror',lambda e:print('ERR',str(e)[:300]));await x.goto('http://localhost:8128/t.html');await x.wait_for_function('typeof E!="undefined"')
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate {F} -c:v mjpeg -i - -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -movflags +faststart Real-View-whole-Bible.mp4',shell=True,stdin=subprocess.PIPE)
        await x.evaluate("""([W,H])=>{E.rest(true);E.cinema(true);E.fix(W,H);const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');window.fr=(t,ref,a)=>{E.tick(1/24);g.globalAlpha=1;g.drawImage(E.canvas,0,0,W,H);const q=g.createLinearGradient(0,H*.66,0,H);q.addColorStop(0,'#07090d00');q.addColorStop(1,'#07090dd8');g.fillStyle=q;g.fillRect(0,H*.66,W,H);g.textAlign='center';g.shadowColor='#000c';g.shadowBlur=16;g.fillStyle='#fffaf0';g.font='700 42px Georgia,serif';const L=[];let l='';for(const w of t.split(' ')){if(g.measureText(l+' '+w).width>W-96){L.push(l);l=w}else l=l?l+' '+w:w}L.push(l);L.forEach((s,i)=>g.fillText(s,W/2,H-150-(L.length-1-i)*54));g.font='600 24px Helvetica,Arial,sans-serif';g.fillStyle='#ffd98a';g.fillText(ref,W/2,H-96);g.shadowBlur=0;if(a<1){g.globalAlpha=1-a;g.fillStyle='#07090d';g.fillRect(0,0,W,H)}return c.toDataURL('image/jpeg',.92).split(',')[1]}}""",[W,H])
        n=int(S*F)
        for k,(b_,c,v,t) in enumerate(R):
            await x.evaluate("""async([b,c,v])=>{const st=await(await fetch('text/stage.json')).json();const D=direct(b,c,st[b][c-1],E.FIG);window.zz=D[v-1];E.show(zz[0][1],true);for(let i=0;i<150&&!E.ready;i++)await new Promise(r=>setTimeout(r,100));E.show(zz[0][1],true);E.tick(.6)}""",[b_,c,v])
            for i in range(n):
                a=min(1,(i+1)/7,(n-i)/7)
                if i==0:pass
                r=await x.evaluate("([t,r,a,f])=>{let k=0;while(k+1<zz.length&&f>=zz[k+1][0])k++;if(k!=(window.kk||0)&&k){E.show(zz[k][1])}window.kk=k;return fr(t,r,a)}",[t.strip()+'.',f'{N[b_]} {c}:{v} · King James',a,i/n]);ff.stdin.write(base64.b64decode(r))
            print(b_,c,v,flush=True)
        ff.stdin.close();ff.wait();await b.close();print('done')
asyncio.run(main())
