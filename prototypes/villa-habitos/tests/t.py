import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
import asyncio,sys,json
from playwright.async_api import async_playwright
cloud=open(HERE+'/cloud.json').read()
MOCK="""(()=>{let DOC=%s;window.claude={use:(n)=>new Promise(r=>setTimeout(()=>r(n==='db'?{doc:(p)=>({get:async()=>({exists:!!DOC,data:()=>JSON.parse(JSON.stringify(DOC))}),set:async(d)=>{DOC=JSON.parse(JSON.stringify(d))},onSnapshot:(cb)=>{setTimeout(()=>cb({exists:!!DOC,data:()=>DOC}),50);return()=>{}}})}:null),300))}})()"""%cloud
async def run(b,name,w,h,dpr,local):
    pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=True)
    errs=[]
    pg.on('pageerror',lambda e: errs.append('PAGEERR: '+str(e)))
    pg.on('console',lambda m: errs.append('CONSOLE '+m.type+': '+m.text) if m.type in('error','warning') else None)
    await pg.add_init_script(MOCK)
    if local: await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(json.loads(cloud)['state'])))
    await pg.goto('http://localhost:'+PORT+'/index.html')
    await pg.wait_for_timeout(3500)
    await pg.screenshot(path=f'{HERE}/{name}.png')
    print(name, errs[:6] or 'noerr')
    await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        await run(b,'fresh',390,844,2,False)
        await run(b,'local',390,844,2,True)
        await b.close()
        try:
            wk=await p.webkit.launch()
            await run(wk,'wk_fresh',390,844,2,False)
            await wk.close()
        except Exception as e: print('webkit n/a',str(e)[:120])
asyncio.run(main())
