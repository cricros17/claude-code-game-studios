import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
# Textos nítidos en modo Pixel (v30): los textos del mundo van en una capa a resolución completa.
import asyncio,json
from playwright.async_api import async_playwright
real=json.loads(open(HERE+'/cloud.json').read())
st=real['state']; st.update({'onb':1,'tut':99,'gz':'2099-01-01','ns':1,'fqOffer':1,'found':{'alimentacion':'2026-12-01'},'lots':{},'bgrant':2}); st['av']['name']='Cris'; st['pet']={'k':'perro','name':'Toby','asked':True}; st['set']['cycle']='dia'
CHECK="""(()=>{const o=document.querySelector('#gtx');if(!o)return {ok:false,why:'sin capa #gtx'};
const vis=getComputedStyle(o).display!=='none';
const d=o.getContext('2d').getImageData(0,0,o.width,o.height).data;let n=0;for(let i=3;i<d.length;i+=16)if(d[i]>0)n++;
return {ok:true,vis,w:o.width,h:o.height,cvw:document.querySelector('#game').width,painted:n}})()"""
async def run(b,gfx):
    s=json.loads(json.dumps(st)); s['set']['gfx']=gfx
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=3,has_touch=True)
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(s)))
    await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2000)
    await pg.evaluate("document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(600)
    await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()"); await pg.wait_for_timeout(300)
    # junto a la puerta del Mercado: aparece la etiqueta "Mercado · nv. 1"
    await pg.evaluate("(()=>{const v=window.__villa,b=v.bld.alimentacion;v.P.x=b.door.x;v.P.y=b.door.y+40;v.P.path=null})()"); await pg.wait_for_timeout(1500)
    r=await pg.evaluate(CHECK)
    await pg.close()
    return r,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        fails=[]
        r,e=await run(b,'pixel')
        print('pixel',r,e or 'noerr')
        if not r['ok']: fails.append('pixel: '+r['why'])
        else:
            if not r['vis']: fails.append('pixel: capa oculta')
            if r['w']<=r['cvw']*3: fails.append('pixel: capa no es de alta resolución (%d vs juego %d)'%(r['w'],r['cvw']))
            if r['painted']<50: fails.append('pixel: la capa no tiene texto dibujado')
        if e: fails.append('pixel errores '+str(e))
        r,e=await run(b,'suave')
        print('suave',r,e or 'noerr')
        if r['ok'] and r['vis'] and r['painted']>0: fails.append('suave: la capa debería estar vacía/oculta')
        if e: fails.append('suave errores '+str(e))
        print('TEXT FAILS',fails)
        await b.close()
asyncio.run(main())
