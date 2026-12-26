DATE = "DEC 26, 2026"
SRC = '<div class="note">Rank: Olive Young US daily makeup best-sellers, checked Dec 26. Olive Young US price at time of posting; prices vary.</div>'

def prod(n, rank, brand, name, what, chips, price, fit, acc="#B4546A"):
    chip_html = "".join(f'<span class="chip{" p" if i % 2 else ""}">{c}</span>' for i, c in enumerate(chips))
    return {"acc": acc, "body": f"""<div style="zoom:1.2">
<div class="kicker">LIP EDIT · PICK {n}/4</div>
<div style="display:flex;align-items:flex-end;gap:30px;margin-top:20px"><div class="rank" style="color:{acc}">#{rank}</div>
<div style="padding-bottom:16px"><div class="lbl">{brand}</div><div class="val" style="font-size:44px">{name}</div></div></div>
<div class="sub" style="font-size:31px;margin-top:22px">{what}</div>
<div style="margin-top:26px">{chip_html}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:22px">
<div class="card"><div class="lbl">PRICE</div><div class="val" style="font-size:40px">{price}</div></div>
<div class="card"><div class="lbl">MAY SUIT</div><div class="val" style="font-size:34px">{fit}</div></div></div>
{SRC}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL BEAUTY · LIP EDIT</div>
<h1>4 lip picks in Olive Young's <span class="a">top 25</span> today</h1>
<div class="sub">The lip products ranking on Olive Young US's daily makeup best-sellers: finish, key ingredients and price.</div>
<div style="margin-top:44px"><span class="chip">Juicy tint</span><span class="chip p">Gloss</span><span class="chip">Lip ampoule</span><span class="chip p">Blur glow</span></div>
<div class="note" style="margin-top:30px;font-size:26px">Checked Dec 26 (US time).</div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.2">
<div class="kicker" style="color:#5E8A6E">WHY TINTS?</div>
<h2>Korean lips are <span class="s">glossy + lasting</span></h2>
<ul>
<li>A tint leaves a stain, so color can stay after the shine fades.</li>
<li>Glossy, "juicy" lips are a Korean makeup staple.</li>
<li>Many newer formulas add hydrators like hyaluronic acid or oils.</li>
</ul>
<div class="box">All 4 sit in today's top 25, but they do different jobs. Here's how they differ.</div></div>"""},
prod(1, 6, "LOSY KIM", "PDRN Tinted Lip Ampoule",
     "A tinted lip ampoule with PDRN for a glossy, moisturizing finish.",
     ["PDRN", "Glossy", "Tint + care", "14 shades"], "$19.99 · 10ml", "Dry lips"),
prod(2, 8, "rom&amp;nd", "The Juicy Lasting Tint",
     "A glossy, fruity-toned tint that leaves a soft stain as the shine wears off.",
     ["Hyaluronic acid", "Glossy", "Stain", "25 shades"], "$10.50+ · 3.5g", "Long wear", acc="#5E8A6E"),
prod(3, 12, "rom&amp;nd", "Glasting Color Gloss",
     "A sheer, buildable gloss that adds a glassy shine over your natural lip color.",
     ["Jojoba oil", "Sheer", "Non-sticky", "12 shades"], "$9.80 · 4g", "Natural look"),
prod(4, 21, "DINTO", "Blur-glowy Lip Tint",
     "A buildable tint with a soft, blurred glow rather than a mirror shine.",
     ["Blur glow", "Buildable", "Lightweight", "30 shades"], "$12.59 · 3.5g", "Soft-focus lips", acc="#5E8A6E"),
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · HOW TO CHOOSE</div>
<h2>Pick by <span class="s">finish + feel</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Color that lasts</span><b>Juicy Lasting</b></div>
<div class="row"><span>Shine over bare lips</span><b>Glasting Gloss</b></div>
<div class="row"><span>Lip-care feel</span><b>LOSY KIM</b></div>
<div class="row"><span>Soft, blurred glow</span><b>DINTO</b></div>
<div class="row"><span>Lowest price today</span><b>Glasting ($9.80)</b></div>
</div>
<div class="box" style="font-size:28px">Tip: dab tint on the inner lip and blend out for the Korean gradient look.</div>
<div class="note">General info. Patch test new products.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Glossy or <span class="a">blurry</span> lips?</h1>
<div class="sub">Comment ✨ for glossy or ☁️ for blurred. Tell us your pick!</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]
