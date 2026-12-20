# بينزّل أيقونات منتجات من الصفحة الرئيسية للموقع إلى p/  — الاستعمال: python3 fetch_icons.py "ببجي اوتو" "Roblox" ...
# بيطبع كل الأسماء المتاحة إذا ما عطيته أسماء
import asyncio, sys, os, json, ssl, urllib.request
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        await pg.goto("https://www.fastbuy.cards",wait_until="networkidle")
        for y in range(0,8000,600):
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(200)
        imgs=await pg.evaluate("""[...document.querySelectorAll('a img')].map(i=>({src:i.currentSrc||i.src,alt:i.alt,href:i.closest('a').getAttribute('href')}))""")
        await b.close()
    imgs=[x for x in imgs if x['alt']]
    if len(sys.argv)<2:
        for x in imgs: print(x['alt'],'|',x['href'])
        return
    cafile=os.path.expanduser('~/.ccr/ca-bundle.crt')
    ctx=ssl.create_default_context(cafile=cafile) if os.path.exists(cafile) else ssl.create_default_context()
    os.makedirs(os.path.join(HERE,'p'),exist_ok=True)
    for i,name in enumerate(sys.argv[1:]):
        m=[x for x in imgs if x['alt']==name]
        if not m: print('ما لقيت:',name); continue
        u=m[0]['src'].split('?')[0]+'?tr=w-400'
        data=urllib.request.urlopen(u,context=ctx,timeout=30).read()
        open(os.path.join(HERE,'p',f'd{i:02d}.jpg'),'wb').write(data); print(f'p/d{i:02d}.jpg',name)
asyncio.run(main())
