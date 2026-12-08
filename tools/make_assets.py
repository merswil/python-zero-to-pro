"""Regenerates the images in static/ (favicon, app icons, social preview card).
Only needed if you change the branding. Requires: pip install playwright && playwright install chromium
Usage: python tools/make_assets.py"""
import asyncio, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(ROOT, "static")
ILL = open(os.path.join(ROOT, "src", "illustrations.js"), encoding="utf-8").read()

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset=".5" stop-color="#4b8bbe"/><stop offset=".5" stop-color="#ffd43b"/></linearGradient></defs>
<rect width="64" height="64" rx="14" fill="url(#g)"/>
<text x="32" y="42" font-family="JetBrains Mono,DejaVu Sans Mono,monospace" font-size="27" font-weight="800" fill="#0b1018" text-anchor="middle">py</text></svg>"""

ICON_PAGE = """<html><body style="margin:0;background:#0b1018;display:grid;place-items:center;width:{s}px;height:{s}px">
<div style="width:{inner}px;height:{inner}px">{svg}</div></body></html>"""

OG_PAGE = """<html><head><style>
body{margin:0;width:1200px;height:630px;background:radial-gradient(900px 500px at 85% -10%,rgba(75,139,190,.35),transparent),#0b1018;
color:#e6edf6;font-family:Inter,'DejaVu Sans',sans-serif;display:grid;grid-template-columns:600px 600px;align-items:center;overflow:hidden}
.l{padding:0 0 0 72px}.brand{display:flex;align-items:center;gap:14px;font:800 34px Inter;margin-bottom:38px}
.brand i{width:52px;height:52px}.brand span{color:#ffd43b}
h1{font:800 60px/1.05 'Inter Display',Inter,sans-serif;letter-spacing:-.02em;margin:0 0 24px}h1 em{font-style:normal;color:#ffd43b}
p{font-size:24px;color:#93a3bb;margin:0 0 30px;line-height:1.45}
.chips{display:flex;gap:10px;flex-wrap:wrap}.chips b{font:600 18px Inter;border:1px solid #33425e;border-radius:99px;padding:8px 16px;background:#151e2e}
.r svg{width:560px;height:auto;margin-left:24px}
</style></head><body><div class="l"><div class="brand"><i>{fav}</i><b>Py<span>Zero</span></b></div>
<h1>Python, from <em>zero</em> to professional.</h1><p>Free interactive course: real Python in your browser, auto-graded exercises, exams and a certificate.</p>
<div class="chips"><b>{nmod} modules</b><b>{nex} exercises</b><b>Step-by-step visualiser</b></div></div>
<div class="r" id="hero"></div><script>{ill};document.getElementById("hero").innerHTML=HERO();
document.querySelectorAll("svg *").forEach(e=>e.style.animation="none")</script></body></html>"""


async def main(nmod="22", nex="447"):
    from playwright.async_api import async_playwright
    os.makedirs(STATIC, exist_ok=True)
    open(os.path.join(STATIC, "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    async with async_playwright() as p:
        kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
        b = await p.chromium.launch(args=["--no-sandbox"], **kw)
        for name, size, inner in [("icon-192.png", 192, 150), ("icon-512.png", 512, 400), ("apple-touch-icon.png", 180, 150)]:
            pg = await b.new_page(viewport={"width": size, "height": size})
            await pg.set_content(ICON_PAGE.format(s=size, inner=inner, svg=FAVICON.replace("<svg ", '<svg width="100%" height="100%" ')))
            await pg.screenshot(path=os.path.join(STATIC, name), omit_background=False)
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        html = OG_PAGE.replace("{fav}", FAVICON.replace("<svg ", '<svg width="52" height="52" ')).replace("{ill}", ILL).replace("{nmod}", nmod).replace("{nex}", nex)
        await pg.set_content(html)
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(STATIC, "og.png"))
        await b.close()
    print("wrote", sorted(os.listdir(STATIC)))


if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:]))
