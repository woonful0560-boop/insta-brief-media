"""Week content for @lazyops.ai_ (overwritten every week; past weeks are archived in lazyops/<YYYY-MM>-w<N>/).

Schema: see strategy.py / render.py / docs.py. Tool facts verified on 2027-01-01:
  Gmail templates: Settings > See all settings > Advanced > Templates: Enable; Compose > More options > Templates > Save draft as template / Insert template; desktop only (support.google.com/mail/answer/14864208).
  Google Docs voice typing: Tools > Voice typing; Chrome, Edge, Safari; commands "period", "comma", "new paragraph" (English) (support.google.com/docs/answer/4492226).
  Zapier Free: 100 tasks/mo, two-step Zaps (1 trigger + 1 action), 15-min polling. Pro: $19.99/mo billed annually (750 tasks), $29.99 monthly (zapier.com/pricing).
  Google Calendar / Sheets / Tasks / Drive: free with a Google account.
"""
from strategy import CAPTION_CTA, SAVE_LINE, ONSCREEN_CTA, CAROUSEL_CTA_BODY

WEEK = "2027-01-w1"

REELS = [
    {
        "id": "reel_a_gmail_templates",
        "title": "Reel A — Stop Retyping the Same 5 Emails",
        "bpm": 80,
        "cuts": [
            ("Typing the same email again?", "hook"),
            ("Gmail already has templates.", "hook"),
            ("I'm not a genius. I'm lazy.", ""),
            ("So Gmail types for me.", ""),
            ("Step 1: Settings → Advanced.", "step"),
            ("Templates: Enable. Save changes.", ""),
            ("Step 2: Write it once.", "step"),
            ("More options → Templates → Save.", ""),
            ("Step 3: Insert, tweak, send.", "step"),
            ("Pricing. Onboarding. Follow-up. Done.", ""),
            ("Write it once. Send forever.", "punch"),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "Typing the same email again? Gmail already has templates.",
            "I'm not a genius. I'm lazy. So Gmail types for me.",
            "Step one: settings, see all settings, advanced. Enable templates and save changes.",
            "Step two: write the email once. More options, templates, save draft as template.",
            "Step three: next time, insert it, tweak one line, send.",
            "Pricing reply, onboarding, follow-up. Write it once, send it forever.",
            "Want my five starter templates? Comment STACK. It's free.",
        ],
        "caption": (
            "Stop retyping the same 5 emails. Gmail has templates built in.\n\n"
            "1️⃣ Settings → See all settings → Advanced → Templates: Enable → Save Changes\n"
            "2️⃣ Compose the email once → More options (⋮) → Templates → Save draft as template\n"
            "3️⃣ Next time: More options → Templates → Insert, tweak one line, send\n\n"
            "Start with: pricing reply, onboarding welcome, invoice nudge, meeting follow-up, \"not a fit\".\n"
            "Setup: ~10 minutes, desktop Gmail only.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#gmailtips #emailtemplates #productivityhacks #solopreneurlife #clientemails #workflowtips",
        "audio": {
            "mood": "Dry minimal lo-fi, soft keyboard clicks",
            "bpm": "80 BPM (bundled original track)",
            "drop": "Beat drops at 0:03 after the 2 hook cuts; accents on each Step cut; short stop on 'Write it once. Send forever.'",
            "search_keywords": ["minimal lofi beat", "keyboard typing lofi", "calm office beat", "deadpan lofi"],
        },
        "visual_prompt": "Vertical 9:16 dark-mode email compose window, a templates menu opening and a full email appearing in one click, mint #3DF5A6 accent, no logos, no faces --ar 9:16",
        "slot": "reel_a",
        "slot_est": "2027-01-04T19:00:00-05:00",
    },
    {
        "id": "reel_b_voice_first_draft",
        "title": "Reel B — Talk Your First Draft",
        "bpm": 80,
        "cuts": [
            ("First draft: ~1 hr → ~15 min.", "hook"),
            ("Stop typing. Start talking.", "hook"),
            ("Step 1: Open a Google Doc.", "step"),
            ("Tools → Voice typing. Click mic.", ""),
            ("Step 2: Talk like a call.", "step"),
            ("Say \"period\" and \"new paragraph\".", ""),
            ("Messy is fine. Keep going.", ""),
            ("Step 3: Paste into your AI.", "step"),
            ("\"Clean this up. Keep my words.\"", ""),
            ("Before: blank page, one hour.", ""),
            ("After: editing your own voice.", "punch"),
            ("Typical times. Yours will vary.", ""),
        ] + ONSCREEN_CTA,
        "voiceover": [
            "A first draft usually takes about an hour to type. Talking it cuts that to around fifteen minutes.",
            "Stop typing. Start talking.",
            "Step one: open a Google Doc, tools, voice typing, click the mic. Works in Chrome, Edge and Safari.",
            "Step two: talk like you're on a call. Say period and new paragraph. Messy is fine.",
            "Step three: paste it into your AI and ask it to clean it up but keep your words.",
            "Before: a blank page. After: you edit your own voice.",
            "Want the clean-up prompt? Comment STACK. It's free.",
        ],
        "caption": (
            "First draft: ~1 hour typing → ~15 minutes talking (typical, not a promise).\n\n"
            "1️⃣ Google Docs → Tools → Voice typing → click the mic (Chrome, Edge or Safari)\n"
            "2️⃣ Talk it out. Say \"period\", \"comma\", \"new paragraph\" (commands work in English)\n"
            "3️⃣ Paste into your AI: \"Fix grammar and structure. Keep my words and tone. Don't add ideas.\"\n\n"
            "Works for posts, proposals, SOPs, client updates. Free.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#googledocs #voicetyping #contentcreation #aiprompts #onepersonbusiness #writingtips",
        "audio": {
            "mood": "Calm boom-bap lo-fi, vinyl crackle",
            "bpm": "80 BPM (bundled original track)",
            "drop": "Beat drops at 0:03; accents on Step cuts; stop-hit on 'After: editing your own voice.'",
            "search_keywords": ["chill boom bap lofi", "focus hip hop instrumental", "writing music lofi", "vinyl crackle beat"],
        },
        "visual_prompt": "Vertical 9:16 dark-mode doc editor, a microphone icon pulsing mint, spoken words streaming onto the page then tidying into paragraphs, no faces, no logos --ar 9:16",
        "slot": "reel_b",
        "slot_est": "2027-01-06T19:00:00-05:00",
    },
]

CAROUSELS = [
    {
        "id": "carousel_a_weekly_review",
        "title": "Carousel A — The 20-Minute Weekly Review Stack",
        "slides": [
            {"kicker": "THE 20-MINUTE WEEKLY REVIEW", "head": "Plan the week\nbefore it\nplans you.", "body": "4 free tools. Every Sunday or Monday morning.", "kind": "cover"},
            {"kicker": "THE PROBLEM", "head": "Monday starts.\nYou react to\nthe inbox.", "body": "No review = the loudest task wins.\n20 minutes fixes the whole week.", "kind": "text"},
            {"kicker": "1 · GOOGLE CALENDAR · FREE", "head": "Replaces\n\"where did\nthe week go?\"", "body": "Scroll last week. Note what moved money\nand what was just busy.", "kind": "text"},
            {"kicker": "2 · GOOGLE SHEETS · FREE", "head": "Replaces a\npaid planner.", "body": "One row per week, 3 columns:\nDone · Stuck · Next.\n52 rows = your year in one tab.", "kind": "text"},
            {"kicker": "3 · YOUR AI · FREE TIER OK", "head": "Replaces\noverthinking.", "body": "\"Here's my Done/Stuck/Next. Pick the 3\ntasks that matter most this week\nand say why in one line each.\"", "kind": "text"},
            {"kicker": "4 · GOOGLE TASKS · FREE", "head": "Replaces sticky\nnotes.", "body": "Add the 3 picks with due dates.\nThey show up next to your calendar.", "kind": "text"},
            {"kicker": "TOTAL COST: $0", "head": "20 minutes.\n3 priorities.\nA calm week.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The 20-minute weekly review 🗓️\n\n"
            "→ Google Calendar: scroll last week, note what moved money vs what was busy\n"
            "→ Google Sheets: one row per week: Done · Stuck · Next\n"
            "→ Your AI: \"pick the 3 tasks that matter most and say why\"\n"
            "→ Google Tasks: the 3 picks, with due dates\n\n"
            "All free. First week of the year is the best time to start the habit.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#weeklyreview #weeklyplanning #solofounders #productivitysystem #newyearreset #googlesheets",
        "visual_prompt": "Minimal dark-mode infographic, 4:5, near-black #0B0D10, mint #3DF5A6 accent, four stacked tool cards and a 3-column Done/Stuck/Next grid --ar 4:5",
        "slot": "carousel_a",
        "slot_est": "2027-01-05T08:30:00-05:00",
    },
    {
        "id": "carousel_b_client_kickoff",
        "title": "Carousel B — The Client Kickoff Flow",
        "slides": [
            {"kicker": "THE CLIENT KICKOFF FLOW", "head": "Intake form →\nfolder + draft.\nAutomatically.", "body": "Build it once in Zapier. Every new client starts the same way.", "kind": "cover"},
            {"kicker": "THE BLUEPRINT", "head": "Trigger → AI step\n→ Output", "body": "", "kind": "diagram",
             "nodes": [("TRIGGER", "Google Forms: new response"), ("AI STEP", "draft a welcome email"), ("OUTPUT", "Drive folder + Gmail draft")]},
            {"kicker": "STEP 1 · TRIGGER", "head": "Client fills\nyour intake form.", "body": "Zapier Google Forms trigger:\nnew form response.\nName, email, project, deadline.", "kind": "text"},
            {"kicker": "STEP 2 · AI STEP", "head": "Draft the\nwelcome email.", "body": "\"Write a 5-line welcome using these answers.\nRepeat their goal in their words.\nNo promises about results.\"", "kind": "text"},
            {"kicker": "STEP 3 · OUTPUT", "head": "Folder ready.\nDraft waiting.", "body": "Google Drive: folder named client + date.\nGmail: create draft (not send).\nYou read it, then hit send.", "kind": "text"},
            {"kicker": "WHAT IT COSTS", "head": "Zapier Pro:\n$19.99/mo (annual).", "body": "750 tasks/mo, multi-step Zaps.\nFree plan = 100 tasks, 2 steps only.\nPlus your AI's API usage.", "kind": "text"},
            {"kicker": "BUILD IT THIS WEEK", "head": "~1 hour once.\nEvery client gets\nthe same good start.", "body": CAROUSEL_CTA_BODY, "kind": "cta"},
        ],
        "caption": (
            "The client kickoff flow: intake form → a Drive folder + a welcome email draft waiting in Gmail.\n\n"
            "→ TRIGGER: new Google Forms response (Zapier)\n"
            "→ AI STEP: draft a 5-line welcome from their answers\n"
            "→ OUTPUT: Google Drive folder + Gmail draft (you review before sending)\n\n"
            "Multi-step Zaps need Zapier Pro ($19.99/mo billed annually, 750 tasks). The free plan is 100 tasks/mo with 2-step Zaps. AI API usage is separate.\n\n"
            + SAVE_LINE + "\n" + CAPTION_CTA
        ),
        "hashtags": "#zapier #clientonboarding #workflowautomation #nocodeautomation #aiworkflow #freelancebusiness",
        "visual_prompt": "Minimal dark-mode flow diagram, 4:5, three rounded nodes TRIGGER → AI STEP → OUTPUT, small folder and envelope icons, mint #3DF5A6 accent --ar 4:5",
        "slot": "carousel_b",
        "slot_est": "2027-01-07T08:30:00-05:00",
    },
]

YOUTUBE = {
    "titles": [
        "The 20-Minute Weekly Review for Solo Founders (Free Tools Only)",
        "Stop Retyping Emails: Gmail Templates + Voice Drafts in 15 Minutes",
        "Automate Client Kickoff: Google Forms → AI → Drive + Gmail in Zapier",
    ],
    "thumbs": ["PLAN THE WEEK IN 20 MIN", "STOP RETYPING EMAILS", "CLIENT KICKOFF ON AUTOPILOT"],
    "thumb_prompt": "YouTube thumbnail 16:9, dark background, a weekly grid with three mint-green highlighted tasks, right third empty for bold white text, no faces, no logos",
    "opening": [
        ("0:00–0:05", "[Screen: a Done/Stuck/Next sheet, three rows lighting up.]", "This is a whole week, reviewed in twenty minutes. Three tasks light up. Those are the only ones that matter."),
        ("0:05–0:15", "[Cut: Google Tasks with three due dates next to a calendar.]", "Today we build the review, then we automate the part every new client makes you repeat."),
        ("0:15–0:30", "[Deadpan to camera or B-roll.]", "I'm not a genius. I'm lazy. So the system decides what's next."),
    ],
    "timeline": [
        ("0:00–0:30", "Hook: show the finished weekly sheet first."),
        ("0:30–2:30", "Calendar look-back: money vs busy."),
        ("2:30–4:00", "Sheets: Done / Stuck / Next template."),
        ("4:00–5:00", "AI prompt: pick 3 (prompt on screen) → Google Tasks."),
        ("5:00–8:00", "Zapier kickoff flow: Forms trigger → AI draft → Drive folder + Gmail draft."),
        ("8:00–9:00", "Costs (Zapier Free vs Pro $19.99/mo annual) + CTA: comment STACK / cheat sheet."),
    ],
    "retention": [
        ("~2:30", "Pattern interrupt: the 'busy vs money' reveal on last week's calendar."),
        ("~6:00", "Live failure: AI draft overpromises, then the 'no promises' prompt fix."),
        ("~7:30", "Submit the form live and show the folder + draft appearing."),
    ],
    "description_cta": "Free cheat sheet (stack + workflows + prompts) → https://woonful0560-boop.github.io/insta-brief-media/lazyops/cheatsheet.html",
    "slot_est": "2027-01-09T09:00:00-05:00",
}
