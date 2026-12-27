import asyncio,os,mimetypes
from playwright.async_api import async_playwright
R='/home/claude/app/and/assets/'
M="""window.log=[];window.AndroidVoice={list:()=>JSON.stringify([{name:'en-x',lang:'en-US',q:400},{name:'sw-x',lang:'sw-TZ',q:300}]),speak(id,t,n,r){log.push([n,t.slice(0,40)]);clearTimeout(this.k);let i=0;const f=()=>{if(i<0){__said('end',id,0);return}__said('boundary',id,i);i=t.indexOf(' ',i+1);if(i>=0)i++;this.k=setTimeout(f,40)};this.k=setTimeout(f,60);return true},stop(){clearTimeout(this.k)},awake(b){log.push(['awake',b])}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));bad=[]
        async def s(r):
            q=r.request.url.split('invalid/')[-1].split('?')[0].split('#')[0]
            if 'bible.in.motion' in r.request.url and os.path.isfile(R+q):await r.fulfill(path=R+q,content_type={'js':'text/javascript','json':'application/json','webp':'image/webp','html':'text/html','woff2':'font/woff2'}.get(q.split('.')[-1]))
            else:bad.append(r.request.url);await r.fulfill(status=404,body='')
        await x.route('**/*',s);await x.add_init_script(M);await x.goto('https://bible.in.motion.invalid/index.html');await x.wait_for_timeout(3000);await x.evaluate("__insets(40,0,24,0)")
        await x.screenshot(path='/home/claude/app/a1.png');await x.click('#lg');await x.click('#lglist [data-l=sw]');await x.wait_for_timeout(600)
        await x.click('#ways [data-lib=stories]');print('back from library',await x.evaluate('__back()'),await x.is_visible('#home'));await x.click('#ways [data-lib=stories]');await x.fill('#find','goliathi');await x.wait_for_timeout(500);await x.click('#shelf button >> nth=0');await x.wait_for_timeout(6500)
        print(await x.evaluate('log'),'|',await x.inner_text('#sref'),'|',await x.inner_text('#cap'));await x.screenshot(path='/home/claude/app/a2.png')
        print('back',await x.evaluate('__back()'),await x.is_visible('#reader'),await x.evaluate('__back()'));await x.wait_for_timeout(500);print('home',await x.is_visible('#home'),'back at home',await x.evaluate('__back()'),'missing',bad);await b.close()
asyncio.run(main())
