import asyncio,json,base64,wave,struct
from playwright.async_api import async_playwright
JS="""async n=>{let C;const M=new Proxy(window.setTimeout,{});window.AudioContext=function(){return C=new OfflineAudioContext(1,44100*9,44100)};const cv=document.createElement('canvas');document.body.append(cv);const e=Engine(cv);e.show({m:'day'},true);e.sound(true);if(n){const q=[];C.suspend(2.5).then(()=>{const o=window.setTimeout;window.setTimeout=(f,ms)=>{q.push([ms/1000,f])};e.fx(n);window.setTimeout=o;C.resume()});for(const k of[.38,.62,.76,1.14,1.24,1.86,2.48])C.suspend(2.5+k).then(()=>{for(const x of q)if(Math.abs(x[0]-k)<.01)x[1]();C.resume()})}
const b=await C.startRendering();const H=new OfflineAudioContext(1,44100*9,44100),s=H.createBufferSource();s.buffer=b;let f=s;for(let i=0;i<2;i++){const h=H.createBiquadFilter();h.type='highpass';h.frequency.value=280;f.connect(h);f=h}f.connect(H.destination);s.start();const p=(await H.startRendering()).getChannelData(0),d=b.getChannelData(0);const L=(x,a,z)=>{let m=0;for(let t=a;t<z;t+=.1){let s=0;for(let i=t*44100|0;i<(t+.1)*44100;i++)s+=x[i]*x[i];m=Math.max(m,Math.sqrt(s/4410))}return m};let pk=0;for(const x of d)pk=Math.max(pk,Math.abs(x));return{pk:+pk.toFixed(2),bed:+L(p,1.5,2.4).toFixed(4),fx:+L(p,2.5,8.5).toFixed(4),full:+L(d,2.5,8.5).toFixed(4)}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for n in(None,'thud','hit','whirl','whoosh','rumble','stone','rush','crash','light','steps'):
            x=await b.new_page();await x.goto('http://localhost:8124/stage.html');await x.wait_for_timeout(300);r=await x.evaluate(JS,n);print(f"{str(n):7}",r,'x louder than background on a phone:',round(r['fx']/max(r['bed'],1e-5),1));await x.close()
        await b.close()
asyncio.run(main())
