import asyncio,json,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':200,'height':300});x.on('pageerror',lambda e:print('ERR',str(e)[:200]))
        await x.goto('http://localhost:8128/t.html');await x.wait_for_function('typeof E!="undefined"');r=await x.evaluate("""async()=>{E.rest(true);const S=await(await fetch('text/stage.json')).json(),P={},K={},F={},ch={};let n=0,c=0,ps=0;for(const b in S)for(let i=0;i<S[b].length;i++){c++;const D=direct(b,i+1,S[b][i],E.FIG);const u=new Set;D.forEach(z=>{for(const[,q]of z){const[a,k]=E.place(q);P[a]=(P[a]||0)+1/z.length;K[k]=(K[k]||0)+1/z.length;u.add(a);for(const f in q.s||{})F[f]=1}n++});for(const a of u)ch[a]=(ch[a]||0)+1;ps+=u.size}return{n,c,avg:ps/c,P,K,ch,F:Object.keys(F)}}""")
        print(r['n'],'verses',r['c'],'chapters',round(r['avg'],1),'places per chapter');print({k:(round(v),r['ch'].get(k)) for k,v in sorted(r['P'].items(),key=lambda q:-q[1])});print({k:round(v) for k,v in r['K'].items()})
        print('no picture yet:',[k for k in r['P'] if k and not os.path.exists(f'app/pl/{k}.webp')],'no figure:',[f for f in r['F'] if not os.path.exists(f'app/art/{f}.webp')]);await b.close()
asyncio.run(main())
