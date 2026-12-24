DATE = "DEC 24, 2026"
SRC = '<div class="note">Popularity: Olive Young US "Most Popular" sunscreens, checked this week. Olive Young US list price at time of posting; sale prices vary.</div>'

def prod(n, brand, name, what, chips, price, fit, acc="#B4546A", extra=""):
    chip_html = "".join(f'<span class="chip{" p" if i % 2 else ""}">{c}</span>' for i, c in enumerate(chips))
    return {"acc": acc, "body": f"""<div style="zoom:1.2">
<div class="kicker">WINTER SPF · PICK {n}/4</div>
<div style="display:flex;align-items:flex-end;gap:30px;margin-top:20px"><div class="rank" style="color:{acc}">0{n}</div>
<div style="padding-bottom:16px"><div class="lbl">{brand}</div><div class="val" style="font-size:44px">{name}</div></div></div>
<div class="sub" style="font-size:31px;margin-top:22px">{what}</div>
<div style="margin-top:26px">{chip_html}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:22px">
<div class="card"><div class="lbl">LIST PRICE</div><div class="val" style="font-size:40px">{price}</div></div>
<div class="card"><div class="lbl">MAY SUIT</div><div class="val" style="font-size:34px">{fit}</div></div></div>
{extra}{SRC}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL BEAUTY · WINTER EDIT</div>
<h1>4 Korean <span class="a">sunscreens</span> worth wearing in winter</h1>
<div class="sub">Four K-beauty SPFs in the top 12 of Olive Young US's most-popular sunscreens, what's inside each, and how to pick.</div>
<div style="margin-top:44px"><span class="chip">Sun serum</span><span class="chip p">Essence</span><span class="chip">Cica</span><span class="chip p">Mineral</span></div>
<div class="note" style="margin-top:30px;font-size:26px">Checked this week (US time).</div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.2">
<div class="kicker" style="color:#5E8A6E">WHY SPF IN WINTER?</div>
<h2>UV doesn't take <span class="s">the winter off</span></h2>
<ul>
<li>UV still reaches skin on cold, clear days.</li>
<li>Snow can reflect UV and raise sunburn risk.</li>
<li>Many Korean routines end with SPF every morning, all year.</li>
</ul>
<div class="box">Dry winter skin? Hydrating "sun serum" textures are why these 4 are popular now.</div></div>"""},
prod(1, "SKIN1004", "Hyalu-Cica Water-Fit Sun Serum",
     "An airy, serum-like sunscreen with Madagascar centella and hyaluronic acid.",
     ["SPF 50 (US)", "Centella", "Hyaluronic acid", "Panthenol"], "$26.00 · 50ml", "Dry to combo"),
prod(2, "ROUND LAB", "Birch Juice Moisturizing UVLOCK",
     "An essence-type sunscreen built around birch sap for a light, hydrating feel.",
     ["SPF 45 (US)", "Birch sap", "Niacinamide", "Hyaluronic acid"], "$24.99 · 50ml", "Dehydrated skin", acc="#5E8A6E"),
prod(3, "MEDIHEAL", "Madecassoside Moisture Sun Serum",
     "A lightweight sun serum with madecassoside, a soothing compound from centella.",
     ["SPF 50+ (US)", "Madecassoside", "Niacinamide", "Hyaluronic acid"], "$22.00 · 50ml", "Sensitive, makeup days"),
prod(4, "GOODAL", "Heartleaf Soothing Zinc 100 Mineral Sunscreen",
     "A mineral (zinc oxide) sunscreen with heartleaf and centella. Brand claims no visible white film.",
     ["SPF 50 (US)", "Zinc oxide", "Heartleaf", "Centella"], "$24.00 · 50ml", "Prefer mineral filters", acc="#5E8A6E"),
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · HOW TO CHOOSE</div>
<h2>Pick by <span class="s">filter + feel</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Want the lightest serum feel</span><b>SKIN1004</b></div>
<div class="row"><span>Extra hydration</span><b>ROUND LAB</b></div>
<div class="row"><span>Under makeup, sensitive</span><b>MEDIHEAL</b></div>
<div class="row"><span>Mineral filters only</span><b>GOODAL</b></div>
<div class="row"><span>Lowest list price</span><b>MEDIHEAL ($22)</b></div>
</div>
<div class="box" style="font-size:28px">Apply as the last skincare step. Reapply at least every 2 hours outdoors.</div>
<div class="note">General info, not medical advice. Patch test new products.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Chemical or <span class="a">mineral</span> SPF?</h1>
<div class="sub">Comment 🧪 for chemical or 🪨 for mineral. Tell us your pick!</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]
