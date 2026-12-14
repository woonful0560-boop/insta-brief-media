"""@lazyops.ai_ standing strategy: hooks, format mix, CTA, links, Buffer guard rails.

This file is STABLE across weeks. content.py is overwritten every week with new
post data; it imports CTA text from here so the keyword never drifts.
"""

# ---------------------------------------------------------------- audience/hooks
AUDIENCE = "US solo founders, freelancers and 1-person businesses who already pay for some SaaS"

# Brief the weekly run must follow when writing hooks (paste into the LLM step).
HOOK_BRIEF = """\
Write hooks for {audience}.
Every hook must name ONE concrete, checkable payoff:
  - time saved   ("Cut a 2-hour Monday report to 6 minutes")
  - money saved  ("Replace a $300/mo VA task with a $20 tool")
  - steps removed ("5 apps → 1 sheet. Same output.")
Pattern: <specific task> + <before → after number> or <exact workflow name>.
Max 12 words. No abstract takes ("AI will replace freelancers", "the future of work").
No invented personal results: phrase numbers as typical/estimated or as setup time,
and verify every tool fact (price, free tier, feature) with a web search this run.
""".format(audience=AUDIENCE)

BANNED_HOOK_THEMES = [
    "AI replaces freelancers/jobs",
    "future of work / AI revolution",
    "generic 'AI tools you need' lists without a task",
]

HOOK_FORMULAS = [
    "Cut <task> from <X min/hrs> to <Y min>.",
    "Stop paying <$X/mo> for <task>. This does it for <$Y>.",
    "<N> apps → 1 <sheet/flow>. Same output.",
    "The <name> workflow: <task> done before <time>.",
    "My <N>-tool stack for <task>. Save this.",
]

# ---------------------------------------------------------------- format mix
# Weekly mix: 2 reels (reach) + 2 save-first carousels (stack / flow blueprints).
FORMAT_MIX = {"reel": 2, "carousel": 2}

# Default slots, US Eastern. Weekly run converts to +09:00 for Buffer.
DEFAULT_SLOTS_ET = [
    ("reel_a", "Mon", "19:00"),
    ("carousel_a", "Tue", "08:30"),  # STACK carousel: tool stack + costs
    ("reel_b", "Wed", "19:00"),
    ("carousel_b", "Thu", "08:30"),  # FLOW carousel: step-by-step workflow
]
# Schedule order when Buffer slots are short (first = most important).
PRIORITY = ["reel_a", "carousel_a", "carousel_b", "reel_b"]

# ---------------------------------------------------------------- CTA
CTA_KEYWORD = "STACK"  # single comment keyword for every post
LEGACY_KEYWORDS = ["SYSTEM", "FLOW"]  # week-1 posts: still answer these by DM

CAPTION_CTA = (
    f"💬 Comment {CTA_KEYWORD} and I'll DM you the full cheat sheet "
    "(stack + workflows + prompts).\n"
    "🔗 Or grab it free from the link in bio."
)
SAVE_LINE = "📌 Save this for the day you build it."
ONSCREEN_CTA = [("Want the whole stack + prompts?", "cta"), (f"Comment {CTA_KEYWORD}. Free.", "cta")]
CAROUSEL_CTA_BODY = f"Comment {CTA_KEYWORD} → free cheat sheet\n📌 Save this · Send it to a solo founder"

# ---------------------------------------------------------------- links
SITE = "https://woonful0560-boop.github.io/insta-brief-media/lazyops/"
CHEATSHEET = SITE + "cheatsheet.html"

# Owner must fill these. Anything starting with "TODO" is treated as missing:
# the site then falls back to the plain official URL / hides the button.
LINKS = {
    "newsletter": "TODO_NEWSLETTER_URL",        # e.g. Beehiiv/ConvertKit signup page
    "template": "TODO_TEMPLATE_URL",            # e.g. Gumroad/Stan Store template (free or paid)
    "aff_zapier": "TODO_ZAPIER_AFFILIATE_URL",
    "aff_make": "TODO_MAKE_AFFILIATE_URL",
    "aff_n8n": "TODO_N8N_AFFILIATE_URL",
    "aff_scheduler": "TODO_SCHEDULER_AFFILIATE_URL",  # Buffer/Publer/Metricool
}
FALLBACK = {
    "aff_zapier": "https://zapier.com",
    "aff_make": "https://www.make.com",
    "aff_n8n": "https://n8n.io",
    "aff_scheduler": "https://buffer.com",
}


def link(key):
    """Return the configured URL, the official fallback, or None if unset."""
    v = LINKS.get(key, "")
    if v and not v.startswith("TODO"):
        return v
    return FALLBACK.get(key)


def missing_links():
    return [k for k, v in LINKS.items() if not v or v.startswith("TODO")]


# ---------------------------------------------------------------- Buffer guard rails
BUFFER_ORG = "6b102c822fc67e30bc031d2a"
BUFFER_CHANNEL = "6b195daa5ead0a865d6d7f27"
BUFFER_ORG_LIMIT = 10      # free plan: scheduled posts across ALL channels
RESERVE_FOR_OTHERS = 2     # always leave this many slots for the other accounts
