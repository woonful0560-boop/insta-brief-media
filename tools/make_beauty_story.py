"""seoultrend.picks Story card (1080x1920), light K-beauty style. Account-specific copy of make_story.py.
usage: python3 tools/make_beauty_story.py story.json out.png
keys: date, kicker, big, label, why, question, cta
"""
import asyncio, json, sys, html
from playwright.async_api import async_playwright

def build(d):
    e = lambda k: html.escape(d.get(k, ""))
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#FBF6F0;color:#2B2422;font-family:'Inter',sans-serif;overflow:hidden;position:relative}}
.b1{{position:absolute;width:820px;height:820px;border-radius:50%;background:#F6DDE0;top:-300px;right:-300px}}
.b2{{position:absolute;width:760px;height:760px;border-radius:50%;background:#E3EEE5;bottom:-300px;left:-300px}}
.wrap{{position:absolute;inset:0;padding:230px 90px 250px;display:flex;flex-direction:column;z-index:1}}
.top{{display:flex;justify-content:space-between;font-weight:800;font-size:28px;letter-spacing:4px;color:#9B8E88}}
.kicker{{margin-top:140px;font-size:38px;letter-spacing:8px;font-weight:800;color:#B4546A}}
.big{{font-family:'Poppins';font-weight:700;font-size:200px;line-height:1;letter-spacing:-6px;margin-top:30px;color:#B4546A}}
.big span{{color:#5E8A6E}}
.label{{font-family:'Poppins';font-weight:700;font-size:62px;line-height:1.12;margin-top:30px;letter-spacing:-1px}}
.why{{margin-top:44px;padding:34px 40px;border-left:10px solid #B4546A;background:#FFFFFF;border-radius:0 26px 26px 0;font-size:38px;line-height:1.42;color:#3F3532}}
.q{{margin-top:auto;background:#FFFFFF;border:2px solid #F0E4DC;border-radius:34px;padding:40px;font-size:44px;font-weight:700;line-height:1.3;text-align:center}}
.cta{{margin-top:30px;text-align:center;font-size:34px;color:#6B5F5A;font-weight:600}}
</style></head><body><div class="b1"></div><div class="b2"></div><div class="wrap">
<div class="top"><span>SEOULTREND PICKS</span><span>{e('date')}</span></div>
<div class="kicker">{e('kicker')}</div>
<div class="big">{d.get('big_html', e('big'))}</div>
<div class="label">{e('label')}</div>
<div class="why">{e('why')}</div>
<div class="q">{e('question')}</div>
<div class="cta">{e('cta')}</div>
</div></body></html>"""

async def main(src, out):
    d = json.load(open(src))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(build(d)); await pg.wait_for_timeout(400)
        await pg.screenshot(path=out); await b.close()
    print("story ok:", out)

asyncio.run(main(sys.argv[1], sys.argv[2]))
