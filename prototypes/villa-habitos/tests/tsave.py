import os
HERE=os.path.dirname(os.path.abspath(__file__))
PORT=os.environ.get('PORT','8765')
CHROME=os.environ.get('CHROME')
# Guardado seguro (v33): partida dañada, restaurar con confirmación/deshacer, graduación una vez.
import asyncio,json,datetime
from playwright.async_api import async_playwright
base=json.loads(open(HERE+'/cloud.json').read())['state']
base.update({'onb':1,'tut':99,'gz':'2099-01-01','ns':1,'fqOffer':1,'coins':321}); base['av']['name']='Cris'; base['pet']={'k':'perro','name':'Toby','asked':True}
hid=base['st']['alimentacion']['habits'][0]['id']
base['log']={'2026-11-30':[hid]}
async def boot(ctx):
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.wait_for_timeout(2200)
    await pg.evaluate("document.querySelector('#tPlay')&&document.querySelector('#tPlay').click()"); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('#sheet [data-act=close]')&&document.querySelector('#sheet [data-act=close]').click()"); await pg.wait_for_timeout(300)
    return pg,errs
V="window.__villa.S"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
    fails=[]
    # A) carga buena y luego guardado dañado -> vuelve la copia buena
    ctx=await b.new_context(viewport={'width':390,'height':844})
    await ctx.add_init_script("if(!localStorage.getItem('t-init')){localStorage.setItem('t-init','1');localStorage.setItem('villa-habitos-v1',%s)}"%json.dumps(json.dumps(base)))
    pg,e=await boot(ctx); await pg.close()
    pg=await ctx.new_page(); await pg.goto('http://localhost:'+PORT+'/index.html'); await pg.evaluate("localStorage.setItem('villa-habitos-v1',localStorage.getItem('villa-habitos-v1').slice(0,-30))"); await pg.close()
    pg,e=await boot(ctx)
    r=json.loads(await pg.evaluate("JSON.stringify(["+V+".coins,"+V+".av.name,Object.keys(localStorage).some(k=>k.includes('danado'))])"))
    print('A dañada ->',r,e or '')
    if r[:2]!=[321,'Cris']: fails.append('partida dañada: no volvió la copia buena')
    if not r[2]: fails.append('partida dañada: no se guardó aparte')
    # B) restaurar "{}" se rechaza
    async def restore(txt):
        await pg.evaluate("document.querySelector('#menuBtn').click()"); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('#sheet [data-act=settings]').click()"); await pg.wait_for_timeout(300)
        await pg.evaluate("t=>{document.querySelector('#bk').value=t;document.querySelector('#sheet [data-act=restore]').click()}",txt); await pg.wait_for_timeout(500)
    await restore('{}')
    r=json.loads(await pg.evaluate("JSON.stringify(["+V+".coins,"+V+".onb])"))
    print('B {} ->',r)
    if r!=[321,1]: fails.append('restaurar {} cambió la partida')
    # C) respaldo bueno: pide confirmar, reemplaza, y se puede deshacer
    other=json.loads(json.dumps(base)); other['coins']=999; other['av']['name']='Respaldo'
    await restore(json.dumps(other))
    asked=await pg.evaluate("!!document.querySelector('#sheet [data-act=restoreOk]')")
    still=await pg.evaluate(V+".coins")
    await pg.evaluate("document.querySelector('#sheet [data-act=restoreOk]')&&document.querySelector('#sheet [data-act=restoreOk]').click()"); await pg.wait_for_timeout(500)
    after=await pg.evaluate(V+".coins")
    await pg.evaluate("document.querySelector('#menuBtn').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#sheet [data-act=settings]').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#sheet [data-act=restoreUndo]')&&document.querySelector('#sheet [data-act=restoreUndo]').click()"); await pg.wait_for_timeout(500)
    back=await pg.evaluate(V+".coins")
    print('C confirma',asked,'antes de confirmar',still,'restaurado',after,'deshacer',back)
    if not asked or still!=321: fails.append('restaurar no pide confirmación')
    if after!=999: fails.append('restaurar no aplicó el respaldo')
    if back!=321: fails.append('no se puede deshacer la restauración')
    await ctx.close()
    # D) graduación: marcar/desmarcar en la vez 66 paga una sola vez
    st=json.loads(json.dumps(base)); d0=datetime.date(2026,11,30); st['log']={str(d0-datetime.timedelta(days=i)):[hid] for i in range(65)}; st['coins']=100
    ctx=await b.new_context(viewport={'width':390,'height':844})
    await ctx.add_init_script("if(!localStorage.getItem('t-init')){localStorage.setItem('t-init','1');localStorage.setItem('villa-habitos-v1',%s)}"%json.dumps(json.dumps(st)))
    pg,e=await boot(ctx); c=[]
    for i in range(3):
        await pg.evaluate(f"window.__villa.toggleHabit('alimentacion','{hid}')"); await pg.wait_for_timeout(150)
        await pg.evaluate(f"window.__villa.toggleHabit('alimentacion','{hid}')"); await pg.wait_for_timeout(150)
        c.append(await pg.evaluate(V+".coins"))
    print('D monedas tras cada ciclo',c,e or '')
    if not (c[0]==c[1]==c[2]): fails.append('graduación se cobra más de una vez')
    print('SAVE FAILS',fails)
    await b.close()
asyncio.run(main())
