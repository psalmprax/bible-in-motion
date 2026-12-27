import asyncio
from playwright.async_api import async_playwright
M="""window.said=[];const V=[{name:'Test English',lang:'en-US'}];Object.defineProperty(window,'speechSynthesis',{value:{speaking:false,getVoices:()=>V,cancel(){this.x=1;this.speaking=false},speak(u){this.x=0;this.speaking=true;said.push(u.text.slice(0,60));let i=0;const t=()=>{if(this.x)return;if(i>=u.text.length){this.speaking=false;u.onend&&u.onend();return}u.onboundary&&u.onboundary({charIndex:i});i=u.text.indexOf(' ',i+1);if(i<0)i=u.text.length;else i++;setTimeout(t,60)};setTimeout(t,50)}}});window.SpeechSynthesisUtterance=function(t){this.text=t}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':780});x.on('pageerror',lambda e:print('ERR',e));await x.add_init_script(M)
        await x.goto('http://localhost:8124/pub/index.html');await x.wait_for_timeout(1500);await x.click('#lg');await x.click('#lglist [data-l=yo]');await x.wait_for_timeout(700)
        await x.click('#ways [data-lib=stories]');await x.fill('#find','goliati');await x.wait_for_timeout(500);print('native search:',await x.inner_text('#shelf button >> nth=0'));await x.click('#shelf button >> nth=0');await x.wait_for_timeout(3500)
        print('note',await x.is_visible('#nov'),'english button',await x.is_visible('#noven'));await x.click('#noven');await x.wait_for_timeout(5500)
        print('spoken:',await x.evaluate('said'));print('caption:',await x.inner_text('#cap'),'|',await x.inner_text('#sref'))
        await x.wait_for_timeout(4000);print('later:',await x.evaluate('said.slice(-1)'),await x.inner_text('#sref'));await b.close()
asyncio.run(main())
