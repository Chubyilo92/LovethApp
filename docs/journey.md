# Loveth: the whole journey, Day 1 to ongoing

This is the source of truth for **what happens when**. The spec (`mvp-spec.md`) holds the detailed rules; the screens are in `design/translator/`. If they disagree, this file wins until the others are fixed.

## The model in one line

**Getting through a disagreement is free, twice a month. Not having it again is Loveth Pro.**

| | Loveth Free | Loveth Pro (14 days free, then £49.99 a year, one plan for the couple) |
|---|---|---|
| Getting through a disagreement (record → what you meant → what they heard → send) | 2 a month | Unlimited (within the caps) |
| Partner reads and replies from a link | Yes | Yes |
| One thing each (blind pick, reveal) | You can pick, but it isn't sent | Yes |
| The 10-second nightly check | No | Yes |
| Fight loop (why it keeps happening) | Shown as found, locked | Yes |
| Days-without counter, early warning, weekly note, "you've stopped the same fight" | No | Yes |

Everyone goes through the whole process **before** seeing the price: they make something real (a translation, a pick), then they're told which part is free and what it costs to keep growing.

## Day 1: two front doors, one finish line

```
Ad → App Store → open Loveth (no sign-in)
│
1  WELCOME   "Stop having the same fight"
│     [Help me with a fight]                [We want to grow together]
│              │                                       │
2  NAMES       Your name, partner's name (both routes)  │
│              │                                       │
│  FIGHT ROUTE                               GROW ROUTE
3  "Tell me about the last one" 60s          3g "What would you like to work on together?"
4  Translating                                  the 8 topics, up to 3 → "Which matters most?"
5  What you meant / what he heard               │
5b "What was this fight really about?"           │
│  one of the 8 topics                          │
│              └──────────────┬────────────────┘
5c "What's the real sticking point?"  the old 1D.3 answers + Something else
│   (Not sure? → the 6 scenario questions)
6  THE PICK   "If Mark changed one thing, what would help most?"
│             Best fit = the action for her sticking point · Also fits ×2 (same topic / her
│             other topics) · More options (the full table) · Write my own
│             All from the daily action table. No AI decides the problem.
7  HOLD TO COMMIT   "I want us to stop having the same fight more than I want to win it"
8  PAYWALL    "Stop having the same fight"
│             "Getting through a disagreement is free, twice a month. Not having it again is Loveth Pro."
│             What Pro does with her pick · Today / Day 12 / Day 14 · £49.99 a year · 14 days free
│
├── Starts the trial ────────────────────────┐
│   9  Sign in with Apple or Google            │
│   10 SEND: one text to Mark                   │
│      (her translation, if fight route)        │
│      + "I picked one thing I'd love you to     │
│        work on. Pick one for me and we'll both │
│        see them at the same time." + link      │
│   → Home (waiting for Mark)                   │
│                                               │
└── Closes the paywall → GIFT (once) → declines
    → LOVETH FREE
      Fight route: "Your words for Mark are ready. Free." Sends the translation + link only (1 of 2 this month)
      Grow route: "Your pick is saved. Start your 14 days free to send it."
      Both: their pick is kept, never shown to Mark until they start the trial
```

## Mark's side (no app needed to start)

```
Opens the link (web)
│  sees her translation (if any) and "Sarah picked one thing for you"
│  [Pick one for Sarah to see yours]   [Say your side · 60s]   [I hear you]
│
├─ The same questionnaire about Sarah, on the web: topic → sticking point (or the 6 questions)
├─ Picks for Sarah ("If Sarah changed one thing…") from his answers
│
├─ REVEAL on both sides at once: "Mark picked for you" / "You picked for Mark"
│  "This is how each of you sees the fight, not who you are."
│  Each taps I'll do it, or asks once for a different pick (final, resets nothing)
│
└─ "Get the app for your 10-second nightly check. Free on Sarah's plan."
   Until Mark installs: Sarah checks Mark nightly; Sarah checks her own one thing herself.
   (The web can't send reliable nightly reminders, so the nightly check needs the app.)
```

Mark's reveal appears on the same link; Sarah can resend it with "Nudge Mark". If Mark hasn't picked after 24 hours, Sarah gets a nudge to resend. After 48 hours, she can set a temporary one thing for herself ("until Mark picks"). It's replaced automatically when he picks.

## Day 1 to Day 15 (trial)

| Day | What happens | What brings them back |
|---|---|---|
| 1 | Onboarding, pick, trial, send to Mark | — |
| 1–2 | Mark reads, picks, reveal, "I'll do it" ×2 | Push: "Mark picked one thing for you. Tap to see both." |
| from the first check after "I'll do it" | **Nightly check at 21:30** (10 seconds, each rates the other). A one thing is never checked before its owner accepts it | Push every night: "How did Mark do today? 10 seconds." |
| any | A fight → vent → translation (unlimited in the trial) | Their own need |
| 3 | First streak | Push: "3 nights in a row. Keep it going tonight." |
| 7 | Week 1 numbers (plain counts at launch; the AI-written note comes later) | Push: "Week 1: Mark kept his 6 of 7, you kept yours 7." |
| when 3 vents share a topic | **Found your fight loop**: the map, where it breaks. If it doesn't match their picks: "Want to switch your one things to this?" (one free switch in the first 14 days) | Push: "Found your fight loop 🔁" |
| 12 | **Results, not a new ask**: nights kept, translations, days without the fight, plus the honest reminder "Pro carries on Day 14 at £49.99 a year. Cancel before in Settings and you pay nothing." | Push: "Day 12: here's what's changed." |
| 14 | Store charges the yearly plan (or the trial ends if cancelled) | — |
| 15+ | Pro, ongoing (below) | Nightly check |

## Ongoing (Pro)

- **Every night:** the check.
- **Counter:** only nights checked in by everyone who checks count. A missed night pauses it, never adds to it.
- **After any fight:** vent, translate, and it's tagged against their picks.
- **Early warning:** two "bad day" or missed signals in 7 days → one warning to both, at most once a week.
- **Stopped:** 42 counted nights without the fight, with each one thing kept on at least 80% of them → "Congratulations, you and Mark have stopped having the same fight" → **pick the next one thing**. This is what renews a yearly plan.
- **Changing a one thing:** once every 14 days, using the same blind pick.

## Ongoing (Free)

- 2 disagreements a month, sending included. **One disagreement = the same topic within 24 hours**: re-recording, rewording and "I forgot to say…" don't use up another. The partner's web replies never count. Caps for everyone: 3 recordings and 3 rewordings per disagreement, 10 recordings a day (spec, section 3).
- **Home** shows disagreements left, the saved pick ("Start your 14 days free to send it"), and any fight loop found, locked.
- **The paywall reappears only when they reach for growth:**
  - the 3rd disagreement in a month;
  - tapping the saved pick;
  - the "found your fight loop" moment.
- **They can start the trial at any time,** as long as they haven't had one.

## Flaws found and how this journey fixes them

| # | Flaw in the previous design | Fix |
|---|---|---|
| 1 | Pro's value (the nightly check) only started on Day 12–13, so people paid on a promise | The pick happens on Day 1 and the nightly check runs from Day 1–2. By Day 14 they have about 12 nights of proof |
| 2 | Days 2–11 had no reason to open the app | The nightly push every evening, plus Day 3 and Day 7 moments |
| 3 | Everything depended on 3 fights being vented by Day 12 | The fight loop is now a later insight, not the entry point. The pick works from one vent, or from no fight at all |
| 4 | Couples who don't fight had no real way in | A second front door: "We want to grow together" |
| 5 | Mark was asked on Day 12, when the moment had passed | Mark gets one text on Day 1: the translation plus "pick one for me and we'll both see them". He only sees his pick by making hers |
| 6 | Free users could see growth features but never use them, and got nothing | Free is clearly the translator. Their pick is saved, and the paywall appears exactly when they reach for growth |
| 7 | The paywall sold "translate free for 14 days", which is the free part | The paywall sells the outcome: "Getting through a disagreement is free, twice a month. Not having it again is Loveth Pro." |
| 8 | The web nightly check was promised, but the web can't remind people reliably | The nightly check needs the app. Until Mark installs it, Sarah self-checks her own one thing |
| 9 | "Write my own" could be used to control a partner ("Don't see your friends") | Every custom pick runs through the safety check. Picks about seeing friends or family, phone checking, money control or location are blocked, with the support screen offered |
| 10 | Both partners might start their own trial separately | When a partner joins a couple that already has Pro, the app tells him he's covered and shows how to cancel his own trial in Settings. Apple doesn't let the app cancel it |
| 11 | No rule for the payer cancelling or the couple splitting up | The payer cancels → the partner is told 3 days before Pro ends. "Leave this couple" in You → each keeps only their own vents, picks and nights; the other is told "Mark has left" |
| 12 | The counter could reach "Congratulations" from silence | Only checked nights count (see Ongoing) |
| 13 | Day 12 mixed a big new ask with the billing reminder | Day 12 is now a results screen with the honest reminder. Nothing new is asked |
| 14 | Lock-screen pushes could reveal the topic | Pushes never name the topic (spec, section 1b) |
| 15 | Sarah could be rated on, or rate Mark on, a one thing he never agreed to | No auto-accept. A one thing is checked only after its owner taps "I'll do it". Either partner can pause the check privately |
| 16 | The paywall button said "Translate free for 14 days", contradicting "translation is free" | Button is "Start my 14 days free"; the paywall never sells translation |
| 17 | A Free user's Home said "Mark read your words" when nothing had been sent | HomeFree shows "Your words for Mark are ready · Free" until sent. The Free text to Mark never mentions the pick |
| 18 | Reason lines said "From your vents" for people who never vented (Mark on the web, anyone on the grow route) | A reason line only quotes words the person actually said |
| 19 | The check-in mockup showed the bad-day answer as the filled, default-looking button | Neither answer is pre-selected; buttons name what happened with GOOD DAY / BAD DAY under them |
| 20 | If Mark never joins, Sarah pays for a couples product used alone, and Day 12 would show empty couple stats | Day 12 says plainly "Mark hasn't joined yet" with "Send Mark his question again". "Link sent → partner picked" is one of the 4 numbers watched from day one |
| 21 | Hold to commit said "the fight about the house" on the grow route, where there was no fight | Pledge wording follows the route: the fight, or "next time this comes up" |
| 22 | Home counted "2 fights so far" after one vent, and the screen times ran out of order | Copy is driven by real counts ("1 fight so far · two more and I can show you the fight loop"); mockup times fixed |
| 23 | The loop map showed Sarah steps taken from Mark's private vents | Each person's steps come only from what they chose to send. Otherwise "Mark's side: not shared yet" |
| 24 | Mark's reason lines cited a loop and vents that didn't exist yet | Mark's options come from his own words, or "The other side of [topic]" if he skips |
| 25 | The paywall promised the early warning, which the lean plan had cut | The early warning ships at launch (a cron rule, no AI). Only the AI-written weekly note is deferred; Day 7 uses plain numbers |
| 26 | Paywall and gift risked App Store rejection: £0.96/week was more prominent than the billed price, no renewal terms, "cancel in two taps" | £49.99 a year is the main price. Standard renewal line under the button. The gift states it renews at £29.99 |
| 27 | No version of the paywall for people who can't get a trial, or who pick monthly | Eligibility checked in RevenueCat. No-trial paywall: "Start Pro · £49.99 a year", no timeline. Monthly: "Start monthly · £9.99" |
| 28 | The grow route borrowed fight words ("days without the fight", "stopped the same fight") | Grow areas count "nights you both kept it" and end with "You've made it a habit". Mark gets a grow version of his web page |
| 29 | If the payer cancelled, Mark could never keep Pro; if they split, the payer kept paying unknowingly | Mark is offered "Keep Pro going for you both". On leaving, the payer is told the plan is still active and how to cancel |
| 30 | Check-in notes and nudges skipped the safety check; the check-in had a guilt line; nightly rating could be used to pressure | SAFETY on every free text. Guilt line removed. Either partner can pause the check privately |
| 31 | A Free user's second translation still led into the pick and pledge | On Free, the main button is "Send to Mark"; "Stop having this fight" is the secondary link |
| 32 | Every recording counted against the free 2, so re-recording twice used up the month on one argument | One disagreement = the same topic within 24 hours. Re-recordings, rewordings and follow-ups inside it are free |
| 33 | The 24-hour window could be abused for unlimited AI use | Caps for everyone: 3 recordings and 3 rewordings per disagreement, 10 recordings a day. Cost logged per disagreement |
| 34 | **The whole pick assumed the problem.** The grow route went from a category ("Money") straight to actions chosen in advance, but money can mean how it's spent, earned or shared, or that one earns far more. The fight route did the same from a topic | The sticking-point step asks which money problem it actually is (spending, secrecy, different goals, who earns more, or Something else) before any action is suggested. See #35 |
| 35 | Letting the AI work out the problem and write the actions can't be checked or trusted, and fails in ways nobody sees | Back to the original questionnaire: topic → sticking point → the daily action table, by fixed rules in `domain/`. "Something else" and Write my own cover what the list misses. The AI only translates, checks safety and counts fight loops |

## Wording rules

- **Free:** "Getting through a disagreement is free, twice a month." "2 disagreements a month are free." Never "translations" for the allowance: it sounds metered. "Fight" stays in the brand line and "fight loop".
- **Pro:** "Not having it again is Loveth Pro." "Stop having the same fight."
- **Why first, confident, built for two, close to therapy without liability:** see spec section 1c. Never "is therapy", "replaces therapy", "keeps you out of therapy", "guaranteed", "clinically proven".
- **The disclaimer, wherever therapy is compared:** "Loveth uses ideas couples therapists teach, as a self-help tool. It isn't therapy or professional advice."
