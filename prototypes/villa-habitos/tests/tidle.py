import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
# Etapa 2 (v33): reposo a 30 fps, vuelve a 60 al tocar; la pista de abajo muestra la acción siguiente y se toca.
import asyncio,json
from playwright.async_api import async_playwright
real=json.loads(open(HERE+'/cloud.json').read())
st=real['state']; st.update({'onb':1,'tut':99,'gz':'2099-01-01','ns':1,'fqOffer':1,'bgrant':2}); st['av']['name']='Cris'; st['pet']={'k':'perro','name':'Toby','asked':True}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},has_touch=True)
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.add_init_script("localStorage.setItem('villa-habitos-v1',%s)"%json.dumps(json.dumps(st)))
        await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()")
        fails=[]
        await pg.wait_for_timeout(13000)
        idle=await pg.evaluate("window.__villa.FPS")
        await pg.mouse.click(200,300); await pg.wait_for_timeout(1200)
        act=await pg.evaluate("window.__villa.FPS")
        print('fps reposo',idle,'· al tocar',act)
        if not (20<=idle<=36): fails.append('reposo no baja a ~30 fps (%s)'%idle)
        if act<45: fails.append('al tocar no vuelve a ~60 fps (%s)'%act)
        await pg.wait_for_timeout(2500)
        r=await pg.evaluate("""(()=>{const h=document.querySelector('#hint'),g=window.__villa.nextGoal();return {txt:h.textContent,goal:g.t,act:g.act||'',on:h.classList.contains('on'),op:getComputedStyle(h).opacity,pe:getComputedStyle(h).pointerEvents}})()""")
        print('pista',r)
        if r['goal'] not in r['txt']: fails.append('la pista no muestra la acción siguiente')
        if not r['on'] or r['pe']!='auto': fails.append('la pista no se puede tocar')
        bb=await pg.evaluate("(()=>{const r=document.querySelector('#hint').getBoundingClientRect();return [r.left,r.right]})()")
        if bb[0]<0 or bb[1]>390: fails.append('la pista se sale de la pantalla %s'%bb)
        await pg.evaluate("document.querySelector('#hint').click()"); await pg.wait_for_timeout(800)
        res=await pg.evaluate("({sheet:!!document.querySelector('#sheet.open, #sheet.on')||document.querySelector('#sheet').getBoundingClientRect().height>50&&getComputedStyle(document.querySelector('#sheet')).display!=='none',path:!!window.__villa.P&&!!window.__villa.P.path})")
        print('tocar pista',res)
        if not (res['sheet'] or res['path']): fails.append('tocar la pista no hace nada')
        if errs: fails.append('errores '+str(errs))
        print('IDLE FAILS',fails)
        await b.close()
asyncio.run(main())
