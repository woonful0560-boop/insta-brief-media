"""Daily Instagram Story card (1080x1920) in the house style.
usage: python3 tools/make_story.py story.json out.png
story.json keys:
  date      e.g. "DEC 4, 2026"
  kicker    e.g. "TODAY'S 1 NUMBER"
  big       e.g. "+4.2%"   (the headline number/word, short)
  color     "g" (green) | "r" (red) | "y" (yellow) | "b" (blue)
  label     e.g. "Nvidia after earnings"           (what the number is)
  why       one or two short sentences of context
  question  e.g. "Bull or bear on NVDA? Reply 🐂 / 🐻"
  cta       e.g. "Full brief on our latest post 👆"
"""
import asyncio, json, sys, html
from playwright.async_api import async_playwright

COL = {"g": "#22E39A", "r": "#FF4D5E", "y": "#FFC542", "b": "#5AA9FF"}

def build(d):
    e = lambda k: html.escape(d.get(k, ""))
    acc = COL.get(d.get("color", "g"), "#22E39A")
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0A0E17;color:#F2F4F8;font-family:'Inter',sans-serif;overflow:hidden;position:relative}}
.glow{{position:absolute;width:1100px;height:1100px;border-radius:50%;filter:blur(160px);opacity:.25;background:{acc};top:250px;left:-200px}}
.wrap{{position:absolute;inset:0;padding:230px 90px 260px;display:flex;flex-direction:column;z-index:1}}
.top{{display:flex;justify-content:space-between;font-weight:700;font-size:30px;letter-spacing:4px;color:#8A93A6}}
.kicker{{margin-top:150px;font-size:40px;letter-spacing:8px;font-weight:800;color:{acc}}}
.big{{font-family:'Poppins';font-weight:800;font-size:230px;line-height:1;letter-spacing:-6px;margin-top:30px;color:{acc}}}
.label{{font-family:'Poppins';font-weight:700;font-size:64px;line-height:1.1;margin-top:30px;letter-spacing:-1px}}
.why{{margin-top:44px;padding:34px 40px;border-left:10px solid {acc};background:#111826;border-radius:0 26px 26px 0;font-size:40px;line-height:1.4;color:#D5DAE3}}
.q{{margin-top:auto;background:#131A27;border:2px solid #263044;border-radius:34px;padding:40px;font-size:46px;font-weight:700;line-height:1.3;text-align:center}}
.cta{{margin-top:34px;text-align:center;font-size:36px;color:#B7BFCE;font-weight:600}}
.foot{{margin-top:30px;text-align:center;font-size:28px;color:#6B7487;letter-spacing:1px}}
</style></head><body><div class="glow"></div><div class="wrap">
<div class="top"><span>@1nvestingforever</span><span>{e('date')}</span></div>
<div class="kicker">{e('kicker')}</div>
<div class="big">{e('big')}</div>
<div class="label">{e('label')}</div>
<div class="why">{e('why')}</div>
<div class="q">{e('question')}</div>
<div class="cta">{e('cta')}</div>
<div class="foot">Not financial advice</div>
</div></body></html>"""

async def main(src, out):
    d = json.load(open(src))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(build(d)); await pg.wait_for_timeout(400)
        await pg.screenshot(path=out); await b.close()
    print("story ok:", out)

asyncio.run(main(sys.argv[1], sys.argv[2]))
