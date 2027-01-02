DATE = "JAN 2, 2027"
SRC = '<div class="note">Rank: Olive Young US skincare best-sellers ("Trending"), checked Jan 1 (US time). Olive Young US price at time of posting; options and prices vary.</div>'

def prod(n, rank, brand, name, what, chips, price, fit, acc="#B4546A"):
    chip_html = "".join(f'<span class="chip{" p" if i % 2 else ""}">{c}</span>' for i, c in enumerate(chips))
    return {"acc": acc, "body": f"""<div style="zoom:1.2">
<div class="kicker">TONER PAD EDIT · PICK {n}/3</div>
<div style="display:flex;align-items:flex-end;gap:30px;margin-top:20px"><div class="rank" style="color:{acc}">#{rank}</div>
<div style="padding-bottom:16px"><div class="lbl">{brand}</div><div class="val" style="font-size:42px">{name}</div></div></div>
<div class="sub" style="font-size:31px;margin-top:22px">{what}</div>
<div style="margin-top:26px">{chip_html}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:22px">
<div class="card"><div class="lbl">PRICE</div><div class="val" style="font-size:36px">{price}</div></div>
<div class="card"><div class="lbl">MAY SUIT</div><div class="val" style="font-size:34px">{fit}</div></div></div>
{SRC}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL BEAUTY · TONER PAD EDIT</div>
<h1>3 toner pads in Olive Young's <span class="a">top 30</span></h1>
<div class="sub">The pre-soaked pads Korea swipes, pats and masks with, all on Olive Young US's skincare best-sellers.</div>
<div style="margin-top:44px"><span class="chip">Pick-by-concern</span><span class="chip p">Pore care</span><span class="chip">Calming moisture</span></div>
<div class="note" style="margin-top:30px;font-size:26px">Checked Jan 1 (US time). General info, not medical advice.</div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.2">
<div class="kicker" style="color:#5E8A6E">WHAT IS A TONER PAD?</div>
<h2>Toner + cotton pad, <span class="s">in one jar</span></h2>
<ul>
<li>Pads come pre-soaked in a toner-like essence, so no extra cotton needed.</li>
<li>Swipe after cleansing, or leave one on a spot for a few minutes like a mini mask.</li>
<li>Many have two sides: a textured side to wipe, a smooth side to pat.</li>
</ul>
<div class="box">Formulas range from gentle hydration to acid exfoliation. Here are 3 very different ones.</div></div>"""},
prod(1, 7, "MEDIHEAL", "Toner Pad 100 + 100 Pads Duo Set",
     "A pad line you pick by concern: Olive Young US lists it in 8 types. The brand's pads include madecassoside (calming) and vitamin C (brightening) versions.",
     ["200 pads", "8 types", "Madecassoside", "Vitamin C"], "from $39.99", "Pick by concern"),
prod(2, 25, "REJURAN", "Pore Tightening Toner Pad",
     "A gentle exfoliating pad for the look of pores and texture, with REJURAN's c-PDRN.",
     ["c-PDRN", "AHA · BHA · PHA · LHA", "Niacinamide", "60 pads"], "from $29.00", "Oily, visible pores", acc="#5E8A6E"),
prod(3, 28, "SKINFOOD", "Carrot Carotene Calming Water Pad",
     "A thick, soft pad with carrot root extract and carrot seed oil for a quick moisture boost.",
     ["Carrot extract", "Beta-carotene", "Hyaluronate", "60 pads"], "from $22.00", "Dry, sensitive-feeling"),
{"acc": "#B4546A", "body": """<div style="zoom:1.12">
<div class="kicker">HOW TO USE</div>
<h2>Swipe, pat, <span class="a">or mask</span></h2>
<ul>
<li>After cleansing, wipe gently along the skin with one pad.</li>
<li>Pat in the leftover essence, then serum and moisturizer.</li>
<li>Mini mask: leave on dry or oily spots for a few minutes, then remove.</li>
<li>Acid pads: skip other exfoliants that night and wear SPF by day.</li>
</ul>
<div class="box" style="font-size:28px">Stinging or redness? Use it less often and patch test new products.</div></div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · HOW TO CHOOSE</div>
<h2>Pick by <span class="s">skin goal</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Pores + rough texture</span><b>REJURAN</b></div>
<div class="row"><span>Dry or easily flushed</span><b>SKINFOOD</b></div>
<div class="row"><span>Want a type per concern</span><b>MEDIHEAL</b></div>
<div class="row"><span>Most pads per box</span><b>MEDIHEAL (200)</b></div>
<div class="row"><span>Lowest start price</span><b>SKINFOOD ($22)</b></div>
</div>
<div class="box" style="font-size:28px">Start with one pad a day and see how skin feels.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Swipe or <span class="a">mask</span>?</h1>
<div class="sub">Comment ✨ if you swipe or 🧖 if you leave pads on as a mini mask.</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]
