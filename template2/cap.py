# التقاط الفريمات: python3 cap.py stills 2.6,5.5,9.6,13.8,18.4   أو   python3 cap.py all
import asyncio, sys, os
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
mode=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file://"+os.path.join(HERE,"comp.html")); await pg.wait_for_timeout(1500)
        DUR=float(await pg.evaluate("window.DUR||19.5")); print("DUR",DUR)
        times=[float(x) for x in sys.argv[2].split(",")] if mode=="stills" else [i/30 for i in range(int(round(DUR*30)))]
        os.makedirs(os.path.join(HERE,"frames"),exist_ok=True)
        for i,t in enumerate(times):
            await pg.evaluate(f"render({t})")
            name=os.path.join(HERE,f"st_{t}.jpg" if mode=="stills" else f"frames/f{i:04d}.jpg")
            await pg.screenshot(path=name,type="jpeg",quality=92)
        await b.close()
asyncio.run(main())
