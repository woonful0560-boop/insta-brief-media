"""Last-week performance → planning notes for next week.

The weekly run pulls post metrics (Metricool first, Buffer `list_posts includeMetrics` as
fallback), normalizes them to a JSON list, and runs this to rank by saves and reach.

usage: python insights.py METRICS.json OUT_DIR
METRICS.json: [{"id", "type": "reel|carousel", "posted_at": ISO, "text": caption,
                "reach": int, "saves": int, "comments": int, "likes": int, "shares": int,
                "source": "metricool|buffer"}]
Writes OUT_DIR/insights.md: top posts by save rate and reach, and the features they share
(format, hook pattern, weekday/time, caption length, CTA) to copy next week.
"""
import json, os, re, sys
from datetime import datetime, timedelta, timezone

ET = timezone(timedelta(hours=-5))  # EST; switch to -4 after the 2nd Sunday of March


def hook(t): return (t or "").strip().split("\n")[0][:90]


def features(p):
    t = p.get("text") or ""
    h = hook(t)
    dt = datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")).astimezone(ET) if p.get("posted_at") else None
    return {
        "format": p.get("type", "?"),
        "hook": h,
        "hook_has_number": bool(re.search(r"\d", h)),
        "hook_has_money_or_time": bool(re.search(r"\$|\bmin|\bhour|\bhrs?\b|\bdays?\b", h, re.I)),
        "hook_words": len(h.split()),
        "slot_et": dt.strftime("%a %H:%M") if dt else "?",
        "caption_chars": len(t),
    }


def main(path, out):
    rows = json.load(open(path))
    for r in rows:
        reach = max(1, int(r.get("reach") or 0))
        r["save_rate"] = round(100 * int(r.get("saves") or 0) / reach, 2)
        r["f"] = features(r)
    by_save = sorted(rows, key=lambda r: (r["save_rate"], r.get("saves") or 0), reverse=True)
    by_reach = sorted(rows, key=lambda r: r.get("reach") or 0, reverse=True)
    L = ["# Last week insights (feed into next week's plan)", "",
         f"Posts analysed: {len(rows)} · source: {', '.join(sorted({r.get('source','?') for r in rows})) or '-'}", ""]
    if not rows:
        L += ["No metrics yet. Keep the default plan (2 reels : 2 carousels, default slots)."]
    else:
        L += ["| Post | Format | Slot ET | Reach | Saves | Save % | Comments | Hook |", "|---|---|---|---|---|---|---|---|"]
        for r in by_save:
            f = r["f"]
            L.append(f"| {r.get('id','')[-6:]} | {f['format']} | {f['slot_et']} | {r.get('reach',0)} | {r.get('saves',0)} | {r['save_rate']} | {r.get('comments',0)} | {f['hook']} |")
        top_s, top_r = by_save[0], by_reach[0]
        fmt_avg = {}
        for r in rows:
            fmt_avg.setdefault(r["f"]["format"], []).append(r["save_rate"])
        fmt_line = ", ".join(f"{k} {sum(v)/len(v):.2f}%" for k, v in fmt_avg.items())
        L += ["", "## Copy next week",
              f"- Best save rate: {top_s['f']['format']} at {top_s['f']['slot_et']} ET — \"{top_s['f']['hook']}\" ({top_s['save_rate']}%)",
              f"- Best reach: {top_r['f']['format']} at {top_r['f']['slot_et']} ET — \"{top_r['f']['hook']}\" ({top_r.get('reach',0)})",
              f"- Avg save rate by format: {fmt_line}",
              f"- Hooks with a number/time/$: {sum(r['f']['hook_has_money_or_time'] for r in rows)}/{len(rows)} posts",
              "", "## Rules for the planner",
              "- Reuse the best-save post's structure (format + hook pattern) for one carousel.",
              "- Reuse the best-reach post's hook pattern for Reel A.",
              "- Move a slot only if the same weekday/time won twice; otherwise keep strategy.DEFAULT_SLOTS_ET.",
              "- Keep the 2:2 mix unless carousels' avg save rate is below reels' for 2 weeks running."]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "insights.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
