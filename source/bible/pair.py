import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    s=open('/home/claude/seven/engine.js').read().replace('return{NAMES,','return{AT,NAMES,')
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page();await x.set_content('<canvas id=c style="width:50px;height:50px"></canvas>');await x.add_script_tag(content=s+';window.E=Engine(document.getElementById("c"))')
        d=await x.evaluate("(()=>{const c=document.createElement('canvas');c.width=c.height=512;c.getContext('2d').drawImage(E.AT,512,1024,512,512,0,0,512,512);return c.toDataURL()})()");open('/home/claude/b3d/pair.png','wb').write(base64.b64decode(d.split(',')[1]));await b.close()
asyncio.run(main())
