"""Week content for @lazyops.ai_ (overwritten every week; past weeks are archived in lazyops/<YYYY-MM>-w<N>/).

Schema: see strategy.py / render.py / docs.py. Tool facts verified on 2026-12-25:
  Gmail search operators: subject:, OR, has:attachment, after:YYYY/MM/DD; filters can label + archive (support.google.com/mail/answer/7190, /6579).
  n8n Cloud Starter = 20 EUR/mo billed annually, 2.5K executions/mo; free trial, no card (n8n.io/pricing). Community Edition = self-hosted.
  Google Sheets / Google Calendar: free with a Google account.
"""
from strategy import CAPTION_CTA, SAVE_LINE, ONSCREEN_CTA, CAROUSEL_CTA_BODY

WEEK = "2026-12-w4"

REELS = [
    {
        "id": "reel_a_receipts_search",
        "title": "Reel A — Every Receipt in One Gmail Search",
        "bpm": 80,
        "cuts": [
            ("Every 2026 receipt. One search.", "hook"),
            ("No app. Just Gmail.", "hook"),
            ("I'm not a genius. I'm lazy.", ""),
            ("So search does the digging.", ""),
            ("Step 1: Type this search.", "step"),
            ("subject:(receipt OR invoice) after:2026/01/01", ""),
            ("Add has:attachment for PDFs.", ""),
            ("Step 2: Click Create filter.", "step"),
            ("Label new ones: Receipts 2027.", ""),
            ("Step 3: Archive them too.", "step"),
            ("Inbox stays clean all year.", ""),
            ("Next tax season: open one label.", "punch"),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "Every receipt from this year, in one Gmail search. No extra app.",
            "I'm not a genius. I'm lazy. So search does the digging.",
            "Step one: search subject receipt or invoice, after January first. Add has attachment if you only want PDFs.",
            "Step two: click create filter, and label new ones Receipts 2027.",
            "Step three: archive them too, so your inbox stays clean all year.",
            "Next tax season, you open one label.",
            "Want the whole stack and the prompts? Comment STACK. It's free.",
        ],
        "caption": (
            "Every 2026 receipt in one Gmail search. No extra app.\n\n"
            "1️⃣ Search: subject:(receipt OR invoice) after:2026/01/01 (add has:attachment for PDFs only)\n"
            "2️⃣ Create filter → apply label \"Receipts 2027\" to new ones\n"
            "3️⃣ Tick archive so they skip your inbox\n\n"
            "Setup: ~5 minutes. Next tax season you open one label instead of 12 months of email.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#gmailtips #taxseason #receipts #bookkeepingtips #solopreneurlife #emailhacks",
        "audio": {
            "mood": "Dry minimal lo-fi, soft keyboard clicks",
            "bpm": "80 BPM (bundled original track)",
            "drop": "Beat drops at 0:03 after the 2 hook cuts; accents on each Step cut; short stop on 'Next tax season: open one label.'",
            "search_keywords": ["minimal lofi beat", "keyboard typing lofi", "calm study beat", "deadpan corporate lofi"],
        },
        "visual_prompt": "Vertical 9:16 dark-mode email client, a search bar typing a query, results collapsing into one mint-green 'Receipts' label, matte black UI, no logos, no faces --ar 9:16",
        "slot": "reel_a",
        "slot_est": "2026-12-28T19:00:00-05:00",
    },
    {
        "id": "reel_b_offer_page_words",
        "title": "Reel B — Offer Page From Client Words",
        "bpm": 80,
        "cuts": [
            ("Offer page: ~3 hrs → ~45 min.", "hook"),
            ("Your clients already wrote it.", "hook"),
            ("Step 1: Gather 5 call transcripts.", "step"),
            ("Or 5 client emails. Same thing.", ""),
            ("Step 2: Ask AI for patterns.", "step"),
            ("Repeated pains. In their words.", ""),
            ("Exact phrases, not summaries.", ""),
            ("Step 3: Map phrases to sections.", "step"),
            ("Headline. Problem. Outcome. FAQ.", ""),
            ("Before: blank page, three hours.", ""),
            ("After: editing their words.", "punch"),
            ("Typical times. Yours will vary.", ""),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "Writing an offer page usually takes about three hours. This gets it closer to forty-five minutes.",
            "Your clients already wrote most of it.",
            "Step one: gather five call transcripts, or five client emails.",
            "Step two: ask your AI for repeated pains, quoted in their exact words. Not summaries.",
            "Step three: map those phrases to headline, problem, outcome and FAQ.",
            "Before: a blank page. After: you edit their words.",
            "Want the prompt? Comment STACK. It's free.",
        ],
        "caption": (
            "Offer page copy: ~3 hours → ~45 minutes (typical, not a promise).\n\n"
            "1️⃣ Collect 5 call transcripts or client emails (remove private details first)\n"
            "2️⃣ Prompt: \"List the pains that repeat across these. Quote exact phrases. No summaries.\"\n"
            "3️⃣ Drop the phrases into headline → problem → outcome → FAQ\n\n"
            "New-year offer, written in your clients' words, not yours.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#copywritingtips #offerpage #aiprompts #freelancecoach #onepersonbusiness #landingpage",
        "audio": {
            "mood": "Calm boom-bap lo-fi, vinyl crackle",
            "bpm": "80 BPM (bundled original track)",
            "drop": "Beat drops at 0:03; accents on Step cuts; stop-hit on 'After: editing their words.'",
            "search_keywords": ["chill boom bap lofi", "focus hip hop instrumental", "writing music lofi", "vinyl crackle beat"],
        },
        "visual_prompt": "Vertical 9:16 dark-mode doc editor, highlighted customer quotes sliding into a landing page wireframe, mint #3DF5A6 highlights, no faces, no logos --ar 9:16",
        "slot": "reel_b",
        "slot_est": "2026-12-30T19:00:00-05:00",
    },
]

CAROUSELS = [
    {
        "id": "carousel_a_subscription_audit",
        "title": "Carousel A — The 30-Minute Subscription Audit Stack",
        "slides": [
            {"kicker": "THE 30-MINUTE SUBSCRIPTION AUDIT", "head": "Cancel what\nyou forgot\nyou pay for.", "body": "4 free tools. Do it before the new year bills land.", "kind": "cover"},
            {"kicker": "THE PROBLEM", "head": "Small charges\nhide in 12 months\nof statements.", "body": "Nobody reads 12 statements line by line.\nSo let the tools read them.", "kind": "text"},
            {"kicker": "1 · BANK CSV · FREE", "head": "Replaces\nguessing.", "body": "Export 12 months of transactions as CSV\nfrom your bank or card dashboard.\nMost banks offer this.", "kind": "text"},
            {"kicker": "2 · GOOGLE SHEETS · FREE", "head": "Replaces a paid\ntracker app.", "body": "Paste the CSV. Sort by merchant.\nSame merchant every month = a subscription.", "kind": "text"},
            {"kicker": "3 · YOUR AI · FREE TIER OK", "head": "Replaces reading\nline by line.", "body": "\"List recurring charges: vendor, amount,\nfrequency, last date. Flag duplicates.\"\nDelete account numbers before you paste.", "kind": "text"},
            {"kicker": "4 · GOOGLE CALENDAR · FREE", "head": "Replaces surprise\nrenewals.", "body": "For every tool you keep: an event\n7 days before it renews.\nDecide then, not after the charge.", "kind": "text"},
            {"kicker": "TOTAL COST: $0", "head": "30 minutes once.\nNo surprise\ncharges after.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The 30-minute subscription audit 🧾\n\n"
            "→ Bank CSV: 12 months of transactions\n"
            "→ Google Sheets: sort by merchant, spot the repeats\n"
            "→ Your AI: \"list recurring charges, flag duplicates\" (strip account numbers first)\n"
            "→ Google Calendar: a reminder 7 days before each renewal you keep\n\n"
            "All free. Do it before the new year bills land.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#subscriptionaudit #saasstack #smallbusinessfinance #googlesheets #newyearreset #solofounders",
        "visual_prompt": "Minimal dark-mode infographic, 4:5, near-black #0B0D10, mint #3DF5A6 accent, four stacked tool cards with strike-through subscription rows --ar 4:5",
        "slot": "carousel_a",
        "slot_est": "2026-12-29T08:30:00-05:00",
    },
    {
        "id": "carousel_b_renewal_radar",
        "title": "Carousel B — The Renewal Radar Flow",
        "slides": [
            {"kicker": "THE RENEWAL RADAR", "head": "Renewal email →\ncalendar warning.\nAutomatically.", "body": "Build it once in n8n. Catch renewals before they charge.", "kind": "cover"},
            {"kicker": "THE BLUEPRINT", "head": "Trigger → AI step\n→ Output", "body": "", "kind": "diagram",
             "nodes": [("TRIGGER", "Gmail: new renewal email"), ("AI STEP", "pull vendor, amount, date"), ("OUTPUT", "sheet row + calendar event")]},
            {"kicker": "STEP 1 · TRIGGER", "head": "Watch for\nrenewal emails.", "body": "n8n Gmail trigger, filtered with a search:\nsubject:(renewal OR subscription)", "kind": "text"},
            {"kicker": "STEP 2 · AI STEP", "head": "Turn the email\ninto data.", "body": "\"Return JSON: vendor, amount, currency,\nrenewal_date. If unsure, return null.\"\nNull = you check it by hand.", "kind": "text"},
            {"kicker": "STEP 3 · OUTPUT", "head": "Log it.\nWarn yourself.", "body": "Google Sheets: append a row.\nGoogle Calendar: event 7 days before\nrenewal_date. Keep or cancel then.", "kind": "text"},
            {"kicker": "WHAT IT COSTS", "head": "n8n Starter:\n€20/mo (annual).", "body": "2.5K executions/mo. Free trial, no card.\nOr self-host the Community Edition.\nPlus your AI's API usage.", "kind": "text"},
            {"kicker": "BUILD IT THIS WEEK", "head": "~1 hour once.\nNo renewal\nsneaks past you.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The renewal radar: renewal email → a calendar warning 7 days before the charge.\n\n"
            "→ TRIGGER: n8n watches Gmail for subject:(renewal OR subscription)\n"
            "→ AI STEP: pull vendor, amount, renewal date as JSON (null if unsure)\n"
            "→ OUTPUT: a row in Google Sheets + a Google Calendar event\n\n"
            "n8n Starter is €20/mo billed annually (2.5K executions), with a free trial. AI API usage is separate.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#n8n #workflowautomation #nocodeautomation #aiworkflow #bootstrapped #saasspend",
        "visual_prompt": "Minimal dark-mode flow diagram, 4:5, three rounded nodes TRIGGER → AI STEP → OUTPUT, small calendar icon, mint #3DF5A6 accent --ar 4:5",
        "slot": "carousel_b",
        "slot_est": "2026-12-31T08:30:00-05:00",
    },
]

YOUTUBE = {
    "titles": [
        "The 30-Minute Subscription Audit for Solo Founders (Free Tools Only)",
        "Cancel the SaaS You Forgot About: A Live Audit + Renewal Alerts in n8n",
        "Stop Surprise Renewals: Sheets + AI + n8n, Built From Scratch",
    ],
    "thumbs": ["CANCEL THE QUIET ONES", "30-MIN SaaS AUDIT", "NO SURPRISE RENEWALS"],
    "thumb_prompt": "YouTube thumbnail 16:9, dark background, a spreadsheet with mint-green highlighted recurring rows and a calendar alert, right third empty for bold white text, no faces, no logos",
    "opening": [
        ("0:00–0:05", "[Screen: a sheet of 12 months of transactions, recurring rows lighting up.]", "This is a year of card charges. The green rows repeat every month. Some of them nobody remembers signing up for."),
        ("0:05–0:15", "[Cut: calendar showing renewal warnings.]", "In thirty minutes we find them, and then we build a flow that warns you a week before anything renews."),
        ("0:15–0:30", "[Deadpan to camera or B-roll.]", "I'm not a genius. I'm lazy. So the spreadsheet and the robot do the reading."),
    ],
    "timeline": [
        ("0:00–0:30", "Hook: show the highlighted sheet first."),
        ("0:30–2:00", "Export the CSV and strip account numbers."),
        ("2:00–4:00", "Sheets: sort by merchant, spot repeats, total per vendor."),
        ("4:00–5:30", "AI prompt: list recurring charges, flag duplicates (show the prompt on screen)."),
        ("5:30–8:00", "n8n renewal radar: Gmail trigger → AI JSON → Sheets + Calendar."),
        ("8:00–9:00", "Costs (n8n Starter €20/mo annual or self-host) + CTA: comment STACK / cheat sheet."),
    ],
    "retention": [
        ("~2:00", "Pattern interrupt: the duplicate charge reveal."),
        ("~5:00", "Live failure: AI returns a wrong date, then the 'return null if unsure' fix."),
        ("~7:30", "Show the calendar warning landing in real time."),
    ],
    "description_cta": "Free cheat sheet (stack + workflows + prompts) → https://woonful0560-boop.github.io/insta-brief-media/lazyops/cheatsheet.html",
    "slot_est": "2027-01-02T09:00:00-05:00",
}
