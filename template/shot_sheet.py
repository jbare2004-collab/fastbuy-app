import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width":360,"height":720}, device_scale_factor=3, locale="ar", is_mobile=True, has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        pg = await ctx.new_page()
        for name,u in [("ff","f7a5af50-5a90-4882-b922-fa695caeed88")]:
            await pg.goto("https://www.fastbuy.cards/products/"+u, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(3000)
            await pg.screenshot(path=name+".jpg", type="jpeg", quality=92)
            t=await pg.inner_text("body"); i=t.find("إتمام الشراء"); print(name, t[i:i+400].replace("\n"," | "))
        await b.close()
asyncio.run(main())
