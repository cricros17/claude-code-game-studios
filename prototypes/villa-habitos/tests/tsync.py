import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
import asyncio,json
from playwright.async_api import async_playwright
cloud=json.loads(open(HERE+'/cloud.json').read())
cloud['state']['onb']=1; cloud['state']['tut']=99; cloud['state']['fqOffer']=1
DB={'doc':cloud,'ver':1}
cris=json.loads(json.dumps(cloud['state'])); cris['av']['name']='Cris'; cris['coins']=500; cris['savedAt']=1796250000000
cris['st']['ejercicio']['habits']=[{'id':'cx1','n':'Entrenar','d':2,'days':[0,1,2,3,4,5,6],'c':'2026-11-20','mini':''}]
cris['st']['alimentacion']['habits']=[{'id':'cx2','n':'Tomar 2 L de agua','d':1,'days':[0,1,2,3,4,5,6],'c':'2026-11-20','mini':''}]
cris['log']={'2026-12-01':['cx1','cx2']}; cris['gz']='2099-01-01'; cris['pet']={'k':'perro','name':'Toby','asked':True}
MOCK="""window.claude={use:(n)=>new Promise(r=>setTimeout(()=>r(n==='db'?{doc:(p)=>({get:async()=>{const d=JSON.parse(await window.__dbGet());return{exists:!!d,data:()=>d}},set:async(d)=>{await window.__dbSet(JSON.stringify(d))},onSnapshot:(cb)=>{let v=-1;setInterval(async()=>{const r=JSON.parse(await window.__dbVer());if(r!==v){v=r;const d=JSON.parse(await window.__dbGet());cb({exists:!!d,data:()=>d})}},800);return()=>{}}})}:null),300))};"""
async def page(b,name,local):
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,has_touch=True)
    await ctx.expose_function('__dbGet',lambda: json.dumps(DB['doc']))
    def st(x):
        DB['doc']=json.loads(x); DB['ver']+=1; return 'ok'
    await ctx.expose_function('__dbSet',st)
    await ctx.expose_function('__dbVer',lambda: json.dumps(DB['ver']))
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    await pg.add_init_script(MOCK)
    if local: await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(local)))
    await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2500)
    return pg,errs
async def S(pg,expr): return await pg.evaluate("(()=>{const S=window.__villa.S;return JSON.stringify("+expr+")})()")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        ipad,e1=await page(b,'ipad',cris)
        print('A choose sheet:', await ipad.evaluate("document.querySelector('#sheet').innerText.slice(0,40)"))
        await ipad.screenshot(path=HERE+'/s_choose.png')
        await ipad.evaluate("document.querySelector('[data-act=keepLocal]').click()"); await ipad.wait_for_timeout(2500)
        print('A cloud now:', DB['doc']['state']['av']['name'], DB['doc'].get('gid'))
        phone,e2=await page(b,'phone',None)
        await phone.wait_for_timeout(2000)
        print('B phone:', await S(phone,"[S.av.name,S.coins,Object.keys(S.log),S.gid]"), 'sheet:', await phone.evaluate("document.querySelector('#sheet').classList.contains('on')&&document.querySelector('#sheet').innerText.slice(0,30)"))
        print('B title sync:', await phone.evaluate("(document.querySelector('#tSync')||{}).textContent"))
        # phone marks habit cx2 today
        await phone.evaluate("(()=>{const v=window.__villa;v.toggleHabit('alimentacion','cx2')})()"); await phone.wait_for_timeout(3500)
        print('C ipad log:', await S(ipad,"S.log"), 'cloud log:', DB['doc']['state']['log'])
        # concurrent: both mark different
        await ipad.evaluate("window.__villa.toggleHabit('ejercicio','cx1')"); await ipad.wait_for_timeout(300)
        await phone.wait_for_timeout(4500)
        print('D phone log:', await S(phone,"S.log"), '| ipad log:', await S(ipad,"S.log"))
        print('errs',e1,e2)
        await b.close()
asyncio.run(main())
