import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
import asyncio,json
from playwright.async_api import async_playwright
real=json.loads(open(HERE+'/cloud.json').read())
st=real['state']; st.update({'onb':1,'tut':99,'gz':'2099-01-01','ns':1,'fqOffer':1,'found':{'sueno':'2026-12-02','educacion':'2026-12-01'},'lots':{},'bgrant':2,'coins':100}); st['av']['name']='Cris'; st['pet']={'k':'perro','name':'Toby','asked':True}; st['set']['cycle']='dia'
st['st']['educacion']={'xp':50,'habits':[{'id':'q1','n':'Estudiar con foco','d':3,'days':[0,1,2,3,4,5,6],'c':'2026-11-20','mini':'25 min','wq':600,'u':'min'}]}
st['st']['ejercicio']={'xp':0,'habits':[{'id':'g1','n':'Gimnasio','d':2,'days':[0,1,2,3,4,5,6],'c':'2026-11-20','mini':'','fq':4}]}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True)
        errs=[]
        pg.on('pageerror',lambda e: errs.append('PAGEERR '+str(e)))
        await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(st)))
        await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(600)
        await pg.evaluate("window.__villa.openStation('educacion')"); await pg.wait_for_timeout(700)
        await pg.evaluate("document.querySelector('#sheet [data-act=toggle][data-h=q1]').click()"); await pg.wait_for_timeout(700)
        print('SHEET:', (await pg.evaluate("document.querySelector('#sheet').innerText")).replace(chr(10),' | ')[:300])
        for v in ['60','120']:
            await pg.evaluate(f"document.querySelector('#sheet [data-act=amtAdd][data-v=\"{v}\"]').click()"); await pg.wait_for_timeout(500)
        await pg.screenshot(path=HERE+'/w1.png')
        print('amt', await pg.evaluate("JSON.stringify(window.__villa.S.amt)"), 'log', await pg.evaluate("JSON.stringify(window.__villa.S.log)"))
        await pg.evaluate("document.querySelector('#sheet [data-act=backSt]').click()"); await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelector('#menuBtn').click()"); await pg.wait_for_timeout(500)
        has=await pg.evaluate("!!document.querySelector('[data-act=plan]')")
        if has: await pg.evaluate("document.querySelector('[data-act=plan]').click()"); await pg.wait_for_timeout(700)
        await pg.evaluate("document.querySelector('[data-act=planStep][data-h=g1][data-v=\"-1\"]')&&document.querySelector('[data-act=planStep][data-h=g1][data-v=\"-1\"]').click()"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=HERE+'/w2.png')
        print('fq after step', await pg.evaluate("window.__villa.S.st.ejercicio.habits[0].fq"), errs or 'noerr')
        await b.close()
asyncio.run(main())
