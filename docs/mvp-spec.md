# Loveth MVP: the post-fight translator

**Status:** detailed rules for the first build (1 Dec 2026). The order of events lives in `docs/journey.md`.
**Design:** `design/translator/` (one file per screen) and `screenshots/translator/`. The live canvas is "Loveth MVP – Post-fight translator" in Claude.
**Replaces:** in `docs/build-spec.md`, the old Resolve (A-R1 to A-R6), the solo route (SO-*), the daily action and nightly check, the 36–42 question onboarding and the old paywall. From the old spec, keep the **Build standard** (stack, tokens, motion, haptics, accessibility, definition of done) and the **invite link rules**.

## 1. What Loveth does

One job: **stop couples having the same fight.** The model in one line: **Getting through a disagreement is free, twice a month. Not having it again is Loveth Pro.** The order of events is in `docs/journey.md`, which wins if this file disagrees.

1. **Two front doors.** "Help me with a fight" (vent → translation) or "We want to grow together" (say what you'd like to be different, no fight needed).
2. **The translator (free).** One partner vents for up to 60 seconds, privately. The AI shows what they actually meant and what the other person probably heard. It can be sent as an ordinary text; the partner reads and replies on the web, with no app.
3. **Confirm the issue, then the pick (before the price).** Loveth writes back what it's really about, in their words, and they confirm it. Then: "If [Partner] changed one thing, what would help most?" Each partner picks one daily Do or Don't action **for the other**, blind. Both are revealed together, so it feels equal.
4. **The paywall comes after the pick.** Starting the trial sends the partner one text: the translation (fight route) plus "pick one for me and we'll see both at the same time".
5. **Pro** keeps it going: a 10-second nightly check where each rates the other, a counter of days without the fight, the fight loop once 3 vents share a topic, an early warning, and "you've stopped the same fight" after 42 counted nights.

## 1b. Naming fights (works for any topic)

- **Full form:** "the fight about ___". Examples: the fight about the house, the fight about his ex, the fight about coming home late, the fight about money. Used in headings, the counter and the Day 12 pick.
- **Short form:** the topic alone, capitalised ("The house", "His ex", "Coming home late"). Used in tags, Home, the Pro label and anywhere space is tight.
- **Generic word:** "fight loop" ("Your fight loop is ready", the Fight loops tab). Never jargon like "mess loop".
- **TOPIC prompt rules, checked in code:**
  - 1–4 words and 25 characters at most, lower case, in the couple's everyday words;
  - no blame or judgement ("coming home late", never "his selfishness");
  - no names of third parties ("his ex", never a name);
  - sensitive subjects get a neutral label (infidelity becomes "trust");
  - on failure, the app uses the fallback "this fight" and the prompt runs again.
- **The lock screen never shows the topic.** Pushes say "Your fight loop…" and the topic only appears inside the app.
- **Every screen that shows a topic is checked** against the stress-test board (`design/translator/TopicStress.dc.html`): "the house", "his ex" and "coming home late at night" must all fit without breaking the layout.

## 1c. Why, how, what, and how close to therapy we go

Every screen, ad and store listing starts from the why (Start With Why: why → how → what).

- **Why (what we believe):** Couples rarely drift apart over one big thing. They wear each other down with the same small fight. We believe that fight can stop, and the best time to stop it is while it's still small.
- **Mission:** help couples stop having the same fight.
- **How:** built for two. Say what you need, not what they did wrong. Each of you does one small thing for the other, and you notice it every day.
- **What:** the translator, the blind pick, the nightly check, the fight loop.

**1. Confidence.** Loveth speaks like it knows it can help.
- Say: "Loveth helps you get through tonight's fight, then helps you both stop having it again." "It works when you both do your one thing."
- Never: "guaranteed", "proven", or any success rate we haven't measured. Once beta data exists, real numbers ("9 in 10 beta couples kept their one thing for a week") are allowed, with the sample size.

**2. It works best with two.** Said on Main, the landing page (How it works and FAQ) and the paywall.
- Say: "Built for two." "One of you can get through a disagreement alone. Stopping the fight takes both of you." "Works best with two. One plan covers you both."
- Never shame a solo user. The solo path is honest: translations work alone; the rest needs the partner.

**3. As close to therapy as we can go without liability.**
- **Allowed** (true, and documented below):
  - "Uses the same ideas couples therapists teach: say what you need, not what they did wrong; notice each other's effort every day; fix small things before they grow."
  - "Most couples don't need therapy for the dishes. They need to stop having the same fight about them."
  - "For the everyday fights most couples never take to a therapist."
  - "Is this like couples therapy?" as an FAQ, answered with the line above plus the disclaimer.
  - "Already seeing someone? Loveth works alongside it." "If a fight feels bigger than everyday, a counsellor is the right next step."
  - Citing published research (Gottman Institute: 69% of conflicts are perpetual problems), without implying endorsement.
- **Evidence file for "the same ideas couples therapists teach"** (keep it in the repo; it's what makes the claim defensible):
  - the translation turns a complaint into a feeling and a need: the "gentle start-up" and "I feel… I need…" methods taught in couples therapy;
  - the nightly check is noticing and acknowledging effort: "turning towards" and appreciation;
  - the blind pick, one thing each, is mutual, specific behaviour change, rather than blaming one partner.
- **Never:**
  - that Loveth is therapy, treats anything, or replaces a therapist or counsellor;
  - "you won't need therapy" or "keeps you out of therapy";
  - "clinically proven";
  - "therapist-designed", "therapist-approved" or any endorsement, **unless a named, accredited couples therapist has actually reviewed it**. Getting one review (BACP or COSRT accredited) is the single change that unlocks "Reviewed by [name], couples therapist". Worth doing before launch.
- **The disclaimer** stays wherever the therapy comparison appears (GrowPick footer, landing FAQ, App Store description, Terms): "Loveth uses ideas couples therapists teach, as a self-help tool. It isn't therapy or professional advice." Safety links as in section 6.

## 2. Screens (design file → what it does)

| # | File | Screen | Key rules |
|---|---|---|---|
| 1 | Main | Stop having the same fight | Two buttons: "Help me with a fight", "We want to grow together". "Your partner sent you a link? Open it" joins the partner flow. |
| 2 | About | First, your names | Names only. |
| 3 | Vent | 60-second vent (fight route) | Voice by default, "Type instead". Hard stop at 60s. "Only you hear this." |
| 4 | Translating | Progress | Real pipeline steps (section 5). Audio deleted after transcription. |
| 5 | Translation | What you said → What you meant → What Mark probably heard | **Free.** "Nothing has been sent." Main button "Next: stop having this fight" → pick. "Change the wording". "Keep it just for me" → Home on Free (counts as 1 of 2). |
| 5b | Issue | Is this what it's really about? | One line in their words. "Yes, that's it" / "Not quite, let me say it better". Both routes, both partners. |
| 6 | GrowPick | What would you like to be different? (grow route) | 60-second recording, same as Vent with shape-only prompts. Then Translating, how to say it to Mark, Issue. No category grid. Self-help line (1c). |
| 6b, 6c | GrowIssue, GrowAgreement | Worked example: an income gap | Shows the options are built from her words, not from a category. |
| 7 | Agreement | The pick: "If Mark changed one thing, what would help most?" | Best fit + 2 Also fits + More options + Write my own. "Lock in my pick". "Nothing is sent to Mark yet." |
| 8 | Pledge | Hold to commit | 1.5s hold with haptic ramp. Wording uses the fight ("next time the fight about the house starts") or, on the grow route, "next time this comes up". |
| 9 | Paywall | Stop having the same fight | "Getting through a disagreement is free, twice a month. Not having it again is Loveth Pro." Pro yearly £49.99 a year (billed amount most prominent), 14 days free, pre-selected; "More plans" = monthly £9.99, no trial. Timeline Today / Day 12 / Day 14. Button "Start my 14 days free". **Never sells translation as the paid feature.** |
| 10 | Gift | One-time offer on closing the paywall | Once per user. £29.99 a year, still 14 days free. "No thanks, use Loveth Free" → HomeFree. |
| — | (account) | Sign in with Apple or Google | Straight after the trial starts. |
| 11 | Send | One text to Mark | **Trial:** her translation (if fight route) + "I also picked one thing I'd love you to work on. Pick one for me and we'll see both at the same time" + link. **Free:** the translation and link only; the pick is never mentioned. |
| 12 | Home | Home in the trial | "Your pick for Mark is in. Waiting for his." Vent button. Topic count. "Free trial: n days left · everything is unlocked". |
| 13 | PartnerWeb | Mark's web page | Her words, "Sarah picked one thing for you to work on", "Pick one for Sarah", "Say your side · 60s", "Reply 'I hear you'". On Free only the words and replies show. |
| 14 | PartnerPick | Mark picks for Sarah, on the web | Same question and options. No app needed. |
| 15 | PickReveal | Your one thing each | Both at once. "I'll do it" or ask once for a different pick (final, resets nothing). Explains the nightly check and that Mark needs the app for his. |
| 16 | PickWaiting | Sent to Mark | Status of both picks, "Nudge Mark". |
| 17 | HomeFree | Home on Loveth Free | "Your words for Mark are ready · Free" (if not yet sent). Saved pick card → paywall. "1 of 2 free disagreements left this month". |
| 18 | Checkin | Tonight's check | Pro. Only for one things their owner has accepted. 21:30 default, open until 04:00. "You asked Mark: '…'. Did Mark … today?" Good-day / bad-day buttons, neither pre-selected. "We argued today". Optional note. "Lock in night N". |
| 19 | AreaHome | Pro home | Counter, both one things with the last 7 nights, loop status, vent button. |
| 20 | Loop | Found your fight loop | Pro. 3 vents on one topic. Steps, where it breaks. "Switch our one things to break it" (one free switch in the first 14 days) or "Keep our current one things". |
| 21 | Growth | Day 12 results | Nights kept each, days without the fight, disagreements worked through. Honest reminder: "Your trial ends in 2 days… Cancel before then in Settings and you pay nothing." **Nothing new is asked.** |
| 22 | Warning | Your fight loop might be starting | Pro. Both. At most one a week. |
| 23 | Stopped | Congratulations | Pro. Both. Leads to "Pick your next one thing each". |
| — | Journey | The whole journey on one board | Mirrors `docs/journey.md`. |

## 3. Rules that hold everything together

**Accounts.** No sign-in before payment. Anonymous account on first open (Supabase anonymous auth), upgraded in place with Apple or Google after the trial starts.

**One plan per couple.** The payer's subscription unlocks Pro for both. The partner never sees a paywall. If the partner already started his own trial, the app tells him he's covered and shows how to cancel it in Settings (the app can't cancel it for him).

**Partner link (old invite rules).**
- One link per couple, valid for 30 days, one partner per link. You can't open your own link.
- Opens the app if installed; otherwise the web page. Installing from the web carries the link through (deferred deep link) and joins the couple on first open.
- On the web the partner can read, reply, vent back and **pick**. The nightly check needs the app, because the web can't send reliable nightly reminders.

**Nothing is assumed: hear it, confirm it, then suggest.** This is the rule for every route, every person and every pick in the app. Loveth never decides what a couple's problem is.

1. **Hear it, in their own words.** Every route starts with the person speaking (or typing) for up to 60 seconds. Fight route: "Tell me about the last one." Grow route: "What would you like to be different?" There is no grid of categories to pick from; prompts only ask about shape ("What happens now?", "How does it make you feel?", "What would better look like?"), never about content.
2. **Confirm it.** The AI writes the issue back as one line in their words: **"Is this what it's really about?"** ("Mark earns more, and I feel like I have to ask permission to spend.") Buttons: "Yes, that's it" or "Not quite, let me say it better" (re-record, or edit the line by hand). This confirmed line is **the issue**: it's what they work on, it heads AreaHome, and it's only ever shown to the person who said it. The short topic used for counting, fight loops and the lock-screen rule (section 1b) is derived from it.
3. **Suggest, for exactly that issue.** "If [Partner] changed one thing, what would help most?" Best fit + 2 Also fits, written by the AGREE prompt for this issue, then "More options" and "Write my own".
   - Each option is **one behaviour** the partner can do or avoid on any given day, phrased as a **Do** or **Don't**, 60 characters at most, with its own yes/no nightly question.
   - Each quotes the words it came from: **You said: "I have to ask permission to spend"**. The quoted part must come from the person's own transcript; the schema check rejects anything else.
   - If what they said is a circumstance, not a behaviour ("he earns more", "his mum lives with us"), the options target the behaviour around it ("Don't bring up who earns more when we disagree"), never the circumstance itself.
   - If the AI can't find a behaviour in what they said, it asks **one** question ("On a good day, what would Mark do differently?") instead of guessing.
   - Every option runs the vague-wording check (the old 1G.1 nudge) and the SAFETY check. Nothing that controls friends, family, phone, access to money or location is ever suggested or accepted.
   - The daily action table (`docs/build-spec.md`) is now a **library of good examples** for the prompt and the "More options" fallback, not the source of suggestions.
4. **The partner gets the same treatment.** Mark's page asks him to **say his side first** (60 seconds, on the web). His issue is confirmed with him, and his options for Sarah come from his own words. If he skips, his options mirror Sarah's confirmed issue from the other side, labelled "The other side of [short topic]", and are never built from Sarah's private recording.
- **Blind:** neither sees the other's pick until both have picked.

**Asking the partner.**
- Only after the trial starts. On Free the pick is saved, never sent.
- Nudge after 24 hours. After 48 hours she may set a temporary one thing for herself ("until Mark picks"), replaced automatically when he picks.

**The reveal.** Both at once: "This is how each of you sees the fight, not who you are." Each taps "I'll do it" or asks once for a different pick. **There is no auto-accept.** A web-only partner sees the reveal on the same link; the payer can resend it with "Nudge Mark". Until he taps "I'll do it", only the payer's own one thing (the one he picked for her, once she accepts) is checked, by her.

**Nightly check.**
- **Nobody is rated on something they haven't accepted.** A one thing is checked from the first check after its owner taps "I'll do it". Before that, only a temporary self-pick can be checked, by its owner.
- **Either partner can pause the check privately** (You → Pause nightly check). The other sees only "Checks paused", never why. The counter pauses too.
- 21:30 by default, open until 04:00. Push: "How did [Partner] do today? 10 seconds."
- Each person answers about the other. Until the partner installs the app, the payer checks the partner, and checks her own one thing herself.
- No guilt copy (never "missing a night tells Mark…").
- Under every Don't question: "Didn't come up today? That's a good day." Buttons say what happened ("No, he didn't" / "Yes, he did") with GOOD DAY / BAD DAY under them, so Do and Don't questions can't be misread.
- Each sees the other's verdict once both have locked in, or the next morning.
- Day 7 and every Sunday: a one-line weekly note.

**Counter.** Only nights checked in by everyone who checks count. A missed night pauses it, never adds to it. It resets when a vent is tagged with this topic, or "We argued today" is ticked and confirmed as about this topic.

**Fight loop.** A topic with **3 vents** (either person) becomes a fight loop: the map, where it breaks. **Privacy:** each person's steps in the map come only from what that person chose to send (approved translations). Unsent vents shape nothing the other partner can see; if Mark has sent nothing, his side reads "Mark's side: not shared yet". Home shows the count before that ("Two more fights about this and I can show you the fight loop behind it"). If the loop doesn't match their one things, offer one switch (free in the first 14 days; after that, the normal 14-day rule).

**Early warning.** Signals: a bad-day night, a missed check, a vent on a related topic. Fire on 2+ signals in 7 days, to both, at most once a week.

**Stopped.** 42 counted nights since the last reset, and each one thing kept on at least 80% of them. Both get Congratulations; the area moves to "Watching"; "Pick your next one thing each".

**Changing a one thing.** Once every 14 days, using the same blind pick.

**Cancelling and leaving.**
- The payer cancels → the partner is told 3 days before Pro ends and offered "Keep Pro going for you both" (the only time a partner sees a paywall). Otherwise both drop to Free; picks and history are kept, read-only.
- "Leave this couple" in You → each keeps only their own vents, picks and nights. The other is told "[Name] has left". The payer is told plainly that their plan is still active and shown how to cancel it in Settings. The link can be reissued.

**The grow route has no fight, so its words change.** The issue = her confirmed line. Counter = "nights you both kept it" (counted nights). Reset = "We argued today" confirmed as about this area. Stopped (same 42 nights + 80% rule) reads "You've made it a habit", never "stopped the same fight". No loop until 3 vents share a topic. Mark's web page has a grow version: "Sarah wants you two to get better at [area]. She picked one thing for you."

**What counts as one disagreement (the free allowance and the AI cost caps).** One rule, in `domain/`, used by the app, the web page and the Edge Functions alike.
- **A disagreement** is everything one person records about the same topic within **24 hours** of their first recording on it. It opens when that first recording produces a translation.
- **Free users get 2 disagreements a calendar month.** The 3rd opens the paywall instead of recording.
- **Doesn't use up another:**
  - re-recording within the window;
  - "Change the wording";
  - a second recording within 24 hours that the TOPIC step matches to the same topic ("I forgot to say…");
  - the partner's reply or his side from the link (never counts for anyone);
  - a recording stopped by SAFETY (no translation made).
- **Starts a new one:** a different topic, even the same day; or the same topic after 24 hours (the fight coming back).
- **Caps, for everyone, Free and Pro:**
  - **3 recordings per disagreement.** After the 3rd: "That's 3 goes at this one. Send the version you like best, or keep it just for you."
  - **3 rewordings per disagreement.** Each rewording reruns only the TRANSLATE step.
  - **10 recordings per person per day.**
- **Cost per disagreement at the caps:** about 6p of recordings plus 3p of rewordings (my estimate at list prices; checked against the logged cost in beta).
- **Timing edge:** the 24 hours run from the first recording, not the calendar day, and a disagreement opened on the 31st belongs to the month it opened in.

**Free users after the first time.** On Free, the Translation screen's main button is "Send to Mark" (free); "Stop having this fight" becomes the secondary link to the paywall. The pick and pledge only show again if they choose it.

**Safety on every free text.** SAFETY runs on vents, Write my own picks, check-in notes and any custom nudge, not just vents.

**Partner never joins.** The payer still gets unlimited translations and her own temporary one thing. Day 12 results say plainly that Mark hasn't joined yet, with "Send Mark his question again". We don't pretend there is couple progress.

## 4. Notifications

| Trigger | Title | Body |
|---|---|---|
| Partner opened the link | [Partner] read what you meant 💬 | Tap to see if he replied. |
| Partner vented back | [Partner] sent his side | Tap to read what he meant. |
| 3rd vent on one topic | Found your fight loop 🔁 | The same fight, 3 times. Tap to see why it keeps happening. |
| Partner picked | [Partner] picked one thing for you | Tap to see both at the same time. |
| Day 3 | 3 nights in a row | Keep it going tonight. |
| Day 12 of trial | Day 12: here's what's changed | Your trial ends in 2 days. See your nights; cancel any time in Settings. |
| Nightly check (21:30) | Loveth | How did [Partner] do today? 10 seconds. |
| Sunday | Your week | [AI weekly note, one line] |
| Early warning | Your fight loop might be starting | Tonight's a good night for your one thing each. |
| 7 / 21 days without | [n] days, no same fight 🎉 | Your longest stretch yet. |
| Stopped | Congratulations 🎉 | You and [Partner] have stopped having the same fight. |

The topic is never named on the lock screen (section 1b). With **Private notifications** on in You, every push reads "You have something new in Loveth."

## 5. The AI component

All AI runs on the server (Supabase Edge Functions). No API keys in the app.

**Pipeline for one vent:**
1. **Record:** the app records up to 60s (expo-audio). The web uses MediaRecorder. Upload to private storage.
2. **Transcribe:** hosted speech-to-text. Test Deepgram and OpenAI's transcription API on UK accents and pick on accuracy, then price. Delete the audio as soon as the transcript is saved.
3. **Safety check:** the SAFETY prompt on a small fast model (Claude Haiku). If flagged, stop: no translation, no sending. Show the support screen (section 6). This runs on every vent, including the partner's web vents.
4. **Translate:** the TRANSLATE prompt on Claude Sonnet. Returns JSON: `meant`, `heard`, `topic`, `need`, `partner_feeling`.
5. **Tag and count:** match `topic` to the couple's existing topics (the TOPIC prompt with their topic list, so "dishes" and "kitchen mess" become one topic). Update counts; check the loop threshold.
6. **Loop map:** when a topic reaches 3 vents, the LOOP prompt over all vents on that topic from both people. It returns 4–5 steps, who each belongs to, and where it breaks. Re-run on each new vent on that topic.
7. **Issue line:** the ISSUE prompt writes the one-line "what it's really about" in the speaker's words, plus a short topic. The person confirms or corrects it.
8. **Pick suggestions:** the AGREE prompt writes 3 Do/Don't options for the confirmed issue (section 3 rules), each with its nightly question and the exact words it came from. The daily action table is given as examples. Output schema: `{kind, text (max 60), nightly_question, source_quote}`; `source_quote` must appear in the transcript, or the option is dropped. If fewer than 2 survive, ask the one clarifying question.
9. **Weekly note (after launch):** every Sunday, the WEEKLY prompt on the week's nights plus the last 4 weeks. It returns a one-line note and suggests whether to keep or change the actions.

**Prompt rules (written into every prompt):**
- Speak to the user in plain, warm UK English. No therapy words: "validate", "boundaries", "attachment", "trauma", "toxic", "narcissist".
- **Never take sides and never diagnose.** Describe needs and feelings, not character.
- **"Meant"** is written in the sender's first person, sendable as-is, under 30 words, with no blame words ("never", "always", "you make me").
- **"Heard"** is a short guess at how the partner took it. Always hedged: "probably", "may have".
- No claims about patterns until a loop exists ("If he goes quiet after that, this is why", not "That's usually when he goes quiet").
- Output is strict JSON matching a schema. Retry once on bad JSON, then show "Couldn't translate that one. Try again?"

**Quality bar before launch.**
- Write a test set of 50 realistic vents: mixed topics, both sides, some very angry, some vague, some sarcastic, and 10 that must trip SAFETY.
- Every prompt change is run against it. A person (you) signs off: every "meant" sendable as-is, every safety case caught.

**Costs.** One recording is about 60s of transcription plus 2–3 short model calls: about 1.5–2p. Log cost per recording and per disagreement from day one. Caps: 3 recordings and 3 rewordings per disagreement, 10 recordings per person per day (section 3).

## 6. Safety

**SAFETY flags:** threats, physical harm, fear of the partner, coercive control (money, phone or friends being controlled), sexual pressure, and self-harm or suicide.

**When flagged:**
- Show the support screen: "This sounds serious, and an app isn't the right tool. These people are. Free and confidential."
- **Links:** National Domestic Abuse Helpline 0808 2000 247, Samaritans 116 123, a Quick exit button, and "I picked the wrong words" (re-vent).
- **Verify both numbers before launch.** Nothing from a flagged vent is ever sent or stored as a translation.

**Privacy:**
- Audio is deleted after transcription.
- Transcripts are stored encrypted and are visible only to their author. The partner only ever sees approved translations.
- "Delete everything" in You.

## 7. Data model (Supabase Postgres)

| Table | Fields |
|---|---|
| users | id, name, photo, couple_id, role (initiator/partner), auth_provider, private_notifications, checkin_time |
| couples | id, initiator_id, partner_id, invite_code, invite_status (sent/opened/joined/expired) + dates, created_at |
| subscriptions | couple_id, payer_id, product (yearly/monthly/gift), state (trial/active/lapsed/cancelled), trial_end, renews_at. Updated only from RevenueCat webhooks |
| disagreements | id, couple_id, author_id, topic_id, opened_at, window_ends_at (opened_at + 24h), month (of opened_at), recordings_used, rewordings_used, counts_to_free_limit |
| vents | id, couple_id, author_id, disagreement_id, created_at, transcript (encrypted), safety_flag, topic_id, status (draft/kept/sent), cost_pence |
| translations | vent_id, meant, heard, need, partner_feeling, edited_text, sent_at, read_at |
| topics | id, couple_id, name, vent_count, loop_unlocked_at |
| loops | topic_id, steps (json), break_point, updated_at |
| areas | id, couple_id, topic_id, issue_text (confirmed line, visible to its author only), source (fight/grow), state (active/watching/stopped), started_at, stopped_at, days_without_reset_at, free_switch_used |
| picks | id, area_id, picked_by, picked_for, text, kind (do/dont), nightly_question, source_quote, origin (ai/library/own), safety_flag, picked_at, sent_at, revealed_at, accepted_at, swap_requested_at, is_temporary_self_pick, replaced_by |
| nights | area_id, date, checker_id, about_id, result (good/bad/missed), argued_today, argued_about_topic, note |
| warnings | area_id, sent_at, signals (json) |

## 8. Pricing and RevenueCat

**Model:** Flo-style hard paywall in onboarding, **after the pick**, so the price arrives once they've made something real. Declining (and the gift) lands them in **Loveth Free**, never a dead end.

| | Loveth Free | Pro |
|---|---|---|
| Disagreements (record, translate, send) | **2 a calendar month**, sending included | Unlimited (within the caps) |
| Partner reads, replies and vents back on the web | Yes (never counts towards the limit) | Yes |
| The pick | Saved, not sent | Sent, revealed |
| Nightly check, counter, weekly note, fight loop, early warning, Stopped | No (fight loop shown as found, locked) | Yes |

**Trial eligibility.** Ask RevenueCat whether this person can still get the introductory offer before showing the paywall. If not, show the no-trial version: no Today/Day 12/Day 14 timeline, button "Start Pro · £49.99 a year". Choosing Monthly in "More plans" swaps the button to "Start monthly · £9.99" and hides the timeline.

**Store-required wording.** The billed amount (£49.99 a year) is the most prominent price; £0.96 a week is secondary. Under the button: "£0 today, then £49.99 a year. Renews yearly until you cancel in Settings, at least 24 hours before Day 14." Never "cancel in two taps". The gift says it renews at £29.99 a year.

**The paywall reappears only when a Free user reaches for growth:** the 3rd disagreement in a month, tapping the saved pick, or the "Found your fight loop" moment. Same paywall each time; the trial is available to anyone who hasn't had one.

| Product | Price | Trial | Shown |
|---|---|---|---|
| loveth_pro_yearly | £49.99/year | 14 days | Default on the paywall |
| loveth_pro_monthly | £9.99/month | none | Behind "More plans" |
| loveth_pro_yearly_gift | £29.99/year | 14 days | Gift screen only, once |

- **Gift renewal:** Apple and Google can't easily combine a free trial with a discounted first year in one offer. The simplest honest setup is that the gift product stays £29.99 a year, and the Gift screen says "£29.99 a year" rather than "your first year".
- **Entitlement:** `pro` on the couple. RevenueCat webhooks update `subscriptions`; the app never decides this on its own.
- **Day 12:** results screen plus push. It is the honest trial-ending reminder and asks for nothing new.

## 9. Analytics (PostHog)

**Funnel events:** app_open, about_done, vent_started, vent_done, translation_shown, send_tapped, paywall_shown, trial_started, gift_shown, gift_taken, free_started, free_limit_hit, link_sent, link_opened (web), partner_vented, partner_joined, grow_door_chosen, pick_locked, pick_sent, partner_picked, revealed, accepted, loop_unlocked, results_shown, night_locked, night_missed, warning_sent, stopped, trial_converted, cancelled.

**The 4 numbers that matter:**
- install → translation shown
- translation shown → trial started
- trial → paid
- link sent → partner picked (if this is low, Pro is a solo product and won't renew)
