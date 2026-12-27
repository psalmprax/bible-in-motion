import asyncio,sys,base64,subprocess,json,re,glob
from playwright.async_api import async_playwright
R=[('gen',2,7,'And man became a living soul',1,4.2),('gen',4,5,'And Cain was very wroth, and his countenance fell',1,4.2),('gen',22,7,'Behold the fire and the wood: but where is the lamb',0,3.6),('gen',22,11,'And the angel of the LORD called unto him out of heaven',0,3.8),('gen',37,3,'And he made him a coat of many colours',0,3.4),('gen',45,14,'And he fell upon his brother Benjamin’s neck, and wept',0,3.6),('exo',5,1,'Let my people go',0,3.4),('rut',1,16,'Whither thou goest, I will go',0,3.6),('1ki',18,38,'Then the fire of the LORD fell',-1,5.0),('est',5,2,'And the king held out to Esther the golden sceptre',1,3.8),('dan',5,5,'In the same hour came forth fingers of a man’s hand, and wrote',0,5.2),('dan',5,27,'TEKEL; Thou art weighed in the balances',0,3.4),('luk',15,20,'And ran, and fell on his neck, and kissed him',1,4.2),('luk',22,15,'With desire I have desired to eat this passover with you',0,4.0),('mat',26,26,'Take, eat; this is my body',0,4.8),('act',2,3,'Cloven tongues like as of fire, and it sat upon each of them',0,4.4)]
N=dict(gen='Genesis',exo='Exodus',num='Numbers',rut='Ruth',psa='Psalm',dan='Daniel',est='Esther',jon='Jonah',luk='Luke',mat='Matthew',jhn='John',act='Acts',rev='Revelation',**{'1ki':'1 Kings','1sa':'1 Samuel','2sa':'2 Samuel','2ch':'2 Chronicles'})
K={}
for f in glob.glob('app/text/kj?.json'):K.update(json.load(open(f)))
w=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('’','').replace("'",''))
for b,c,v,t,_,_ in R:
    s=w(K[b][c-1][v-1])
    if w(t).strip() not in s:print('CHECK',b,c,v,'|',t,'|',K[b][c-1][v-1])
if 'check' in sys.argv:sys.exit()
W,H,F,S=720,1280,30,float(sys.argv[1]) if len(sys.argv)>1 else 3.6
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':W//2,'height':H//2});x.on('pageerror',lambda e:print('ERR',str(e)[:300]));await x.goto('http://localhost:8128/t.html');await x.wait_for_function('typeof E!="undefined"')
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate {F} -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart t/film_raw.mp4',shell=True,stdin=subprocess.PIPE)
        await x.evaluate("""([W,H])=>{E.rest(true);E.cinema(true);E.fix(540,960);const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');window.fr=(t,ref,a)=>{E.tick(1/30);g.globalAlpha=1;g.drawImage(E.canvas,0,0,W,H);const q=g.createLinearGradient(0,H*.66,0,H);q.addColorStop(0,'#07090d00');q.addColorStop(1,'#07090dd8');g.fillStyle=q;g.fillRect(0,H*.66,W,H);g.textAlign='center';g.shadowColor='#000c';g.shadowBlur=16;g.fillStyle='#fffaf0';g.font='700 42px Georgia,serif';const L=[];let l='';for(const w of t.split(' ')){if(g.measureText(l+' '+w).width>W-96){L.push(l);l=w}else l=l?l+' '+w:w}L.push(l);L.forEach((s,i)=>g.fillText(s,W/2,H-150-(L.length-1-i)*54));g.font='600 24px Helvetica,Arial,sans-serif';g.fillStyle='#ffd98a';g.fillText(ref,W/2,H-96);g.shadowBlur=0;if(a<1){g.globalAlpha=1-a;g.fillStyle='#07090d';g.fillRect(0,0,W,H)}return c.toDataURL('image/jpeg',.92).split(',')[1]}}""",[W,H])
        for k,(b_,c,v,t,bt,S_) in enumerate(R):
            n=int(S_*F)
            await x.evaluate("""async([b,c,v,bt])=>{const st=await(await fetch('text/stage.json')).json();const D=direct(b,c,st[b][c-1],E.FIG);window.zz=bt<0?D[v-1]:[[0,D[v-1][bt][1]]];window.kk=0;E.show(zz[0][1],true);for(let i=0;i<150&&!E.ready;i++)await new Promise(r=>setTimeout(r,100));E.show(zz[0][1],true);E.tick(.05);E.canvas.toDataURL();E.tick(bt==1&&b!='luk'?.1:.3)}""",[b_,c,v,bt])
            for i in range(n):
                a=min(1,(i+1)/7,(n-i)/7)
                if i==0:pass
                r=await x.evaluate("([t,r,a,f])=>{let k=0;while(k+1<zz.length&&f>=zz[k+1][0])k++;if(k!=(window.kk||0)&&k){E.show(zz[k][1])}window.kk=k;return fr(t,r,a)}",[t.strip()+'.',f'{N[b_]} {c}:{v} · King James',a,i/n]);ff.stdin.write(base64.b64decode(r))
            print(b_,c,v,flush=True)
        ff.stdin.close();ff.wait();await b.close();print('done')
asyncio.run(main())
