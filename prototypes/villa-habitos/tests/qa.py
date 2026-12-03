import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
import asyncio,json
from playwright.async_api import async_playwright
real=json.loads(open(HERE+'/cloud.json').read())
st=real['state']; st.update({'onb':1,'tut':99,'fqOffer':1,'gz':'2099-01-01'}); st['av']['name']='Cris'; st['pet']={'k':'perro','name':'Toby','asked':True}
st['st']['ejercicio']={'xp':200,'habits':[{'id':'e1','n':'Entrenar 45 min','d':2,'days':[0,1,2,3,4,5,6],'c':'2026-11-20','mini':'10 min','fq':4}]}
st['log']={'2026-12-01':['e1','a1']}; st['coins']=900
ACTS=["menu","city","quests","achs","settings","help","journal","review","album","pet","shop","gazette","goals","cat","stats","avatar"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True)
        errs=[]
        pg.on('pageerror',lambda e: errs.append('PAGEERR '+str(e)))
        pg.on('console',lambda m: errs.append('CONSOLE '+m.text) if m.type=='error' and 'Failed to load' not in m.text else None)
        await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(st)))
        await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelector('#tPlay')&&document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(600)
        # open menu and list acts
        await pg.evaluate("document.querySelector('#menuBtn').click()"); await pg.wait_for_timeout(600)
        menu=await pg.evaluate("[...document.querySelectorAll('#sheet [data-act]')].map(b=>b.dataset.act+'|'+(b.dataset.id||''))")
        print('menu acts',menu)
        for a in menu:
            act,id=a.split('|')
            if act in('close','reset','import','export'):continue
            await pg.evaluate("document.querySelector('#menuBtn').click()"); await pg.wait_for_timeout(400)
            n0=len(errs)
            await pg.evaluate(f"(()=>{{const b=document.querySelector('#sheet [data-act=\"{act}\"]{('[data-id=\"'+id+'\"]') if id else ''}');b&&b.click()}})()"); await pg.wait_for_timeout(700)
            # click every non-destructive button inside resulting sheet once (tabs/segments)
            inner=await pg.evaluate("[...document.querySelectorAll('#sheet [data-act]')].map(b=>b.dataset.act)")
            for ia in set(inner):
                if ia in('otab',):
                    for v in ['hoy','logros','hechos']:
                        await pg.evaluate(f"document.querySelector('#sheet [data-act=otab][data-v={v}]')&&document.querySelector('#sheet [data-act=otab][data-v={v}]').click()"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{HERE}/qa_{act}.png')
            if len(errs)>n0: print('ERR after',act,errs[n0:])
            await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()"); await pg.wait_for_timeout(400)
        # every station
        for sid in ['ejercicio','bienestar','educacion','proyectos','alimentacion','social','sueno','finanzas','salud','metas']:
            n0=len(errs)
            await pg.evaluate(f"window.__villa.openStation('{sid}')"); await pg.wait_for_timeout(450)
            if len(errs)>n0: print('ERR station',sid,errs[n0:])
            await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()"); await pg.wait_for_timeout(300)
        # habit toggle, build, collect all, bus
        n0=len(errs)
        await pg.evaluate("window.__villa.toggleHabit('ejercicio','e1')"); await pg.wait_for_timeout(800)
        await pg.evaluate("(()=>{const v=window.__villa;const f=v.lotsByStation('ejercicio').find(x=>!x.built);v.doBuild(f.key,0)})()"); await pg.wait_for_timeout(800)
        await pg.evaluate("window.__villa.collectAll()"); await pg.wait_for_timeout(500)
        if len(errs)>n0: print('ERR actions',errs[n0:])
        fps=await pg.evaluate("()=>new Promise(res=>{let n=0,t0=performance.now();function f(){n++;if(performance.now()-t0<2000)requestAnimationFrame(f);else res(n/2)}requestAnimationFrame(f)})")
        print('fps',fps,'npcs',await pg.evaluate("window.__villa.S.set.city"),'cars',await pg.evaluate("window.__villa.CARS.length"))
        print('TOTAL ERRORS',len(errs),errs[:8])
        await b.close()
asyncio.run(main())
