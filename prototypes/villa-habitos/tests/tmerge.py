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
    # tmerge: iPhone e iPad ganan cosas a la vez; nada debe perderse al unir (v33)
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        ipad,e1=await page(b,'ipad',cris)
        await ipad.evaluate("document.querySelector('[data-act=keepLocal]').click()"); await ipad.wait_for_timeout(2500)
        phone,e2=await page(b,'phone',None); await phone.wait_for_timeout(2500)
        for pg in (ipad,phone): await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()")
        c0=json.loads(await S(ipad,"S.coins")); r0=json.loads(await S(ipad,"S.res"))
        fails=[]
        # 1) a la vez: iPad marca cx1, celular marca cx2 (antes de que alguno suba)
        await ipad.evaluate("window.__villa.toggleHabit('ejercicio','cx1')")
        await phone.evaluate("window.__villa.toggleHabit('alimentacion','cx2')")
        gi=json.loads(await S(ipad,"S.coins"))-c0; gp=json.loads(await S(phone,"S.coins"))-c0
        rg=sum(json.loads(await S(ipad,"S.res")).values())+sum(json.loads(await S(phone,"S.res")).values())-2*sum(r0.values())
        await ipad.wait_for_timeout(6000)
        ci=json.loads(await S(ipad,"S.coins")); cp=json.loads(await S(phone,"S.coins")); cc=DB['doc']['state']['coins']
        print('1 ganó iPad',gi,'celular',gp,'| monedas iPad',ci,'celular',cp,'nube',cc,'esperado',c0+gi+gp)
        if not (ci==cp==cc==c0+gi+gp): fails.append('monedas no suman lo de ambos equipos')
        ri=json.loads(await S(ipad,"S.res"))
        if sum(ri.values())!=sum(r0.values())+rg: fails.append('materiales no suman: %s vs %s'%(ri,r0))
        # 2) a la vez: celular desmarca cx2 e iPad desmarca cx1: ninguno debe volver
        TK="(d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'))(new Date(Date.now()-4*3600e3))"
        c1=ci
        await phone.evaluate("window.__villa.toggleHabit('alimentacion','cx2')")
        await ipad.evaluate("window.__villa.toggleHabit('ejercicio','cx1')")
        dp=json.loads(await S(phone,"S.coins"))-c1; di=json.loads(await S(ipad,"S.coins"))-c1
        await ipad.wait_for_timeout(7000)
        li=json.loads(await S(ipad,"S.log["+TK+"]||[]")); lp=json.loads(await S(phone,"S.log["+TK+"]||[]"))
        ci=json.loads(await S(ipad,"S.coins")); cp=json.loads(await S(phone,"S.coins"))
        print('2 hoy iPad',li,'celular',lp,'monedas',ci,cp,'esperado',c1+di+dp)
        if li or lp: fails.append('desmarcar a la vez: el hábito vuelve a aparecer')
        if not (ci==cp==c1+di+dp): fails.append('monedas tras desmarcar a la vez no cuadran')
        print('errs',e1,e2)
        print('MERGE FAILS',fails)
        await b.close()
asyncio.run(main())
