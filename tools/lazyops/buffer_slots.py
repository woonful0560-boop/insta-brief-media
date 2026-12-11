"""Buffer slot guard: decide how many lazyops posts can be scheduled safely.

Buffer's free plan caps scheduled posts at 10 for the WHOLE organization (all channels:
lazyops, seoultrend, mystery, ...). This script never calls Buffer; the weekly run dumps
Buffer `list_posts` results to JSON and passes them in, then schedules only what it prints.

usage:
  python buffer_slots.py ORG_SCHEDULED.json WEEK_POSTS.json --want reel_a carousel_a carousel_b reel_b \
         [--reserve 2] [--limit 10] [--out plan.json]

  ORG_SCHEDULED.json : list_posts(organizationId, status=[scheduled]) result (all channels; edges[] or list)
  WEEK_POSTS.json    : list_posts(channelIds=[lazyops], dueAt=target week, any status) result
  --want             : slot keys built this week, from content.py `slot` fields

Prints a plan: per-channel usage, free slots, which slot keys to schedule now, which to defer.
Exit code 0 always; the plan's "schedule" list is the only thing to create.
"""
import argparse, json, os, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strategy as S


def _nodes(path):
    d = json.load(open(path))
    if isinstance(d, dict):
        d = d.get("edges", d.get("posts", []))
    return [e.get("node", e) for e in d]


def plan(org_posts, week_posts, want, limit=S.BUFFER_ORG_LIMIT, reserve=S.RESERVE_FOR_OTHERS,
         channel=S.BUFFER_CHANNEL, priority=S.PRIORITY):
    scheduled = [p for p in org_posts if p.get("status") in ("scheduled", "needs_approval", "sending")]
    per_channel = Counter(p.get("channelId") for p in scheduled)
    used = len(scheduled)
    # Reserve slots for other accounts, but never more than the limit allows.
    others = used - per_channel.get(channel, 0)
    free_total = max(0, limit - used)
    free_for_us = max(0, free_total - reserve)

    # Duplicate guard: a slot is taken if this channel already has a live post that day.
    live = [p for p in week_posts if p.get("status") not in ("error",) and p.get("channelId", channel) == channel]
    taken_days = {(p.get("dueAt") or "")[:10] for p in live}

    order = [k for k in priority if k in want] + [k for k in want if k not in priority]
    return {
        "org_limit": limit, "org_scheduled": used, "by_channel": dict(per_channel),
        "other_channels_scheduled": others, "reserve_for_others": reserve,
        "free_total": free_total, "free_for_lazyops": free_for_us,
        "already_in_week": sorted(taken_days),
        "order": order,
        "note": "Pass due-day (UTC date of dueAt) per slot with --due to enable day-level duplicate skip.",
    }, taken_days


def finalize(p, taken_days, due_map):
    sched, defer, dup = [], [], []
    for k in p["order"]:
        day = due_map.get(k)
        if day and day in taken_days:
            dup.append(k); continue
        (sched if len(sched) < p["free_for_lazyops"] else defer).append(k)
    p.update(schedule=sched, defer=defer, skip_duplicate=dup)
    p.pop("note", None)
    return p


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("org_json"); ap.add_argument("week_json")
    ap.add_argument("--want", nargs="+", required=True)
    ap.add_argument("--due", nargs="*", default=[], help="slot=YYYY-MM-DD (UTC date of dueAt)")
    ap.add_argument("--reserve", type=int, default=S.RESERVE_FOR_OTHERS)
    ap.add_argument("--limit", type=int, default=S.BUFFER_ORG_LIMIT)
    ap.add_argument("--out")
    a = ap.parse_args()
    p, taken = plan(_nodes(a.org_json), _nodes(a.week_json), a.want, a.limit, a.reserve)
    p = finalize(p, taken, dict(x.split("=", 1) for x in a.due))
    txt = json.dumps(p, indent=2)
    print(txt)
    if a.out:
        open(a.out, "w").write(txt)
