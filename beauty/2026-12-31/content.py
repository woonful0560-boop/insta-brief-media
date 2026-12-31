DATE = "DEC 31, 2026"
SRC = '<div class="note">Rank: Olive Young US skincare best-sellers ("Trending"), checked Dec 31. Olive Young US price at time of posting; prices vary.</div>'

def prod(n, rank, brand, name, what, chips, price, fit, acc="#B4546A"):
    chip_html = "".join(f'<span class="chip{" p" if i % 2 else ""}">{c}</span>' for i, c in enumerate(chips))
    return {"acc": acc, "body": f"""<div style="zoom:1.2">
<div class="kicker">VITAMIN A EDIT · PICK {n}/4</div>
<div style="display:flex;align-items:flex-end;gap:30px;margin-top:20px"><div class="rank" style="color:{acc}">#{rank}</div>
<div style="padding-bottom:16px"><div class="lbl">{brand}</div><div class="val" style="font-size:42px">{name}</div></div></div>
<div class="sub" style="font-size:31px;margin-top:22px">{what}</div>
<div style="margin-top:26px">{chip_html}</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:22px">
<div class="card"><div class="lbl">PRICE</div><div class="val" style="font-size:38px">{price}</div></div>
<div class="card"><div class="lbl">MAY SUIT</div><div class="val" style="font-size:34px">{fit}</div></div></div>
{SRC}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL BEAUTY · VITAMIN A EDIT</div>
<h1>4 retinoids in Olive Young's <span class="a">top 50</span> now</h1>
<div class="sub">Retinol and retinal picks on Olive Young US's skincare best-sellers: strength, formula and price.</div>
<div style="margin-top:44px"><span class="chip">Retinal booster</span><span class="chip p">Retinol cream</span><span class="chip">Eye cream</span><span class="chip p">Retinal serum</span></div>
<div class="note" style="margin-top:30px;font-size:26px">Checked Dec 31 (US time). General info, not medical advice.</div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.2">
<div class="kicker" style="color:#5E8A6E">RETINOL VS RETINAL</div>
<h2>Same family, <span class="s">one step apart</span></h2>
<ul>
<li>Both are vitamin A derivatives used in skincare for texture and fine lines.</li>
<li>Skin converts retinol to retinal, then to retinoic acid.</li>
<li>Retinal is one step closer, so it's often seen as faster but can feel stronger.</li>
</ul>
<div class="box">All 4 below are night-time products. Here's how they differ.</div></div>"""},
prod(1, 8, "celimax", "The Vita-A Retinal Shot Tightening Booster",
     "A lightweight booster with 0.1% retinal, peptides (Matrixyl 3000) and panthenol.",
     ["0.1% retinal", "3% Matrixyl", "1% panthenol", "Niacinamide"], "$21.99 sale · 15ml", "Retinal first-timers"),
prod(2, 37, "COSRX", "The Retinol 0.1 Cream",
     "A 0.1% retinol cream the brand pitches to first-time retinol users.",
     ["0.1% retinol", "Adenosine", "Tocotrienol", "Panthenol"], "$27.00 · 20ml", "Total beginners", acc="#5E8A6E"),
prod(3, 46, "Anua", "Retinol 0.1 Caffeine Revitalizing Eye Cream",
     "A fragrance-free eye cream pairing retinol with caffeine and niacinamide.",
     ["0.1% retinol", "1% caffeine", "5% niacinamide", "Ceramides"], "$22.00 sale · 30g", "Under-eye area"),
prod(4, 47, "K-SECRET", "Seoul 1988 Serum: Retinal Liposome 2% + Black Ginseng",
     "An evening serum with an encapsulated retinal complex and black ginseng extract.",
     ["Retinal liposome", "Black ginseng", "Niacinamide", "Bakuchiol"], "$22.00 · 30ml", "Serum lovers", acc="#5E8A6E"),
{"acc": "#B4546A", "body": """<div style="zoom:1.12">
<div class="kicker">HOW TO START</div>
<h2>Go <span class="a">low + slow</span></h2>
<ul>
<li>Night only. Start 2–3 nights a week with a small amount.</li>
<li>Follow with moisturizer; build up as your skin adjusts.</li>
<li>Wear SPF every morning: retinoids can raise sun sensitivity.</li>
<li>Tingling or flaking? Use it less often.</li>
</ul>
<div class="box" style="font-size:28px">Pregnant, breastfeeding or under treatment? Ask a doctor first.</div>
<div class="note">Patch test new products.</div></div>"""},
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · HOW TO CHOOSE</div>
<h2>Pick by <span class="s">format + area</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Never used vitamin A</span><b>COSRX 0.1 Cream</b></div>
<div class="row"><span>Want to try retinal</span><b>celimax Booster</b></div>
<div class="row"><span>Eye area only</span><b>Anua Eye Cream</b></div>
<div class="row"><span>Prefer a serum</span><b>K-SECRET 1988</b></div>
<div class="row"><span>Lowest price today</span><b>celimax ($21.99)</b></div>
</div>
<div class="box" style="font-size:28px">Use one retinoid at a time, not all four.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Retinol or <span class="a">retinal</span>?</h1>
<div class="sub">Comment 🌙 for retinol or ⚡ for retinal. Which one is in your routine?</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]
