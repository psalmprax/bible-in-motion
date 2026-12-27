import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for port,nm in((8128,'real'),(8124,'free')):
            x=await b.new_page(viewport={'width':360,'height':640})
            try:
                await x.goto(f'http://localhost:{port}/t.html');await x.wait_for_function('typeof E!="undefined"')
                print(nm,await x.evaluate("""async()=>{const st=await(await fetch('text/stage.json')).json();const o=[];for(const[b,c,v]of[['mat',5,1],['psa',122,3],['mrk',4,39]]){const z=direct(b,c,st[b][c-1],E.FIG)[v-1][0][1];E.rest(true);E.cinema(true);E.fix(360,640);E.show(z,true);for(let k=0;k<80&&!E.ready;k++)await new Promise(r=>setTimeout(r,100));E.show(z,true);E.tick(.5);const gl=E.canvas.getContext('webgl2'),px=new Uint8Array(4);const t=performance.now();for(let i=0;i<12;i++){E.tick(.034);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)}o.push(Math.round((performance.now()-t)/12))}return o}"""),'ms per picture')
            except Exception as e:print(nm,str(e)[:200])
        await b.close()
asyncio.run(main())
