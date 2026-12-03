import asyncio, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path("./out"); OUT.mkdir(parents=True, exist_ok=True)
HANDLE = "@1nvestingforever"
DATE = "DEC 2, 2026 · US CLOSE"
TOTAL = 10

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#0A0E17;color:#F2F4F8;font-family:'Inter',sans-serif;overflow:hidden;position:relative}
.wrap{position:absolute;inset:0;padding:84px 80px 70px;display:flex;flex-direction:column}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;filter:blur(140px);opacity:.22;z-index:0}
.top{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:26px;letter-spacing:3px;color:#8A93A6;z-index:1}
.tag{padding:10px 22px;border-radius:40px;font-size:24px;letter-spacing:3px;font-weight:700}
.kicker{margin-top:56px;font-size:28px;letter-spacing:6px;font-weight:700;z-index:1}
h1{font-family:'Poppins';font-weight:800;font-size:92px;line-height:1.02;margin-top:18px;letter-spacing:-2px;z-index:1}
h2{font-family:'Poppins';font-weight:800;font-size:72px;line-height:1.05;margin-top:16px;letter-spacing:-1.5px;z-index:1}
.sub{font-size:34px;line-height:1.4;color:#B7BFCE;margin-top:26px;z-index:1}
.g{color:#22E39A}.r{color:#FF4D5E}.y{color:#FFC542}.b{color:#5AA9FF}.m{color:#8A93A6}
.grid{display:grid;gap:22px;margin-top:44px;z-index:1}
.card{background:#131A27;border:1px solid #1F2A3D;border-radius:28px;padding:30px 34px}
.lbl{font-size:24px;letter-spacing:3px;color:#8A93A6;font-weight:700}
.val{font-family:'Poppins';font-weight:700;font-size:54px;margin-top:6px;letter-spacing:-1px}
.chg{font-size:32px;font-weight:700;margin-top:4px}
.row{display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:1px solid #1F2A3D;font-size:36px}
.row:last-child{border-bottom:none}
.tk{font-family:'Poppins';font-weight:700;font-size:38px}
.nm{font-size:24px;color:#8A93A6;margin-top:2px}
.pill{font-weight:800;font-size:34px;padding:10px 22px;border-radius:16px}
.pg{background:rgba(34,227,154,.14);color:#22E39A}.pr{background:rgba(255,77,94,.14);color:#FF4D5E}
ul{list-style:none;margin-top:40px;z-index:1}
li{font-size:34px;line-height:1.38;color:#D5DAE3;padding-left:44px;position:relative;margin-bottom:26px}
li:before{content:'';position:absolute;left:0;top:17px;width:18px;height:18px;border-radius:5px;background:var(--acc)}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:24px;color:#6B7487;z-index:1;font-weight:600;letter-spacing:1px}
.dots{display:flex;gap:8px}.dot{width:12px;height:12px;border-radius:50%;background:#263044}.dot.on{background:var(--acc);width:34px;border-radius:8px}
.big{font-family:'Poppins';font-weight:800;font-size:150px;letter-spacing:-4px;line-height:1;z-index:1}
.box{margin-top:34px;padding:28px 34px;border-left:8px solid var(--acc);background:#111826;border-radius:0 22px 22px 0;font-size:32px;line-height:1.4;color:#D5DAE3;z-index:1}
"""

def page(n, acc, glow_pos, body, tag="MARKETS", tagc=None):
    tagc = tagc or acc
    dots = "".join(f'<div class="dot{" on" if i==n else ""}"></div>' for i in range(1, TOTAL+1))
    return f"""<html><head><style>{CSS}</style></head><body style="--acc:{acc}">
<div class="glow" style="background:{acc};{glow_pos}"></div>
<div class="wrap">
<div class="top"><span>{DATE}</span><span class="tag" style="background:{tagc}22;color:{tagc}">{tag}</span></div>
{body}
<div class="foot"><span>{HANDLE}</span><div class="dots">{dots}</div><span>{n:02d}/{TOTAL}</span></div>
</div></body></html>"""

def idx_card(lbl, val, chg, up):
    c = "g" if up else "r"; arrow = "▲" if up else "▼"
    return f'<div class="card"><div class="lbl">{lbl}</div><div class="val">{val}</div><div class="chg {c}">{arrow} {chg}</div></div>'

def mover(tk, nm, chg, up):
    return f'<div class="row"><div><div class="tk">{tk}</div><div class="nm">{nm}</div></div><span class="pill {"pg" if up else "pr"}">{chg}</span></div>'

S = []

# 1 COVER
S.append(page(1, "#22E39A", "top:-300px;right:-300px;", """
<div class="kicker g">DAILY MARKET BRIEF</div>
<h1>Dow up 7 days straight.<br><span class="r">Tech is bleeding.</span></h1>
<div class="sub">Money is rotating out of AI &amp; chips into healthcare and blue chips. Bitcoin still can't hold $60K.</div>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:60px">
""" + idx_card("DOW", "51,257", "0.63%", True) + idx_card("S&amp;P 500", "7,401", "0.04%", False) + idx_card("NASDAQ", "24,689", "0.45%", False) + """
</div>
<div class="box">Inside: movers · macro · crypto · Buffett · Nvidia · oil · the Fed</div>
""", tag="SWIPE →"))

# 2 INDICES
S.append(page(2, "#5AA9FF", "bottom:-400px;left:-300px;", """
<div class="kicker b">01 · US STOCKS</div>
<h2>Blue chips up,<br>tech down</h2>
<div class="grid" style="grid-template-columns:1fr 1fr">
""" + idx_card("DOW JONES", "51,257", "+0.63%", True) + idx_card("S&amp;P 500", "7,401", "−0.04%", False)
 + idx_card("NASDAQ", "24,689", "−0.45%", False) + idx_card("RUSSELL 2000", "2,781", "+0.55%", True) + """
</div>
<ul>
<li>The Dow's <b>7th straight gain</b> is its longest winning streak since May 2025</li>
<li>Healthcare led the S&amp;P 500, chip stocks dragged the Nasdaq</li>
</ul>
""", tag="STOCKS"))

# 3 MOVERS
S.append(page(3, "#FFC542", "top:-350px;left:-350px;", """
<div class="kicker y">02 · BIGGEST MOVERS</div>
<h2>Who won, who got crushed</h2>
<div class="grid" style="grid-template-columns:1fr 1fr;gap:40px;margin-top:30px">
<div>""" + mover("MRNA", "Moderna", "+5.9%", True) + mover("AMGN", "Amgen", "+3.4%", True) + mover("UNH", "UnitedHealth", "+2.5%", True) + """</div>
<div>""" + mover("MDB", "MongoDB", "−19.4%", False) + mover("M", "Macy's", "−15.4%", False) + mover("NVDA", "Nvidia", "−3.0%", False) + """</div>
</div>
<div class="box"><b>MongoDB</b> beat earnings but sank on cloud-growth worries. <b>Macy's</b> fell after a weak Q3 and outlook cut. <b>Nvidia</b> slid as its CEO faced Congress (slide 8).</div>
""", tag="STOCKS"))

# 4 MACRO
S.append(page(4, "#FF4D5E", "bottom:-350px;right:-350px;", """
<div class="kicker r">03 · MACRO DASHBOARD</div>
<h2>5% yields are the<br>market's ceiling</h2>
<div class="grid" style="grid-template-columns:1fr 1fr">
<div class="card"><div class="lbl">10Y TREASURY</div><div class="val">5.06%</div><div class="chg r">▲ higher</div></div>
<div class="card"><div class="lbl">GOLD</div><div class="val">$3,686</div><div class="chg g">▲ 1.6%</div></div>
<div class="card"><div class="lbl">WTI CRUDE</div><div class="val">~$87</div><div class="chg g">▲ 1.2%</div></div>
<div class="card"><div class="lbl">ADP JOBS (NOV)</div><div class="val">+76K</div><div class="chg y">cooling</div></div>
</div>
<ul>
<li>High yields make cash &amp; bonds more attractive than growth stocks and crypto</li>
<li>Soft private payrolls, but inflation is still sticky</li>
</ul>
""", tag="MACRO"))

# 5 CRYPTO PRICES
S.append(page(5, "#F7931A", "top:-300px;right:-350px;", """
<div class="kicker" style="color:#F7931A">04 · CRYPTO</div>
<h2>Bitcoin stuck<br>under $60K</h2>
<div class="grid" style="grid-template-columns:1fr 1fr">
""" + idx_card("BITCOIN", "$59,461", "0.3%", False) + idx_card("ETHEREUM", "$1,667", "0.3%", True)
 + idx_card("SOLANA", "$72.31", "0.1%", False) + idx_card("XRP", "$0.937", "2.0%", False) + """
</div>
<div class="box" style="display:flex;align-items:center;gap:30px"><span class="big r" style="font-size:96px">12</span><span><b>Fear &amp; Greed Index</b><br>Extreme Fear. Sentiment is at rock bottom.</span></div>
""", tag="CRYPTO", tagc="#F7931A"))

# 6 CRYPTO FLOWS
S.append(page(6, "#F7931A", "bottom:-400px;left:-300px;", """
<div class="kicker" style="color:#F7931A">05 · FOLLOW THE MONEY</div>
<h2>ETFs keep<br>dumping Bitcoin</h2>
<div style="margin-top:40px;z-index:1"><span class="big r">−$4.18B</span></div>
<div class="sub" style="margin-top:8px">pulled from US spot Bitcoin ETFs over <b style="color:#fff">10 straight trading days</b> (−$314M on Dec 1 alone)</div>
<ul>
<li><b>$60K</b> is the line bulls must hold</li>
<li>A push back to <b>$63K</b> would be the first real sign of relief</li>
<li>Whales moved ~4,000 BTC (~$240M) of dormant coins to BitGo</li>
</ul>
""", tag="CRYPTO", tagc="#F7931A"))

# 7 BUFFETT
S.append(page(7, "#E8E3D3", "top:-300px;left:-300px;", """
<div class="kicker" style="color:#E8E3D3">06 · BIG ISSUE</div>
<h1 style="font-size:96px">The Oracle of Omaha<br>is gone.</h1>
<div class="sub">Warren Buffett died peacefully on Tuesday, Dec 1, at age <b style="color:#fff">96</b>, Berkshire Hathaway announced.</div>
<ul style="--acc:#E8E3D3">
<li>Turned a struggling textile mill into one of America's biggest conglomerates</li>
<li>Handed the CEO job to Greg Abel at the start of 2026</li>
<li>Pledged to give away nearly all of his fortune</li>
</ul>
<div class="box" style="--acc:#E8E3D3;font-style:italic">"Be fearful when others are greedy, and greedy when others are fearful."</div>
""", tag="BIG ISSUE", tagc="#E8E3D3"))

# 8 NVIDIA
S.append(page(8, "#76B900", "bottom:-350px;right:-300px;", """
<div class="kicker" style="color:#76B900">07 · TECH SHOCK</div>
<h2>Jensen Huang admits<br>Nvidia chips reached China</h2>
<div class="sub">After ~11 hours of closed-door questioning in the House, lawmakers say Huang acknowledged some Nvidia chips were diverted to China, despite earlier denials.</div>
<ul style="--acc:#76B900">
<li>NVDA fell ~3%, dragging chip stocks and the Nasdaq</li>
<li>Huang says Nvidia didn't knowingly sell to anyone diverting chips</li>
<li>Next up: a public Senate Banking hearing on Thursday</li>
</ul>
""", tag="NEWS", tagc="#76B900"))

# 9 OIL
S.append(page(9, "#FF8A3D", "top:-350px;right:-300px;", """
<div class="kicker" style="color:#FF8A3D">08 · GEOPOLITICS</div>
<h2>Tankers hit in the<br>Strait of Hormuz</h2>
<div class="grid" style="grid-template-columns:1fr 1fr">
<div class="card"><div class="lbl">BRENT</div><div class="val">~$96</div><div class="chg g">▲ 2nd day up</div></div>
<div class="card"><div class="lbl">WTI</div><div class="val">~$87</div><div class="chg g">▲ 2nd day up</div></div>
</div>
<ul style="--acc:#FF8A3D">
<li>Iran says a tanker struck a mine and caught fire in a restricted zone</li>
<li>Brent jumped almost 5% on Dec 1, its biggest gain in 2+ months</li>
<li>Higher oil = more inflation pressure = more reason for the Fed to hike</li>
</ul>
""", tag="NEWS", tagc="#FF8A3D"))

# 10 FED + CTA
S.append(page(10, "#B57CFF", "bottom:-350px;left:-300px;", """
<div class="kicker" style="color:#B57CFF">09 · NEXT WEEK</div>
<h2>The Fed is set<br>to <span class="r">HIKE</span> on Dec 9</h2>
<div class="grid" style="grid-template-columns:1fr 1fr">
<div class="card"><div class="lbl">NOW</div><div class="val">3.75–4.00%</div></div>
<div class="card" style="border-color:#B57CFF"><div class="lbl">EXPECTED</div><div class="val" style="color:#B57CFF">4.00–4.25%</div></div>
</div>
<div class="sub">All 93 economists in a Reuters poll expect a 25bp hike. Watch the 2027 dot plot.</div>
<div class="box" style="--acc:#B57CFF"><b>Your move:</b> Buy the dip in tech, or wait for the Fed? 👇 Comment below.<br><span class="m" style="font-size:26px">Follow for a daily brief. Not financial advice.</span></div>
""", tag="NEWS", tagc="#B57CFF"))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i, html in enumerate(S, 1):
            await pg.set_content(html); await pg.wait_for_timeout(150)
            await pg.screenshot(path=str(OUT/f"slide{i:02d}.png"))
        await b.close()
asyncio.run(main())
print("done", len(S))
