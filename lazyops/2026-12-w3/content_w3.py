"""Week content for @lazyops.ai_ (overwritten every week; past weeks are archived in lazyops/<YYYY-MM>-w<N>/).

Schema: see strategy.py / render.py / docs.py. Tool facts verified by web search on 2026-12-18:
  Zapier Free = 100 tasks/mo, 2-step Zaps only; Pro from $19.99/mo billed annually.
  Make Free = 1,000 credits/mo, 2 active scenarios, 15-min minimum interval.
  Tally Free = unlimited forms + submissions (fair use). Calendly Free = 1 event type, 1 calendar.
  Fathom Free = records + transcribes unlimited meetings for 1 person, with AI summaries.
  Stripe Billing settings: automatic reminders for unpaid invoices (before / on / after due date).
"""
from strategy import CAPTION_CTA, SAVE_LINE, ONSCREEN_CTA, CAROUSEL_CTA_BODY

WEEK = "2026-12-w3"

REELS = [
    {
        "id": "reel_a_invoice_reminders",
        "title": "Reel A — Invoice Follow-Ups on Autopilot",
        "bpm": 80,
        "cuts": [
            ("Still chasing unpaid invoices by hand?", "hook"),
            ("Your invoice tool does it free.", "hook"),
            ("I'm not a genius. I'm lazy.", ""),
            ("So the reminders send themselves.", ""),
            ("Step 1: Open Stripe billing settings.", "step"),
            ("Turn on unpaid-invoice reminders.", ""),
            ("Step 2: Pick the timing.", "step"),
            ("Before, on, or after due.", ""),
            ("Step 3: Brand the email.", "step"),
            ("Logo, tone, payment link.", ""),
            ("Your follow-up time: zero minutes.", "punch"),
            ("You just check who paid.", ""),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "Still chasing unpaid invoices by hand? Your invoicing tool can do it for you.",
            "I'm not a genius. I'm lazy. So the reminders send themselves.",
            "Step one: in Stripe, open billing settings and turn on reminders for unpaid invoices.",
            "Step two: pick the timing. Before, on, or after the due date.",
            "Step three: brand the email so it looks like you, with the payment link inside.",
            "Your follow-up time drops to zero. You just check who paid.",
            "Want the whole stack and the prompts? Comment STACK. It's free.",
        ],
        "caption": (
            "Invoice follow-ups: from manual emails to zero minutes.\n\n"
            "If you bill through Stripe, the reminders are already built in:\n"
            "1️⃣ Settings → Billing → turn on reminders for unpaid invoices\n"
            "2️⃣ Choose when they go out: before, on, or after the due date\n"
            "3️⃣ Brand the email + keep the payment link in it\n\n"
            "Setup: ~10 minutes, once. Other invoicing tools have a similar switch. Check yours.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#freelancetips #invoicing #getpaid #stripe #solobusiness #smallbusinesstips #automateit",
        "audio": {
            "mood": "Dry minimal lo-fi, muted kick, soft cash-register tick on the punch",
            "bpm": "80 BPM (bundled original track; every 1.5s cut lands on 2 beats)",
            "drop": "Beat drops at 0:03 after the 2 hook cuts; short silence on 'Your follow-up time: zero minutes.'",
            "search_keywords": ["minimal lofi beat", "deadpan corporate lofi", "cash register sound", "calm hip hop instrumental"],
        },
        "visual_prompt": (
            "Vertical 9:16 dark-mode billing dashboard on a laptop at night, a list of invoices with small mint-green "
            "'Reminder sent' badges appearing one by one, matte black and #3DF5A6 accent, no logos, no faces, clean --ar 9:16"
        ),
        "slot": "reel_a",
        "slot_est": "2026-12-21T19:00:00-05:00",
    },
    {
        "id": "reel_b_call_followup",
        "title": "Reel B — The 3-Step Call Follow-Up",
        "bpm": 80,
        "cuts": [
            ("Call follow-up email: ~20 min → ~3.", "hook"),
            ("Same email. Less typing.", "hook"),
            ("Step 1: Record the call.", "step"),
            ("Fathom's free plan transcribes it.", ""),
            ("Step 2: Paste the summary.", "step"),
            ("Into the AI you already use.", ""),
            ("Prompt: write a 5-line recap email.", ""),
            ("Step 3: Edit, then send.", "step"),
            ("Fix names. Check every number.", ""),
            ("Before: rewriting notes from memory.", ""),
            ("After: reviewing a draft.", "punch"),
            ("Sent before your next call.", ""),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "A call follow-up email usually takes about twenty minutes. This gets it to about three.",
            "Step one: record the call. Fathom's free plan records and transcribes it.",
            "Step two: paste the summary into the AI you already pay for, and ask for a five-line recap email.",
            "Step three: edit and send. Fix the names. Check every number.",
            "Before, you rewrite notes from memory. After, you review a draft. Sent before your next call.",
            "Want the prompt? Comment STACK. It's free.",
        ],
        "caption": (
            "Call follow-up email: ~20 minutes → ~3 (typical, not a promise).\n\n"
            "The 3-step version:\n"
            "1️⃣ Record: Fathom's free plan records + transcribes your calls\n"
            "2️⃣ Draft: paste the summary into your AI → \"5-line recap email: decisions, next steps, owners, dates\"\n"
            "3️⃣ Review: fix names, check numbers, send\n\n"
            "You stop rewriting notes from memory. You start editing a draft.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#clientcalls #aiprompts #followupemail #solofounder #consultinglife #aiproductivity",
        "audio": {
            "mood": "Calm boom-bap lo-fi, vinyl crackle",
            "bpm": "80 BPM (bundled original track)",
            "drop": "Beat drops at 0:03; accent hits on each Step cut; stop-hit on 'After: reviewing a draft.'",
            "search_keywords": ["chill boom bap lofi", "study beat 80 bpm", "typing sound lofi", "focus hip hop instrumental"],
        },
        "visual_prompt": (
            "Vertical 9:16 split screen at night: left a video-call transcript scrolling, right an email draft filling in, "
            "mint-green #3DF5A6 cursor highlights, matte black UI, no faces, no logos --ar 9:16"
        ),
        "slot": "reel_b",
        "slot_est": "2026-12-23T19:00:00-05:00",
    },
]

CAROUSELS = [
    {
        "id": "carousel_a_intake_stack",
        "title": "Carousel A — The $0 Client-Intake Stack",
        "slides": [
            {"kicker": "THE $0 CLIENT-INTAKE STACK", "head": "4 free tools.\nNo more\nback-and-forth.", "body": "What each one replaces. Verified free tiers.", "kind": "cover"},
            {"kicker": "THE PROBLEM", "head": "New client =\n6 emails before\nany real work.", "body": "Questions. Scheduling. Notes. Copy-paste into your tracker.\nEvery one of those is a tool's job.", "kind": "text"},
            {"kicker": "1 · TALLY · FREE", "head": "Replaces the\n\"quick questions\"\nemail.", "body": "Free plan: unlimited forms + submissions\n(fair use). One intake form, sent once.", "kind": "text"},
            {"kicker": "2 · CALENDLY · FREE", "head": "Replaces\n\"does Tuesday\nwork?\"", "body": "Free plan: 1 event type, 1 calendar.\nEnough for one discovery call link.", "kind": "text"},
            {"kicker": "3 · FATHOM · FREE", "head": "Replaces typing\nnotes during\nthe call.", "body": "Free plan: records + transcribes your\nmeetings, with AI summaries. You listen.", "kind": "text"},
            {"kicker": "4 · ZAPIER · FREE", "head": "Replaces copy-paste\ninto your tracker.", "body": "Free plan: 100 tasks/mo, 2-step Zaps.\nNew form answer → new row. Done.\nNeed more steps? Pro starts at $19.99/mo (annual).", "kind": "text"},
            {"kicker": "TOTAL TO START: $0", "head": "Set up once.\nEvery new client\nruns the same path.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The $0 client-intake stack 🧱\n\n"
            "→ Tally (free): intake form, unlimited forms + submissions\n"
            "→ Calendly (free): 1 event type for the discovery call\n"
            "→ Fathom (free): records + transcribes the call\n"
            "→ Zapier (free, 100 tasks/mo): form answer → tracker row\n\n"
            "Setup: one afternoon. Upgrade only when a free limit actually blocks you.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#freelancebusiness #clientonboarding #nocodetools #zapier #calendly #onepersonbusiness",
        "visual_prompt": "Minimal dark-mode infographic, 4:5, near-black #0B0D10, mint #3DF5A6 accent, four stacked tool cards, Swiss layout --ar 4:5",
        "slot": "carousel_a",
        "slot_est": "2026-12-22T08:30:00-05:00",
    },
    {
        "id": "carousel_b_lead_reply_flow",
        "title": "Carousel B — The Lead-Reply Flow",
        "slides": [
            {"kicker": "THE LEAD-REPLY FLOW", "head": "New lead →\ndrafted reply\nwaiting for you.", "body": "Build it once in Make. Save this for later.", "kind": "cover"},
            {"kicker": "THE BLUEPRINT", "head": "Trigger → AI step\n→ Output", "body": "", "kind": "diagram",
             "nodes": [("TRIGGER", "new Tally form answer"), ("AI STEP", "score fit + draft a reply"), ("OUTPUT", "Gmail draft + sheet row")]},
            {"kicker": "STEP 1 · TRIGGER", "head": "Watch your\nlead form.", "body": "Make scenario starts with Tally:\n\"watch new responses\".\nEvery answer flows in as data.", "kind": "text"},
            {"kicker": "STEP 2 · AI STEP", "head": "One prompt.\nTwo outputs.", "body": "\"Score this lead 1–5 for fit with my offer.\nThen draft a 4-line reply that asks\none clarifying question.\"", "kind": "text"},
            {"kicker": "STEP 3 · OUTPUT", "head": "Draft, not send.", "body": "Gmail: create a draft to the lead.\nGoogle Sheets: add a row with the score.\nYou review. You hit send.", "kind": "text"},
            {"kicker": "WHAT IT COSTS", "head": "Make free plan:\n1,000 credits/mo.", "body": "2 active scenarios, runs every 15 min.\nPlus your AI's API usage.\nPlenty for a small inbound flow.", "kind": "text"},
            {"kicker": "BUILD IT SUNDAY", "head": "~1 hour once.\nEvery lead gets\na fast reply.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The lead-reply flow: new lead → a drafted reply waiting in Gmail.\n\n"
            "→ TRIGGER: Make watches your Tally lead form\n"
            "→ AI STEP: one prompt scores fit 1–5 + drafts a 4-line reply\n"
            "→ OUTPUT: Gmail draft + a row in your sheet\n\n"
            "You still hit send. Make's free plan (1,000 credits/mo) covers a small inbound flow; AI API usage is separate.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#makecom #leadgeneration #aiautomation #workflowautomation #solofounder #salesautomation",
        "visual_prompt": "Minimal dark-mode flow diagram, 4:5, three rounded nodes TRIGGER → AI STEP → OUTPUT, mint #3DF5A6 accent --ar 4:5",
        "slot": "carousel_b",
        "slot_est": "2026-12-24T08:30:00-05:00",
    },
]

YOUTUBE = {
    "titles": [
        "The $0 Client-Intake System for Freelancers (Tally + Calendly + Fathom + Zapier)",
        "Stop Doing Client Admin by Hand: A Free No-Code Intake Setup",
        "From Lead to Booked Call With Zero Back-and-Forth (Free Tools Only)",
    ],
    "thumbs": ["$0 INTAKE SYSTEM", "NO MORE BACK-AND-FORTH", "4 FREE TOOLS"],
    "thumb_prompt": "YouTube thumbnail 16:9, dark background, four glowing tool cards in mint green connected by arrows, right third empty for bold white text, no faces, no logos",
    "opening": [
        ("0:00–0:05", "[Screen: a new form answer lands, a calendar link goes out, a tracker row appears.]", "This is a new client going from form to booked call. Nobody typed anything."),
        ("0:05–0:15", "[Cut: four tool names as plain text cards.]", "Four tools. All on free plans. Every limit checked, so you don't hit a wall on day three."),
        ("0:15–0:30", "[Deadpan to camera or B-roll.]", "I'm not a genius. I'm lazy. So let's build it once and never answer 'does Tuesday work' again."),
    ],
    "timeline": [
        ("0:00–0:30", "Hook: show the finished flow first."),
        ("0:30–2:00", "Count the manual steps in a normal client intake (on-screen tally)."),
        ("2:00–3:30", "Tally intake form: the 6 questions worth asking."),
        ("3:30–5:00", "Calendly free: one event type, buffer times, confirmation email."),
        ("5:00–6:30", "Fathom free: record, transcribe, pull the summary."),
        ("6:30–8:00", "Zapier free: form answer → tracker row (2-step Zap, 100 tasks/mo)."),
        ("8:00–9:00", "When to upgrade (only when a limit blocks you) + CTA: comment STACK / cheat sheet."),
    ],
    "retention": [
        ("~2:00", "Pattern interrupt: the 6-email intake thread, scrolled fast."),
        ("~4:30", "Show a booking failing because of a missing buffer, then the 1-setting fix."),
        ("~7:00", "Reveal the tracker filling itself while you talk."),
    ],
    "description_cta": "Free cheat sheet (stack + workflows + prompts) → https://woonful0560-boop.github.io/insta-brief-media/lazyops/cheatsheet.html",
    "slot_est": "2026-12-26T09:00:00-05:00",
}
