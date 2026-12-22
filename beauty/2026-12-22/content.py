DATE = "DEC 22, 2026"
SRC = '<div class="note">Rank: Olive Young US daily best-sellers, checked Dec 21 (US time). Olive Young US price at time of posting.</div>'

def prod(rank, brand, name, what, chips, price, fit, acc="#B4546A", extra=""):
    chip_html = "".join(f'<span class="chip{" p" if i % 2 else ""}">{c}</span>' for i, c in enumerate(chips))
    return {"acc": acc, "body": f"""<div style="zoom:1.22">
<div class="kicker">TOP 20 · BARRIER CREAM</div>
<div style="display:flex;align-items:flex-end;gap:30px;margin-top:20px"><div class="rank" style="color:{acc}">#{rank}</div>
<div style="padding-bottom:16px"><div class="lbl">{brand}</div><div class="val" style="font-size:46px">{name}</div></div></div>
<div class="sub" style="font-size:31px;margin-top:22px">{what}</div>
<div style="margin-top:26px">{chip_html}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:22px">
<div class="card"><div class="lbl">PRICE</div><div class="val" style="font-size:40px">{price}</div></div>
<div class="card"><div class="lbl">MAY SUIT</div><div class="val" style="font-size:34px">{fit}</div></div></div>
{extra}{SRC}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL BEAUTY · WINTER EDIT</div>
<h1>4 winter <span class="a">barrier creams</span> in Olive Young's top 20</h1>
<div class="sub">Four Korean creams on the Olive Young US daily best-seller list right now, what's inside each, and how to pick.</div>
<div style="margin-top:44px"><span class="chip">#4</span><span class="chip p">#10</span><span class="chip">#13</span><span class="chip p">#18</span></div>
<div class="note" style="margin-top:30px;font-size:26px">Ranks checked Dec 21, 2026 (US time).</div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.2">
<div class="kicker" style="color:#5E8A6E">WHY NOW</div>
<h2>Cold air + indoor heat = <span class="s">tight, dry skin</span></h2>
<ul>
<li>A "barrier cream" focuses on holding moisture in, not just adding it.</li>
<li>Look for ceramides, squalane, panthenol or centella on the label.</li>
<li>All 4 picks below list at least one of these.</li>
</ul>
<div class="box">Tip: apply on slightly damp skin, right after toner or serum.</div></div>"""},
prod(4, "CENTELLIAN24", "Madeca Cream Time Reverse",
     "A centella cream that adds peptides and a touch of retinol for a firmer, smoother look.",
     ["TECA (centella)", "Peptides", "Ceramide NP", "Retinol"], "$30.49 · 50ml", "Texture + firmness",
     extra='<div class="note" style="margin-top:14px">Contains retinol: patch test, start at night, wear SPF.</div>'),
prod(10, "ILLIYOON", "Ceramide Ato Concentrate Cream",
     "A rich, budget barrier cream built on black-soybean phytoceramide.",
     ["Phytoceramide", "Ceramide NP", "Cholesterol"], "$9.99 · 75ml", "Very dry, sensitive", acc="#5E8A6E",
     extra='<div class="note" style="margin-top:14px">Brand claim: up to 100 hours of hydration.</div>'),
prod(13, "DR.ALTHEA", "345 Relief Cream",
     "A light cream that mixes soothing and post-breakout care in one step.",
     ["Niacinamide", "Resveratrol", "Ceramide NP", "Centella", "Rice bran PDRN"], "$27.00 · 50ml", "Post-breakout marks"),
prod(18, "S.NATURE", "Aqua Squalane Moisturizing Cream",
     "A lightweight cream centered on squalane for a non-greasy feel.",
     ["Squalane", "Panthenol", "Hyaluronic acid"], "from $18.99", "Combo, oily-ish", acc="#5E8A6E"),
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · HOW TO CHOOSE</div>
<h2>Match the cream to the <span class="s">skin problem</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Very dry or tight</span><b>ILLIYOON</b></div>
<div class="row"><span>Shiny T-zone</span><b>S.NATURE</b></div>
<div class="row"><span>Post-breakout marks</span><b>Dr.Althea 345</b></div>
<div class="row"><span>Texture + firmness</span><b>Centellian24</b></div>
<div class="row"><span>Tightest budget</span><b>ILLIYOON ($9.99)</b></div>
</div>
<div class="note">General info, not medical advice. Patch test new products.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Rich cream or <span class="a">light gel</span>?</h1>
<div class="sub">Comment 🧈 for rich or 💧 for light. We'll cover the most-voted texture next.</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]
