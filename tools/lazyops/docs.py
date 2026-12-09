import sys, csv
from datetime import datetime, timedelta, timezone
from content import REELS, CAROUSEL, YOUTUBE
OUT=sys.argv[1]
KST=timezone(timedelta(hours=9))
def kst(s): return datetime.fromisoformat(s).astimezone(KST).strftime("%Y-%m-%d %H:%M KST")
def est(s): return datetime.fromisoformat(s).strftime("%a %b %d, %I:%M %p EST")
L=["# @lazyops.ai_ — Week 1 Execution Package","","Tone: deadpan US operator. \"I'm not a genius. I'm lazy, so I built a system.\"",""]
for k,r in enumerate(REELS,1):
    L+=[f"## {r['title']}",f"**Slot:** {est(r['slot_est'])} ({kst(r['slot_est'])}) · Buffer → Instagram Reel · file `reels/{r['id']}.mp4`","",
        "### Hook (0–3s)",f"> {r['cuts'][0][0]} {r['cuts'][1][0]}","","### On-screen captions (1.5s per cut)","","| # | Time | Caption |","|---|---|---|"]
    for i,(t,_) in enumerate(r['cuts']): L.append(f"| {i+1} | {i*1.5:.1f}–{(i+1)*1.5 if i<len(r['cuts'])-1 else i*1.5+2.5:.1f}s | {t} |")
    L+=["","### Voiceover script (optional, for AI voice or face-cam)"]+[f"- {v}" for v in r['voiceover']]
    a=r['audio'];L+=["","### Reels audio & pacing guide",f"- **Mood:** {a['mood']}",f"- **Tempo:** {a['bpm']}",f"- **Beat drop:** {a['drop']}",f"- **Trending-audio search keywords:** {', '.join(a['search_keywords'])}",
        "","### Caption","```",r['caption']+"\n\n"+r['hashtags'],"```","","### Visual generation prompt (Midjourney / Flux / video tools)","```",r['visual_prompt'],"```",""]
c=CAROUSEL
L+=[f"## {c['title']}",f"**Slot:** {est(c['slot_est'])} ({kst(c['slot_est'])}) · Buffer → Instagram carousel · files `carousel/slide_01–07.png`","","### Slide copy"]
for i,s in enumerate(c['slides'],1): L.append(f"{i}. **{s['kicker']}**: {s['head'].replace(chr(10),' ')}"+(f" / {s['body'].replace(chr(10),' ')}" if s['body'] else ""))
L+=["","### Caption","```",c['caption']+"\n\n"+c['hashtags'],"```","","### Visual prompt","```",c['visual_prompt'],"```",""]
y=YOUTUBE
L+=["## YouTube Regular #1 (8–10 min)",f"**Upload slot:** {est(y['slot_est'])} ({kst(y['slot_est'])})","","### Title A/B/C"]+[f"- {chr(65+i)}: {t}" for i,t in enumerate(y['titles'])]
L+=["","### Thumbnail text (≤4 words, high contrast)"]+[f"- {t}" for t in y['thumbs']]+["","Thumbnail prompt:","```",y['thumb_prompt'],"```","","### 0–30s opening script","| Time | Visual | Line |","|---|---|---|"]
L+=[f"| {a} | {b} | {c_} |" for a,b,c_ in y['opening']]
L+=["","### Full timeline","| Time | Segment |","|---|---|"]+[f"| {a} | {b} |" for a,b in y['timeline']]
L+=["","### Retention resets (every ~2 min)"]+[f"- **{a}**: {b}" for a,b in y['retention']]+["","### Description CTA","```",y['description_cta'],"```",""]
L+=["## Publishing map (EST golden hours → KST)","| Content | EST | KST | CTA / conversion |","|---|---|---|---|",
 f"| Reel 1 | {est(REELS[0]['slot_est'])} | {kst(REELS[0]['slot_est'])} | Comment SYSTEM → DM cheat sheet |",
 f"| Carousel 1 | {est(c['slot_est'])} | {kst(c['slot_est'])} | Save + Comment SYSTEM |",
 f"| Reel 2 | {est(REELS[1]['slot_est'])} | {kst(REELS[1]['slot_est'])} | Comment FLOW → DM template |",
 f"| Reel 3 | {est(REELS[2]['slot_est'])} | {kst(REELS[2]['slot_est'])} | Comment SYSTEM / link in bio |",
 f"| YouTube #1 | {est(y['slot_est'])} | {kst(y['slot_est'])} | Description link → free template |",""]
open(f"{OUT}/lazyops_week1_package.md","w").write("\n".join(L))
with open(f"{OUT}/buffer_schedule_week1.csv","w",newline="") as fh:
    w=csv.writer(fh);w.writerow(["content","type","due_est","due_kst","media","caption"])
    for r in REELS: w.writerow([r['title'],"reel",r['slot_est'],kst(r['slot_est']),f"reels/{r['id']}.mp4",r['caption']+"\n\n"+r['hashtags']])
    w.writerow([c['title'],"carousel",c['slot_est'],kst(c['slot_est']),"carousel/slide_01..07.png",c['caption']+"\n\n"+c['hashtags']])
