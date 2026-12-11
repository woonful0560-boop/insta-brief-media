"""Weekly package + schedule CSV + landing page.

usage: python docs.py OUT_DIR            # package md + csv into OUT_DIR, and rebuild docs/lazyops/cheatsheet.html
       python docs.py --site-only        # only rebuild the cheat sheet (e.g. after filling strategy.LINKS)
"""
import os, sys, csv, html
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strategy as S

REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
TPL = os.path.join(HERE, "site", "cheatsheet.tpl.html")
SITE_OUT = os.path.join(REPO, "docs", "lazyops", "cheatsheet.html")
KST = timezone(timedelta(hours=9))


# ------------------------------------------------------------------ landing page CTAs
def _utm(url, section):
    if not url or "utm_" in url:
        return url
    return f"{url}{'&' if '?' in url else '?'}utm_source=instagram&utm_medium=cheatsheet&utm_content={section}"


def _btn(key, label, section, primary=False, utm=True):
    url = S.link(key)
    if not url:
        return ""  # owner hasn't supplied it yet: hide the button
    url = _utm(url, section) if utm else url
    is_aff = key.startswith("aff_") and key not in S.missing_links()
    rel = ' rel="nofollow sponsored"' if is_aff else (' rel="nofollow"' if key.startswith("aff_") else "")
    return f'<a class="b{" p" if primary else ""}" href="{html.escape(url)}"{rel} data-cta="{section}:{key}">{label}</a>'


def _cta_block(section, label, text, buttons, hero=False, needs=None, alt=None):
    if needs and needs in S.missing_links() and alt:
        text = alt  # primary link not supplied yet: don't promise it
    btns = "".join(b for b in buttons if b)
    if not btns:
        btns = f'<a class="b p" href="https://www.instagram.com/lazyops.ai_/" data-cta="{section}:follow">Follow @lazyops.ai_ for next week\'s workflow</a>'
    aff = any("sponsored" in b for b in buttons if b)  # only real affiliate links trigger the disclosure
    note = '<div class="aff">Some tool links are affiliate links. They cost you nothing extra.</div>' if aff else ""
    return (f'<div class="cta{" hero" if hero else ""}" id="cta-{section}"><div class="lbl">{label}</div>'
            f"<p>{text}</p><div class=\"row\">{btns}</div>{note}</div>")


CTAS = {
    "top": lambda: _cta_block(
        "top", "START HERE",
        f"You're in the right place if you commented <b>{S.CTA_KEYWORD}</b>. Skim the map, steal the prompts, "
        "and get one new time-saving workflow in your inbox every week.",
        [_btn("newsletter", "Get the weekly workflow (free)", "top", primary=True),
         _btn("template", "Grab the ready-made template", "top")], hero=True, needs="newsletter",
        alt=f"You're in the right place if you commented <b>{S.CTA_KEYWORD}</b>. Skim the map, steal the prompts, "
            "and follow for one new time-saving workflow every week."),
    "map": lambda: _cta_block(
        "map", "NEXT STEP",
        "Don't build from a blank canvas. Start with the glue tool and copy the template.",
        [_btn("template", "Copy the template", "map", primary=True),
         _btn("aff_make", "Try Make", "map", utm=False),
         _btn("aff_zapier", "Try Zapier", "map", utm=False)], needs="template",
        alt="Don't overthink it. Pick a glue tool below and wire up the first step tonight."),
    "stack": lambda: _cta_block(
        "stack", "PICK YOUR STACK",
        "Pick one per row, set a spend cap on day one, and give each tool the 14-day rule.",
        [_btn("aff_make", "Make", "stack", utm=False), _btn("aff_zapier", "Zapier", "stack", utm=False),
         _btn("aff_n8n", "n8n", "stack", utm=False), _btn("aff_scheduler", "Buffer", "stack", utm=False),
         _btn("newsletter", "Get my stack updates", "stack", primary=True)]),
    "flow": lambda: _cta_block(
        "flow", "SKIP THE SETUP",
        "Want this loop pre-built? The template has the sheet columns, the trigger and both prompts wired in.",
        [_btn("template", "Get the morning-loop template", "flow", primary=True),
         _btn("aff_make", "Build it in Make", "flow", utm=False),
         _btn("aff_n8n", "Build it in n8n", "flow", utm=False)], needs="template",
        alt="Build it once in your glue tool of choice. Copy Prompts A and B below and you're 80% done."),
    "prompts": lambda: _cta_block(
        "prompts", "MORE PROMPTS",
        "One new copy-paste prompt + workflow every week. No fluff, unsubscribe anytime.",
        [_btn("newsletter", "Send me next week's prompt", "prompts", primary=True),
         _btn("template", "Get the full template", "prompts")], needs="newsletter",
        alt="One new copy-paste prompt + workflow every week on Instagram. Follow so you don't miss it."),
}


def build_site():
    s = open(TPL, encoding="utf-8").read()
    for sec, fn in CTAS.items():
        s = s.replace("{{CTA:%s}}" % sec, fn())
    for key in S.LINKS:
        s = s.replace("{{L:%s}}" % key, html.escape(S.link(key) or "#"))
    s = s.replace("{{KEYWORD}}", S.CTA_KEYWORD)
    open(SITE_OUT, "w", encoding="utf-8").write(s)
    miss = S.missing_links()
    print(f"cheatsheet -> {SITE_OUT}")
    if miss:
        print("  missing links (fallback used / button hidden):", ", ".join(miss))


# ------------------------------------------------------------------ weekly package
def kst(s): return datetime.fromisoformat(s).astimezone(KST).strftime("%Y-%m-%d %H:%M KST")
def et(s): return datetime.fromisoformat(s).strftime("%a %b %d, %I:%M %p ET")


def build_package(OUT):
    import content as C
    reels = C.REELS
    cars = getattr(C, "CAROUSELS", None) or [C.CAROUSEL]
    week = getattr(C, "WEEK", os.path.basename(os.path.normpath(OUT)))
    multi = len(cars) > 1
    L = [f"# @lazyops.ai_ — {week} Execution Package", "",
         "Tone: deadpan US operator. \"I'm not a genius. I'm lazy, so I built a system.\"",
         f"Format mix: {len(reels)} reels : {len(cars)} carousels · CTA keyword: **{S.CTA_KEYWORD}** → {S.CHEATSHEET}", ""]
    for r in reels:
        L += [f"## {r['title']}", f"**Slot:** {et(r['slot_est'])} ({kst(r['slot_est'])}) · Buffer → Instagram Reel · file `reels/{r['id']}.mp4`", "",
              "### Hook (0–3s)", f"> {r['cuts'][0][0]} {r['cuts'][1][0]}", "", "### On-screen captions (1.5s per cut)", "",
              "| # | Time | Caption |", "|---|---|---|"]
        for i, (t, _) in enumerate(r['cuts']):
            L.append(f"| {i+1} | {i*1.5:.1f}–{(i+1)*1.5 if i < len(r['cuts'])-1 else i*1.5+2.5:.1f}s | {t} |")
        L += ["", "### Voiceover script (optional, for AI voice or face-cam)"] + [f"- {v}" for v in r['voiceover']]
        a = r.get('audio')
        if a:
            L += ["", "### Reels audio & pacing guide", f"- **Mood:** {a['mood']}", f"- **Tempo:** {a['bpm']}", f"- **Beat drop:** {a['drop']}",
                  f"- **Trending-audio search keywords:** {', '.join(a['search_keywords'])}"]
        L += ["", "### Caption", "```", r['caption'] + "\n\n" + r['hashtags'], "```", "",
              "### Visual generation prompt (Midjourney / Flux / video tools)", "```", r['visual_prompt'], "```", ""]
    for c in cars:
        files = f"carousel/{c['id']}/slide_01–{len(c['slides']):02d}.png" if multi else f"carousel/slide_01–{len(c['slides']):02d}.png"
        L += [f"## {c['title']}", f"**Slot:** {et(c['slot_est'])} ({kst(c['slot_est'])}) · Buffer → Instagram carousel · files `{files}`", "", "### Slide copy"]
        for i, s in enumerate(c['slides'], 1):
            L.append(f"{i}. **{s['kicker']}**: {s['head'].replace(chr(10),' ')}" + (f" / {s['body'].replace(chr(10),' ')}" if s['body'] else ""))
        L += ["", "### Caption", "```", c['caption'] + "\n\n" + c['hashtags'], "```", "", "### Visual prompt", "```", c['visual_prompt'], "```", ""]
    y = getattr(C, "YOUTUBE", None)
    if y:
        L += ["## YouTube regular video (8–10 min, plan only)", f"**Upload slot:** {et(y['slot_est'])} ({kst(y['slot_est'])})", "", "### Title A/B/C"]
        L += [f"- {chr(65+i)}: {t}" for i, t in enumerate(y['titles'])]
        L += ["", "### Thumbnail text (≤4 words, high contrast)"] + [f"- {t}" for t in y['thumbs']] + ["", "Thumbnail prompt:", "```", y['thumb_prompt'], "```", "",
              "### 0–30s opening script", "| Time | Visual | Line |", "|---|---|---|"]
        L += [f"| {a} | {b} | {c_} |" for a, b, c_ in y['opening']]
        L += ["", "### Full timeline", "| Time | Segment |", "|---|---|"] + [f"| {a} | {b} |" for a, b in y['timeline']]
        L += ["", "### Retention resets (every ~2 min)"] + [f"- **{a}**: {b}" for a, b in y['retention']] + ["", "### Description CTA", "```", y['description_cta'], "```", ""]
    items = sorted([("Reel", r) for r in reels] + [("Carousel", c) for c in cars], key=lambda x: x[1]['slot_est'])
    L += ["## Publishing map (ET golden hours → KST)", "| Content | Slot key | ET | KST | CTA |", "|---|---|---|---|---|"]
    L += [f"| {k}: {it['title'].split('—')[-1].strip()} | {it.get('slot','')} | {et(it['slot_est'])} | {kst(it['slot_est'])} | Comment {S.CTA_KEYWORD} → DM cheat sheet · link in bio |" for k, it in items]
    L.append("")
    tag = week.split("-")[-1] if week else "week"
    open(f"{OUT}/lazyops_{tag}_package.md", "w").write("\n".join(L))
    with open(f"{OUT}/buffer_schedule_{tag}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["slot", "content", "type", "due_et", "due_kst", "media", "caption"])
        for k, it in items:
            if k == "Reel":
                media = f"reels/{it['id']}.mp4"
            else:
                media = f"carousel/{it['id']}/slide_*.png" if multi else "carousel/slide_*.png"
            w.writerow([it.get('slot', ''), it['title'], k.lower(), it['slot_est'], kst(it['slot_est']), media, it['caption'] + "\n\n" + it['hashtags']])
    print(f"package -> {OUT}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--site-only"]:
        build_site()
    else:
        build_package(sys.argv[1]); build_site()
