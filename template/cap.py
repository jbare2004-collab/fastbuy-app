import asyncio, sys
from playwright.async_api import async_playwright
times=[float(x) for x in sys.argv[2].split(",")] if sys.argv[1]=="stills" else [i/30 for i in range(390)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file://"+__import__("os").path.abspath("v.html")); await pg.wait_for_timeout(1500)
        for i,t in enumerate(times):
            await pg.evaluate(f"render({t})")
            name=f"still_{t}.jpg" if sys.argv[1]=="stills" else f"./frames/f{i:04d}.jpg"
            await pg.screenshot(path=name,type="jpeg",quality=92)
        await b.close()
asyncio.run(main())
