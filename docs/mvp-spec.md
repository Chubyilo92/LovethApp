# Loveth MVP: the post-fight translator

**Status:** source of truth for the first build (30 Nov 2026).
**Design:** `design/translator/` (one file per screen) and `screenshots/translator/`. The live canvas is "Loveth MVP – Post-fight translator" in Claude.
**Replaces:** in `docs/build-spec.md`, the old Resolve (A-R1 to A-R6), the solo route (SO-*), the daily action and nightly check, the 36–42 question onboarding and the old paywall. From the old spec, keep the **Build standard** (stack, tokens, motion, haptics, accessibility, definition of done) and the **invite link rules**.

## 1. What Loveth does

One job: **stop couples having the same fight.**

1. After any fight (or thinking back to the last one), one partner vents for up to 60 seconds, privately.
2. The AI turns the vent into what they actually meant, plus what the other person probably heard.
3. They can send the translation to their partner as an ordinary text. The link opens a web page where the partner reads it and can vent back. No app is needed. This is also the partner invite.
4. Every vent is tagged by topic. When the same topic comes up 3 times, Loveth names the **loop**.
5. **Pro** is one **area of growth**: the loop, one daily thing each that both agree, a 10-second nightly check where each person says whether the other kept to it, an early warning, and a days-without-it counter. It runs until the fight has stopped.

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

## 1c. Wording rules (liability)

- **Say:** Loveth is a self-help tool for everyday relationship habits. "Grow together", "work on the small things before they become big ones".
- **Never say or imply** that Loveth is therapy, replaces therapy or counselling, keeps couples out of therapy, treats anything, or guarantees results. No "clinically", no "therapist-approved" without real evidence.
- **Where it shows:** on the Grow together screen (one line), in the landing-page FAQ, in the App Store description and in the Terms: "Loveth is a self-help tool, not therapy or professional advice." Safety links stay as in section 6.

## 2. Screens (design file → what it does)

| # | File | Screen | Key rules |
|---|---|---|---|
| 1 | Main | Think of your last fight | Works on any day, not just after a fight. "Your partner sent you a link? Open it" goes to the partner flow. |
| 2 | About | Names + "When was your last fight?" | Today / This week / This month / Lost count. Saved; changes the vent prompt wording only. |
| 3 | Vent | 60-second vent | Voice by default, with a "Type instead" option. Hard stop at 60s. Prompt chips. "Only you hear this." |
| 4 | Translating | Progress screen | Real progress from the pipeline steps (section 5), not a fake timer. Voice deleted after transcription. |
| 5 | Translation | What you said → What you meant → What Mark probably heard | **Free, before any paywall.** Options: Send to Mark (goes to the paywall), Change the wording, Keep it just for me. |
| 6 | Pledge | Hold to commit | Press and hold for 1.5s with a haptic ramp. Shown once. |
| 7 | Paywall | Translate every fight free for 14 days | Pro yearly £49.99 with a 14-day free trial, pre-selected. "More plans" reveals monthly £9.99 with no trial. Timeline: Today, Day 12, Day 14. |
| 8 | Gift | One-time offer on closing the paywall | Shown once per user. £29.99 a year, still 14 days free. "No thanks, continue free" puts them on Loveth Free and lets them send this translation (it counts as 1 of 2). |
| — | (account) | Sign in with Apple or Google | Straight after purchase (old spec 6.1b). |
| 9 | Send | Share sheet pre-filled into Messages or WhatsApp | Text = the approved translation, a short line, and the partner link. |
| 10 | PartnerWeb | Partner's web page | Shows the translation. "Say your side · 60 seconds" (web recorder, same pipeline) or "Just reply 'I hear you'". "Get the app" for full access. |
| 12 | Home (trial) | Vent button, partner status, "Spotted so far" topic counts, locked "one thing each" card, trial days left | |
| 13 | Growth | Day 12: your fight loop is ready | Biggest loop and You keep / You get → "See why it keeps happening" (11) → pick. "Work on something else instead" → 13b. |
| 13b | GrowPick | Grow together | Any time in the trial, and on Day 12 when there's no loop. Choose an area, then the pick. |
| 11 | Loop | The loop map | Pro. The steps of the loop, colour-coded by person, plus where it breaks. |
| 14, 14b–d | Agreement, PickWaiting, PartnerPick, PickReveal | Pick one thing for your partner (blind), wait, partner picks, reveal | Pro. Each partner picks one daily thing **for the other**, at the same time, without seeing the other's pick (the old Loveth pick, kept so it feels equal: everyone has something). AI suggests 3 options per person from both vents, or "Write my own". Each person sees their own one thing only once both have picked. |
| 15 | AreaHome | Pro home | Days-without counter, progress to "stopped", both actions, the last 7 nights, loop status, vent button. |
| 16 | Checkin | Tonight's check (old nightly check style) | Pro. 21:30 by default, open until 04:00. "You asked Mark: '…'. Did Mark keep to it today?" Yes, Mark did (good day) / No, Mark didn't (bad day). "We argued today" box. Optional note. "Lock in night N". Each person checks the other. 10 seconds. |
| 17 | Warning | The loop might be starting | Pro. Sent to both. At most one a week. |
| 18 | Stopped | Congratulations, you've stopped the same fight | Pro. Sent to both. Leads to the next area of growth, which is the renewal engine. |

## 3. Rules that hold everything together

**Accounts.** No sign-in before payment. Anonymous account on first open (Supabase anonymous auth). Upgraded in place with Apple or Google sign-in after purchase.

**One plan per couple.** The payer's subscription unlocks Pro for both. The partner never sees a paywall.

**Partner link (keep the old invite rules).**
- One link per couple, valid for 30 days, one partner per link. You can't open your own link.
- The link opens the app if it's installed. If not, it opens the web page; installing from the web page carries the link through (deferred deep link) and joins the couple on first open.
- The partner can read the translation and vent back on the web without installing. Pro features need the app.

**Loops.** A topic becomes a loop when it has **3 vents** (from either person). Home shows the count before that: "One more vent about this and I can show you the loop behind it."

**Area of growth.**
- **Day 12 of the trial:** push notification plus the Growth screen. The options are the loops found, each with its count ("3 of your 5 fights").
- **Fewer than 3 vents on any topic:** show the topics they have vented about, plus a short standard list: chores and mess, money, time together and phones, family, feeling heard.
- **No pick by Day 14:** the top loop is chosen automatically. They can change it any time.
- Pro starts on Day 14 when the store converts the trial.

**Choosing what to work on: three ways in, one pick.** Screens 12, 13, 13b, 11, 14, 14b, 14c and 14d.

*The trial unlocks everything.* During the 14-day trial nothing is shown as locked. "Unlocks with Pro" only appears for Loveth Free users.

*The three ways in:*
1. **Grow together, any time in the trial (13b).** This is from Home: "Pick one thing each to work on together. No fight needed." It's for couples with no fights recorded, or who simply want to grow.
   - It asks "What do you two want to get better at?" and shows their vented topics first, then a fixed list: How we talk, Time together, Phones, Money, Family, Affection, The house, Plans and lateness.
   - The area chosen filters the suggestions on the pick screen.
2. **Day 12 with a fight loop (13).** "Your fight loop is ready" shows the biggest loop. The main button is "See why it keeps happening", which opens the loop map (11). The map's button, "Pick one thing each", leads to the pick. "Work on something else instead" goes to 13b.
3. **Day 12 with no fight loop yet:** the Day 12 push and screen open 13b instead, saying "No fight loop yet. What do you two want to get better at?"

*The pick: the old Loveth 1G.1, unchanged in spirit.*
- **The question:** "If [Partner] changed one thing, what would help most?"
- **The options:**
  - the top suggestion with a **Best fit** badge and a true reason line ("Breaks your fight loop at step 1", or "Fits: How we talk" on the Grow together route);
  - two more under **Also fits**;
  - then **More options** (the full list) and **Write my own**, with the old vague-wording nudge.
- **Every option is a fixed Do or Don't daily action** from the old daily action table (`docs/build-spec.md`), tagged DO or DON'T. Its nightly question comes from that table.
- **Where suggestions come from:** each person's suggestions come from **their own steps in the fight loop**, or from the chosen area on the Grow together route, so they never depend on that person having vented.
- **Off-loop picks** (More options or Write my own) are allowed. The area being worked on then follows the picks: the counter tracks "days without [the pick's topic] fight".

*Asking the partner:*
- After she locks in, screen 14b's main button is **"Send Mark his question"**, which opens the share sheet with a dedicated link. Her pick screen speaks in the future tense ("Next, Mark answers the same question about you").
- **Mark can answer from the link** (14c works as a web page), and can do his nightly check from the web too. No app is needed.
- **Reminders:** a nudge after 24 hours.
- **After 48 hours:** she may set a temporary one thing for herself ("until Mark picks"), which she checks herself. It's replaced automatically when he picks.

*The reveal (14d):*
- Both picks appear at the same moment, with the line "This is how each of you sees the fight, not who you are."
- Each person taps "I'll do it", or asks once for a different pick. The second pick is final. **A swap resets nothing.**
- **Deadline:** each person must respond within 48 hours. If they don't, their pick counts as accepted.
- **Start:** the nightly check starts that night.

*Changing it later:* once every 14 days, by request, using the same blind pick. It also comes up at Stopped.

**Nightly check (the old Loveth check, kept because it builds a daily habit).**
- **When:** opens at their chosen time (default 21:30) and stays open until 04:00, with a push: "How did Mark do today? 10 seconds."
- **Question:** each person answers about the other's action, using the table's question. Under every Don't question: "Didn't come up today? That's a good day." The buttons say "missed", not "not tapped", and the blame is deliberate.
- **Reveal:** each person sees the other's verdict on them the next morning, or once both have locked in.
- **Sunday:** no questions. A push with the AI's one-line weekly note ("6 of 7 nights each. The loop hasn't started once.").

**Days-without counter.** It only counts nights on which **both** people checked in. A night with a missed check pauses the counter; it never adds a day. No data never looks like progress. It resets when:
- a vent is tagged with this area's topic, or
- either person ticks "We argued today" and the argument was about this topic (one tap: "Was it about [short topic]?").

**Early warning.**
- **Signals:** a "No" night from either person; a missed check; a vent on a related topic.
- **Rule:** fire when 2 or more signals land within 7 days. At most one warning a week, sent to both.

**Stopped.**
- **Rule:** 42 counted nights (both checked in) since the last reset, and each person's action kept on at least 80% of them.
- **What happens:** both get the Congratulations screen and push, the area moves to "Watching" (counter still visible), and the next area is offered.

## 4. Notifications

| Trigger | Title | Body |
|---|---|---|
| Partner opened the link | He read what you meant 💬 | [Partner] read your message. |
| Partner vented back | [Partner] sent his side | Tap to read what he meant. |
| 3rd vent on one topic | Found your fight loop 🔁 | The same fight, 3 times. Tap to see why it keeps happening. |
| Day 12 of trial | Pick your area of growth | You've translated [n] fights. One keeps coming back. |
| Both picked | Your one thing is ready | [Partner] picked one thing for you. Tap to see it. |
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
7. **Pick suggestions:** the AGREE prompt on the loop map plus both partners' vents. It returns 3 suggestions **for each person**, phrased as daily requests from the other, each with `what`, `when` and `why` (which step of the loop it breaks).
8. **Weekly note:** every Sunday, the WEEKLY prompt on the week's nights plus the last 4 weeks. It returns a one-line note and suggests whether to keep or change the actions.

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

**Costs.** One vent is about 60s of transcription plus 2–3 short model calls. Log cost per vent from day one, and cap at 10 vents per person per day.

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
| vents | id, couple_id, author_id, created_at, transcript (encrypted), safety_flag, topic_id, status (draft/kept/sent), counts_to_free_limit |
| translations | vent_id, meant, heard, need, partner_feeling, edited_text, sent_at, read_at |
| topics | id, couple_id, name, vent_count, loop_unlocked_at |
| loops | topic_id, steps (json), break_point, updated_at |
| areas | id, couple_id, topic_id, state (active/watching/stopped), started_at, stopped_at, days_without_reset_at |
| picks | id, area_id, picked_by, picked_for, action_text, picked_at, revealed_at, accepted_at, swap_requested_at, is_temporary_self_pick, replaced_by |
| nights | area_id, date, checker_id, about_id, result (good/bad/missed), argued_today, argued_about_topic, note |
| warnings | area_id, sent_at, signals (json) |

## 8. Pricing and RevenueCat

**Model: Flo-style.** A paywall with a 14-day trial in onboarding, right after the first translation. Anyone who declines it (and the gift) lands in **Loveth Free**, not a dead end.

| | Loveth Free | Pro |
|---|---|---|
| Translations | **2 a month** (calendar month), sending included | Unlimited |
| Partner link, partner's web reply | Yes | Yes |
| Topic counts on Home | Yes | Yes |
| Loop map, one thing each (blind picks), nightly check, early warning, days-without counter, Stopped | Locked (shown as "Ready. Unlocks with Pro") | Yes |

**Where free users see the paywall again:**
- tapping Translate when both free translations are used ("You've used your 2 free translations this month");
- the "Found your fight loop" moment;
- tapping any locked Pro card.

The same paywall is used every time, with the 14-day trial still available to anyone who hasn't had one.

The partner's web vents never count towards anyone's free limit, so the partner link always works.


| Product | Price | Trial | Shown |
|---|---|---|---|
| loveth_pro_yearly | £49.99/year | 14 days | Default on the paywall |
| loveth_pro_monthly | £9.99/month | none | Behind "More plans" |
| loveth_pro_yearly_gift | £29.99/year | 14 days | Gift screen only, once |

- **Gift renewal:** Apple and Google can't easily combine a free trial with a discounted first year in one offer. The simplest honest setup is that the gift product stays £29.99 a year, and the Gift screen says "£29.99 a year" rather than "your first year".
- **Entitlement:** `pro` on the couple. RevenueCat webhooks update `subscriptions`; the app never decides this on its own.
- **Day 12:** reminder push plus the Growth screen. This doubles as the trial-ending reminder.

## 9. Analytics (PostHog)

**Funnel events:** app_open, about_done, vent_started, vent_done, translation_shown, send_tapped, paywall_shown, trial_started, gift_shown, gift_taken, free_started, free_limit_hit, link_sent, link_opened (web), partner_vented, partner_joined, loop_unlocked, growth_shown, area_picked, both_picked, night_locked, night_missed, warning_sent, stopped, trial_converted, cancelled.

**The 4 numbers that matter:**
- install → translation shown
- translation shown → trial started
- trial → paid
- link sent → partner vented
