DATE = "DEC 29, 2026"
SRC = '<div class="note">Source: VISITKOREA (Korea Tourism Organization) tax refund guide, updated Oct 2026. Rules can change; check at the counter.</div>'

def tip(n, kicker, title, items, box=None, src=SRC, acc="#B4546A", cls="a"):
    lis = "".join(f"<li>{i}</li>" for i in items)
    bx = f'<div class="box">{box}</div>' if box else ""
    return {"acc": acc, "body": f"""<div style="zoom:1.12">
<div class="kicker" style="color:{acc}">TIP {n}/6 · {kicker}</div>
<h2>{title}</h2>
<ul>{lis}</ul>
{bx}
{src}</div>"""}

SLIDES = [
{"tag": "SWIPE →", "body": """
<div class="kicker">SEOUL SHOPPING GUIDE</div>
<h1>6 things to know before <span class="a">Olive Young Seoul</span></h1>
<div class="sub">Tax refund at the till, the numbers that matter, where to shop and when the big sales run.</div>
<div style="margin-top:44px"><span class="chip">Tax refund</span><span class="chip p">Passport</span><span class="chip">Store picks</span><span class="chip p">Sale months</span></div>
<div class="note" style="margin-top:30px;font-size:26px">For foreign visitors. Rules as of Dec 2026.</div>"""},
tip(1, "BRING YOUR PASSPORT", 'Tax can come off <span class="a">at the till</span>',
    ["Many Olive Young stores take the tax off at checkout for eligible visitors.",
     "Show your passport when you pay.",
     "Eligible: non-Korean citizens staying in Korea under 6 months."],
    box="The refund covers VAT and individual consumption tax."),
tip(2, "THE NUMBERS", 'The <span class="s">₩15K</span> rule', [], acc="#5E8A6E", src=SRC.replace('<div class="note">', '<div class="note" style="margin-top:26px">')),
tip(3, "KEEP IT SEALED", 'Tax-free items must stay <span class="a">unopened</span>',
    ["Items must be new, unopened and unused.",
     "You must leave Korea within 3 months of the purchase date.",
     "A refund operator can keep a fee, so you may get back less than the full tax."],
    box="Planning to test it in your hotel? Buy that one separately."),
tip(4, "BIG HAULS", 'Spent <span class="s">₩1M+</span> in one payment?',
    ["Pay the full price, then claim the refund at a downtown refund booth or the airport.",
     "Downtown booths: up to ₩6M per receipt. Airport counters: no purchase limit.",
     "At the airport: get the customs stamp before you check your bags."],
    acc="#5E8A6E", cls="s"),
tip(5, "WHERE TO SHOP", 'Go where staff <span class="a">speak your language</span>',
    ["151 Olive Young stores are designated for foreign tourists, with multilingual staff and info.",
     "Central Myeongdong Town (opened Mar 2026): 3 floors, about 15,000 products and 22 staffed checkouts.",
     "There, staff wear flag badges for English, Chinese or Japanese."],
    src='<div class="note">Sources: The Korea Times (Aug 2026), MTN News (Mar 2026).</div>'),
tip(6, "WHEN TO GO", 'Time your trip to the <span class="s">Olive Young Sale</span>',
    ["The big Olive Young Sale runs in March, June, September and December.",
     "More than 1,500 Korean beauty brands take part.",
     "Expect busier stores during sale weeks."],
    acc="#5E8A6E", src='<div class="note">Source: The Korea Times (Jun 2026). Dates and discounts vary by season.</div>'),
{"acc": "#5E8A6E", "body": """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">QUICK TAKE · CHECKLIST</div>
<h2>Before you <span class="s">check out</span></h2>
<div class="card" style="margin-top:34px;padding:10px 36px">
<div class="row"><span>Passport on you</span><b>✓</b></div>
<div class="row"><span>Payment ₩15K to under ₩1M</span><b>Till refund</b></div>
<div class="row"><span>Payment ₩1M or more</span><b>Booth / airport</b></div>
<div class="row"><span>Trip total over ₩5M</span><b>Booth / airport</b></div>
<div class="row"><span>Keep items sealed</span><b>✓</b></div>
<div class="row"><span>Leave within 3 months</span><b>✓</b></div>
</div>
<div class="note">General info, not tax advice. Check the refund sign at the counter.</div></div>"""},
{"tag": "SAVE ♡", "body": """<div style="zoom:1.15">
<div class="kicker">YOUR TURN</div>
<h1>Skincare or <span class="a">makeup</span> haul?</h1>
<div class="sub">Comment 🧴 for skincare or 💄 for makeup. What's first on your Seoul list?</div>
<div class="box" style="font-size:34px"><b>Follow @seoultrend.picks</b><br>for weekly Seoul beauty picks</div>
<div class="note" style="margin-top:30px">📌 Save this for your next Olive Young haul</div></div>"""},
]

# Tip 2 body: number cards instead of bullets
SLIDES[2]["body"] = """<div style="zoom:1.12">
<div class="kicker" style="color:#5E8A6E">TIP 2/6 · THE NUMBERS</div>
<h2>The rules for a <span class="s">till refund</span></h2>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:34px">
<div class="card"><div class="lbl">MIN PER PAYMENT</div><div class="val" style="font-size:52px">₩15,000</div></div>
<div class="card"><div class="lbl">MAX PER PAYMENT</div><div class="val" style="font-size:44px">under ₩1M</div></div>
<div class="card"><div class="lbl">TRIP TOTAL</div><div class="val" style="font-size:52px">₩5M max</div></div>
<div class="card"><div class="lbl">LEAVE KOREA</div><div class="val" style="font-size:44px">within 3 mo</div></div>
</div>
<div class="box" style="font-size:28px">Each payment is checked on its own, so look at your receipt total before you pay.</div>
""" + SRC.replace('<div class="note">', '<div class="note" style="margin-top:20px">') + "</div>"
