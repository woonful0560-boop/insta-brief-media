"""Week content for @lazyops.ai_ (overwritten every week; past weeks are archived in lazyops/<YYYY-MM>-w<N>/).

Schema (render.py / docs.py read this):
  WEEK       "2026-12-w1"
  REELS      list of reels      (strategy.FORMAT_MIX: 2 per week from week 2)
  CAROUSELS  list of carousels  (strategy.FORMAT_MIX: 2 per week from week 2)
  YOUTUBE    plan dict
Each item: id, title, slot (strategy.DEFAULT_SLOTS_ET key), caption, hashtags, slot_est.
Reels: cuts [(text, kind)], kind hook|step|punch|cta|"" ; optional audio_fx (drop_s, [silent cut idx], [accent cut idx]).
Carousels: slides [{kicker, head, body, kind cover|text|diagram|cta, nodes? [(title, sub)] for diagram}].
Hooks/CTA: follow strategy.HOOK_BRIEF and use strategy.CAPTION_CTA / ONSCREEN_CTA / CAROUSEL_CTA_BODY.

Week 1 note: media was rendered + scheduled with SYSTEM/FLOW on screen. Captions below
were switched to the single STACK keyword; on-screen text is left as rendered.
"""
from strategy import CAPTION_CTA

WEEK = "2026-12-w1"

REELS = [
    {
        "id": "reel1_freelancer_cut",
        "title": "Reel 1 — The $40 Freelancer Replacement",
        "bpm": 80,
        "cuts": [
            ("I stopped hiring freelancers.", "hook"),
            ("$40 workflow. 4 minutes. Done.", "hook"),
            ("Not because I'm a genius.", ""),
            ("Because I'm lazy. And cheap.", ""),
            ("Task 1: Inbox triage.", "step"),
            ("AI sorts, tags, drafts replies.", ""),
            ("I just hit send.", ""),
            ("Task 2: The Monday report.", "step"),
            ("Raw sheet in. Summary out.", ""),
            ("Task 3: One video → 10 posts.", "step"),
            ("Clips, captions, queue. Automatic.", ""),
            ("That's a part-time hire. Gone.", "punch"),
            ("Want the exact workflow map?", "cta"),
            ("Comment SYSTEM. I'll send it.", "cta"),
        ],
        "voiceover": [
            "I stopped hiring freelancers for tasks a forty-dollar AI workflow finishes in four minutes.",
            "Not because I'm a genius. Because I'm lazy. And cheap.",
            "Task one: inbox triage. AI sorts it, tags it, drafts the replies. I just hit send.",
            "Task two: the Monday report. Raw spreadsheet goes in, a clean summary comes out.",
            "Task three: one long video becomes ten posts. Clips, captions, scheduled. Automatically.",
            "That's a part-time hire. Gone.",
            "Want the exact workflow map? Comment SYSTEM and I'll send it.",
        ],
        "caption": (
            "I'm not a genius. I'm lazy, so I built a system.\n\n"
            "3 tasks I used to pay freelancers for. A ~$40/mo AI workflow runs them now:\n"
            "1️⃣ Inbox triage + reply drafts\n"
            "2️⃣ The Monday report (raw sheet → summary)\n"
            "3️⃣ 1 long video → 10 posts, auto-queued\n\n"
            "Setup: one weekend. Ongoing work: clicking \"approve.\"\n\n"
            "📌 Save this for the weekend you finally build it.\n" + CAPTION_CTA
        ),
        "hashtags": "#aiautomation #solopreneur #nocodetools #workflowautomation #aitools #productivityhacks",
        "audio": {
            "mood": "Dry, confident minimal lo-fi; muted kick + rimshot, no vocals",
            "bpm": "80–90 BPM (bundled track: 80 BPM so every 1.5s cut lands on 2 beats; original, royalty-free)",
            "drop": "Beat drops at 0:03 right after the hook (cut 3, 'Not because I'm a genius'). Hard stop / silence on cut 12 'That's a part-time hire. Gone.' then beat returns for CTA.",
            "search_keywords": ["lofi minimal beat", "corporate lofi", "dark minimal hip hop instrumental", "study beat 90 bpm", "deadpan tiktok sound"],
        },
        "visual_prompt": (
            "Vertical 9:16, dark mode SaaS dashboard on a laptop screen in a dim home office at night, "
            "an email inbox auto-sorting into labeled folders with neon mint-green highlights, "
            "floating UI cards 'Drafted', 'Tagged', 'Queued', shallow depth of field, cinematic rim light, "
            "minimal, matte black and #3DF5A6 accent, no faces, no logos, ultra clean --ar 9:16 --style raw"
        ),
        "slot": "reel_a",
        "slot_est": "2026-12-14T19:00:00-05:00",
    },
    {
        "id": "reel2_spreadsheet_loop",
        "title": "Reel 2 — The 3-Step Morning Loop",
        "bpm": 80,
        "cuts": [
            ("Still copy-pasting between spreadsheets?", "hook"),
            ("Save this before your boss sees.", "hook"),
            ("The 3-step morning loop:", ""),
            ("Step 1: Capture.", "step"),
            ("Emails + forms → one sheet.", ""),
            ("Step 2: Think.", "step"),
            ("AI reads it. Flags what matters.", ""),
            ("Step 3: Ship.", "step"),
            ("Report drafts itself by 8 AM.", ""),
            ("You review. You send. Done.", ""),
            ("2 hours back. Every morning.", "punch"),
            ("Stack: Make or n8n + any LLM.", ""),
            ("Save it. Build it Sunday.", "cta"),
            ("Comment FLOW for the template.", "cta"),
        ],
        "voiceover": [
            "If you still copy-paste data between spreadsheets in 2026, save this before your boss sees it.",
            "Here's the three-step morning loop.",
            "Step one: capture. Emails and form entries land in one sheet. Automatically.",
            "Step two: think. An AI model reads every new row and flags what actually matters.",
            "Step three: ship. Your report drafts itself before 8 AM. You review it, you send it, you're done.",
            "That's two hours back. Every single morning.",
            "The stack: Make or n8n, plus any LLM. Save this, build it Sunday. Comment FLOW for the template.",
        ],
        "caption": (
            "Copy-pasting between spreadsheets isn't \"work.\" It's a hobby you didn't choose.\n\n"
            "The 3-step morning loop:\n"
            "1️⃣ CAPTURE: emails + form entries auto-land in one sheet\n"
            "2️⃣ THINK: an LLM reads new rows, flags what matters\n"
            "3️⃣ SHIP: the report drafts itself before 8 AM. You review + send.\n\n"
            "Glue: Make or n8n. Brain: any LLM you already pay for.\n\n"
            "📌 Save this and build it Sunday.\n" + CAPTION_CTA
        ),
        "hashtags": "#excelhacks #aiworkflow #automationtools #n8n #makecom #worksmarter #officehacks",
        "audio": {
            "mood": "Upbeat focus lo-fi, clean keys, light swing",
            "bpm": "80–95 BPM (bundled track: 80 BPM so every 1.5s cut lands on 2 beats; original, royalty-free)",
            "drop": "Low-pass filtered intro under the hook; full beat drops at 0:03 on 'The 3-step morning loop'. Accent hit on each 'Step' cut (0:04.5 / 0:07.5 / 0:10.5).",
            "search_keywords": ["productive morning lofi", "focus beat", "work from home lofi", "clean keys instrumental", "9 to 5 trend audio"],
        },
        "visual_prompt": (
            "Vertical 9:16 flat isometric infographic, dark charcoal background, three glowing nodes connected by "
            "animated lines: 'CAPTURE' (envelope + form icons), 'THINK' (chip icon), 'SHIP' (document with checkmark), "
            "mint-green #3DF5A6 and soft white, early-morning 7:58 AM clock in corner, minimalist, vector, no text clutter --ar 9:16"
        ),
        "slot": "reel_b",
        "slot_est": "2026-12-16T19:00:00-05:00",
    },
    {
        "id": "reel3_600_lesson",
        "title": "Reel 3 — The $600 AI Tool Graveyard",
        "bpm": 80,
        "cuts": [
            ("I wasted $600 on AI tools.", "hook"),
            ("So you don't have to.", "hook"),
            ("Canceled almost everything.", ""),
            ("Kept 3. They print time.", "punch"),
            ("#1: One solid AI model.", "step"),
            ("Writes, researches, drafts. Pick one.", ""),
            ("#2: An automation glue tool.", "step"),
            ("Make, Zapier, or n8n.", ""),
            ("It moves data. You don't.", ""),
            ("#3: A post scheduler.", "step"),
            ("Batch Sunday. Disappear all week.", ""),
            ("Everything else? Shiny demo energy.", "punch"),
            ("Full stack + prompts. Free.", "cta"),
            ("Comment SYSTEM. Link in bio.", "cta"),
        ],
        "voiceover": [
            "I wasted six hundred dollars on hyped AI tools so you don't have to.",
            "I canceled almost everything. I kept three. They're the only ones that actually print time.",
            "Number one: one solid AI model. It writes, researches, drafts. Pick one and stop shopping.",
            "Number two: an automation glue tool. Make, Zapier, or n8n. It moves data so you don't.",
            "Number three: a post scheduler. Batch on Sunday, disappear all week.",
            "Everything else? Shiny demo energy.",
            "Full stack and my prompts are free. Comment SYSTEM, or grab it from the link in bio.",
        ],
        "caption": (
            "My AI tool graveyard cost me $600. The survivors fit on one hand. Actually, three fingers.\n\n"
            "Kept:\n"
            "1️⃣ ONE solid AI model (stop subscribing to 5)\n"
            "2️⃣ ONE automation glue tool: Make, Zapier, or n8n\n"
            "3️⃣ ONE scheduler: batch Sunday, vanish all week\n\n"
            "Rule I use now: if it doesn't save 1 hour/week in the first 14 days, it's canceled.\n\n"
            + CAPTION_CTA
        ),
        "hashtags": "#aitools #saasreview #solofounder #productivitytools #aiproductivity #toolstack",
        "audio": {
            "mood": "Moody, slightly sarcastic boom-bap lo-fi, vinyl crackle",
            "bpm": "80–86 BPM (bundled track: 80 BPM so every 1.5s cut lands on 2 beats; original, royalty-free)",
            "drop": "Record-scratch / silence gap on cut 3 'Canceled almost everything' (0:03), beat drops on 'Kept 3' (0:04.5). Same stop-hit on 'Shiny demo energy' (0:16.5).",
            "search_keywords": ["sarcastic lofi", "boom bap lofi", "record scratch transition", "unimpressed sound", "chill hip hop vinyl"],
        },
        "visual_prompt": (
            "Vertical 9:16 dark moody flat-lay of a desk at night, a stack of canceled subscription receipts stamped "
            "'CANCELED' in red, three glowing app tiles kept aside in mint-green #3DF5A6, overhead shot, minimal, "
            "cinematic low-key lighting, no brand logos, no faces --ar 9:16 --style raw"
        ),
        "slot": "reel_c",
        "slot_est": "2026-12-17T19:00:00-05:00",
    },
]

CAROUSEL = {
    "id": "carousel1_lazy_stack",
    "title": "Carousel 1 — The Lazy Solo-Founder Stack",
    "slides": [
        {"kicker": "THE LAZY SOLO-FOUNDER STACK", "head": "1 person.\nThe output of a\n4-person agency.", "body": "The 30-minute blueprint. No code.", "kind": "cover"},
        {"kicker": "THE REAL PROBLEM", "head": "You're not slow.\nYour workflow\nis manual.", "body": "Every handoff between apps = you, copy-pasting.\nRemove the handoffs. Keep the judgment.", "kind": "text"},
        {"kicker": "THE BLUEPRINT", "head": "Input → AI Agent\n→ Auto-Publish", "body": "", "kind": "diagram"},
        {"kicker": "STEP 1 · INPUT · 10 MIN", "head": "One inbox\nfor every idea.", "body": "Form, notes app, email label →\none sheet or Notion database.\nIf it's not in the sheet, it doesn't exist.", "kind": "text"},
        {"kicker": "STEP 2 · AI AGENT · 10 MIN", "head": "New row?\nAI does the draft.", "body": "Make / n8n watches the sheet.\nOne saved prompt turns the idea into\nscript + caption + hashtags.\nWrites it back to the same row.", "kind": "text"},
        {"kicker": "STEP 3 · AUTO-PUBLISH · 10 MIN", "head": "You approve.\nThe scheduler ships.", "body": "Mark a row \"approved\" →\nit goes to your scheduler →\nposts at your best time slots.\nYour only job: say yes or no.", "kind": "text"},
        {"kicker": "TONIGHT", "head": "30 minutes once.\nHours back\nevery week.", "body": "Comment SYSTEM → free cheat sheet + prompt pack\n📌 Save this · Send it to your most overworked friend", "kind": "cta"},
    ],
    "caption": (
        "The Lazy Solo-Founder Stack 🧱\n\n"
        "How 1 person ships the output of a 4-person agency:\n"
        "→ INPUT: every idea lands in one sheet\n"
        "→ AI AGENT: new row = auto-drafted script, caption, hashtags\n"
        "→ AUTO-PUBLISH: you approve, the scheduler posts\n\n"
        "Setup: ~30 minutes. No code. Your job afterwards: yes / no.\n\n"
        "📌 Save this so you actually build it tonight.\n" + CAPTION_CTA
    ),
    "hashtags": "#solofounder #nocode #aiautomation #contentsystem #onepersonbusiness #buildinpublic",
    "visual_prompt": (
        "Minimal dark-mode infographic slide, 4:5, matte near-black #0B0D10 background, single mint-green #3DF5A6 accent, "
        "bold geometric sans-serif headline, thin 1px grid lines, three rounded-rectangle nodes connected by arrows "
        "labeled INPUT, AI AGENT, AUTO-PUBLISH, generous negative space, Swiss design, no stock photos --ar 4:5"
    ),
    "slot": "carousel_a",
    "slot_est": "2026-12-15T08:30:00-05:00",
}

CAROUSELS = [CAROUSEL]

YOUTUBE = {
    "titles": [
        "How I Built an Automated AI Content & Ops Pipeline (No Coding)",
        "This No-Code AI Pipeline Does a 4-Person Team's Work (Full Build)",
        "I Automated My Solo Business With AI. Here's the Exact Pipeline",
    ],
    "thumbs": ["ZERO CODE. FULL AUTO.", "1 PERSON = 4", "I FIRED MY WORKFLOW"],
    "thumb_prompt": (
        "YouTube thumbnail 16:9, dark background, a laptop showing a glowing node-based automation flowchart in mint green, "
        "right third left empty for big white bold text, high contrast, dramatic rim light, no faces, no logos"
    ),
    "opening": [
        ("0:00–0:05", "[Screen: the finished dashboard. Posts already scheduled for the whole week, report already in the inbox.]",
         "This is my entire week of content and ops. Scheduled. Drafted. Reported. And I didn't touch any of it this morning."),
        ("0:05–0:12", "[Cut: timelapse of rows turning green in the sheet, one by one.]",
         "Every row you see turning green is a task a person used to do. Now a pipeline does it while I make coffee."),
        ("0:12–0:20", "[Cut: face cam or B-roll of a desk, deadpan.]",
         "I'm not a developer. I don't write code. I'm just lazy enough to build a system so I never do the boring part twice."),
        ("0:20–0:30", "[On-screen: 3-node map INPUT → AI AGENT → AUTO-PUBLISH]",
         "In the next nine minutes I'll build this from scratch: the exact tools, the one prompt that does 80% of the work, and the mistakes that cost me money. Template's free, link's in the description."),
    ],
    "timeline": [
        ("0:00–0:30", "Hook: show the finished result first (see opening script)."),
        ("0:30–1:30", "Why manual workflows kill solo operators: count the handoffs in a normal day (on-screen tally)."),
        ("1:30–3:00", "Tool stack comparison: 1 AI model · 1 glue tool (Make vs Zapier vs n8n: ease vs cost vs self-hosting) · 1 scheduler. Simple 3-column table on screen."),
        ("3:00–4:30", "Build Step 1: INPUT. One sheet/database, form + email label feeding it. Live screen recording."),
        ("4:30–6:00", "Build Step 2: AI AGENT. Trigger on new row → LLM → write back. Show the master prompt on screen (pause-worthy)."),
        ("6:00–7:15", "Build Step 3: AUTO-PUBLISH. 'approved' column → scheduler queue → best time slots."),
        ("7:15–8:30", "What breaks + cost defense: rate limits, duplicate triggers, runaway API bills, and how to cap spend."),
        ("8:30–9:30", "Results recap (hours saved per week, cost per month) + CTA: free template, comment keyword, next video teaser."),
    ],
    "retention": [
        ("~2:00", "Pattern interrupt: 'Here's the tool I paid for and canceled after 3 days' (quick screen of the cancel page, blurred)."),
        ("~4:00", "Open loop pays off: reveal 'the one prompt that does 80% of the work'. Teased at 0:25."),
        ("~6:00", "Live failure: show a run that errored, then the 1-line fix. Viewers stay to see if it works."),
        ("~8:00", "Bonus tease: 'Stick around. The last 30 seconds is the free template and the one setting that cut my bill in half.'"),
    ],
    "description_cta": "Free cheat sheet (stack + workflows + prompts) → https://woonful0560-boop.github.io/insta-brief-media/lazyops/cheatsheet.html\nTools mentioned (some are affiliate links, they cost you nothing extra) → [links]",
    "slot_est": "2026-12-19T09:00:00-05:00",
}
