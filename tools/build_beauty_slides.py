"""seoultrend.picks carousel builder (light K-beauty style). Account-specific copy; does not affect other accounts.
usage: python3 tools/build_beauty_slides.py slides.py_module_path out_dir
The content file is a Python file defining DATE (str) and SLIDES (list of HTML body strings).
Renders 1080x1350 PNGs slide01.png..slideNN.png into out_dir.
Classes available inside bodies: kicker, h1, h2, sub, card, lbl, val, rank, chip, ul/li, box, grid, row, a (accent), s (sage), m (muted).
"""
import asyncio, pathlib, sys, runpy
from playwright.async_api import async_playwright

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#FBF6F0;color:#2B2422;font-family:'Inter',sans-serif;overflow:hidden;position:relative}
.blob{position:absolute;border-radius:50%;z-index:0}
.wrap{position:absolute;inset:0;padding:80px 84px 64px;display:flex;flex-direction:column;z-index:1}
.top{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:24px;letter-spacing:3px;color:#9B8E88}
.tag{padding:10px 22px;border-radius:40px;font-size:22px;letter-spacing:3px;font-weight:700;background:#F3D9DC;color:#B4546A}
.kicker{margin-top:54px;font-size:26px;letter-spacing:6px;font-weight:800;color:#B4546A}
h1{font-family:'Poppins';font-weight:700;font-size:96px;line-height:1.04;margin-top:18px;letter-spacing:-2px}
h2{font-family:'Poppins';font-weight:700;font-size:70px;line-height:1.08;margin-top:16px;letter-spacing:-1.5px}
.sub{font-size:34px;line-height:1.42;color:#6B5F5A;margin-top:26px}
.a{color:#B4546A}.s{color:#5E8A6E}.m{color:#9B8E88}
.grid{display:grid;gap:22px;margin-top:40px}
.card{background:#FFFFFF;border:2px solid #F0E4DC;border-radius:30px;padding:30px 36px}
.lbl{font-size:22px;letter-spacing:3px;color:#9B8E88;font-weight:800}
.val{font-family:'Poppins';font-weight:700;font-size:44px;margin-top:6px;letter-spacing:-.5px;line-height:1.15}
.rank{font-family:'Poppins';font-weight:700;font-size:170px;line-height:.9;letter-spacing:-6px;color:#B4546A}
.chip{display:inline-block;padding:10px 22px;border-radius:40px;font-size:26px;font-weight:700;margin:0 10px 12px 0;background:#EEF4EF;color:#4C7A5D}
.chip.p{background:#F8E4E7;color:#B4546A}
ul{list-style:none;margin-top:36px}
li{font-size:33px;line-height:1.38;color:#3F3532;padding-left:46px;position:relative;margin-bottom:24px}
li:before{content:'';position:absolute;left:0;top:14px;width:20px;height:20px;border-radius:50%;background:var(--acc)}
.box{margin-top:30px;padding:28px 34px;border-left:8px solid var(--acc);background:#FFFFFF;border-radius:0 24px 24px 0;font-size:30px;line-height:1.42;color:#3F3532}
.row{display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:2px solid #F0E4DC;font-size:32px}
.row:last-child{border-bottom:none}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:#9B8E88;font-weight:800;letter-spacing:3px}
.dots{display:flex;gap:8px}.dot{width:12px;height:12px;border-radius:50%;background:#E8DCD4}.dot.on{background:var(--acc);width:34px;border-radius:8px}
.note{font-size:22px;color:#9B8E88;margin-top:18px;line-height:1.4}
"""

BLOBS = [
    "width:620px;height:620px;background:#F6DDE0;top:-260px;right:-220px",
    "width:560px;height:560px;background:#E3EEE5;bottom:-240px;left:-220px",
    "width:520px;height:520px;background:#F6DDE0;bottom:-220px;right:-200px",
    "width:540px;height:540px;background:#E3EEE5;top:-240px;left:-230px",
]

def page(n, total, date, body, tag="SWIPE →", acc="#B4546A"):
    dots = "".join(f'<div class="dot{" on" if i == n else ""}"></div>' for i in range(1, total + 1))
    blob = BLOBS[(n - 1) % len(BLOBS)]
    return f"""<html><head><style>{CSS}</style></head><body style="--acc:{acc}">
<div class="blob" style="{blob}"></div>
<div class="wrap">
<div class="top"><span>{date}</span><span class="tag">{tag}</span></div>
{body}
<div class="foot"><span>SEOULTREND PICKS</span><div class="dots">{dots}</div><span>{n:02d}/{total}</span></div>
</div></body></html>"""

async def render(pages, out):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i, html in enumerate(pages, 1):
            await pg.set_content(html); await pg.wait_for_timeout(200)
            # overflow guard: report if content exceeds the page
            h = await pg.evaluate("document.querySelector('.wrap').scrollHeight")
            if h > 1350: print(f"WARNING slide{i:02d} overflow {h}px")
            await pg.screenshot(path=str(out / f"slide{i:02d}.png"))
        await b.close()

if __name__ == "__main__":
    cfg = runpy.run_path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    slides = cfg["SLIDES"]; total = len(slides)
    pages = []
    for i, s in enumerate(slides, 1):
        if isinstance(s, dict):
            pages.append(page(i, total, cfg["DATE"], s["body"], s.get("tag", "SWIPE →"), s.get("acc", "#B4546A")))
        else:
            pages.append(page(i, total, cfg["DATE"], s))
    asyncio.run(render(pages, out))
    print("done", total)
