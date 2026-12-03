import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
import asyncio,json,sys
from playwright.async_api import async_playwright
real=json.loads(open(HERE+'/cloud.json').read())
st=real['state']; st.update({'onb':1,'tut':99,'gz':'2099-01-01','ns':1,'fqOffer':1,'found':{'sueno':'2026-12-02','alimentacion':'2026-12-01','ejercicio':'2026-12-01'},'lots':{},'bgrant':2,'coins':300}); st['av']['name']='Cris'; st['pet']={'k':'perro','name':'Toby','asked':True}; st['set']['cycle']='dia'
st['log']={'2026-12-01':['a1'],'2026-11-30':['a1'],'2026-11-29':['a1']}
GFX=sys.argv[1] if len(sys.argv)>1 else 'pixel'
st['set']['gfx']=GFX
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        for dev,(w,h,d) in {'iphone':(390,844,3),'ipadH':(1180,820,2)}.items():
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=True)
            errs=[]
            pg.on('pageerror',lambda e: errs.append('PAGEERR '+str(e)))
            await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(st)))
            await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2000)
            await pg.screenshot(path=f'{HERE}/p_{GFX}_{dev}_title.png')
            await pg.evaluate("document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(600)
            # la Gaceta se abre sola el primer día: cerrarla para fotografiar el mundo
            await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()"); await pg.wait_for_timeout(400)
            await pg.evaluate("(()=>{const v=window.__villa,b=v.bld.alimentacion;v.P.x=b.door.x-60;v.P.y=b.door.y+70;v.P.path=null})()"); await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f'{HERE}/p_{GFX}_{dev}_world.png')
            print(dev,GFX,errs or 'noerr')
            await pg.close()
        await b.close()
asyncio.run(main())
