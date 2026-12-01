# Loveth build plan

The build follows `docs/mvp-spec.md`, with the design in `design/translator/` and `screenshots/translator/`. Loveth is built entirely with Claude: Claude writes all the code, and you test on your phone and make the calls.

The order is deliberate. **Test demand first, then build the riskiest part (the AI translation), then the money, then everything else.**

## How we build it together

**The stack: Expo (React Native) with native building blocks, launching on iOS first.**
- One codebase gives iOS now and Android later.
- No Mac needed: builds run in Expo's cloud (EAS), and you install them on your iPhone.
- It feels native because every screen sits on real iOS parts (see "Native standard" below), not web-style imitations.
- **The alternative:** SwiftUI would be the most native possible. But it needs a Mac with Xcode for every build, a second codebase for Android, and it rules out building from this workspace. Not worth it for one person aiming at 20,000 paying users.

**The loop, every session:**
1. You say which phase (or which fix).
2. Claude reads the spec, writes the code in the LovethApp repo, runs type checks and tests, and pushes to a branch.
3. Claude triggers a development build or an over-the-air update (EAS), and tells you what to try.
4. You try it on your iPhone and reply with what feels wrong, a screenshot or a screen recording. "Feels off" is enough to go on.
5. Claude fixes it, then merges once you say it's right.

**Only you can do these** (Claude will tell you exactly what to click):
- Create and pay for accounts (Apple, Supabase, RevenueCat, Anthropic, Expo, domain).
- Put API keys into Expo and Supabase secrets. Never paste keys into chat.
- Install builds on your phone and test with a real partner.
- Agree to Apple's terms, set up banking and tax in App Store Connect, and press Submit.

**What Claude can't do from here:** run the iOS simulator, or feel the app in your hand. That's why every phase ends with you testing on a real phone. Nothing counts as done until it feels right there.

## Native standard (every screen, every phase)

| iOS expects | How Loveth does it |
|---|---|
| Real navigation | expo-router on native stacks: system swipe-back, native push and pop transitions, and large titles only where iOS uses them |
| Real tab bar | Native tabs (UITabBarController) for Home / Loops / You, with the JS tab bar as a fallback if native tabs misbehave on the current Expo SDK |
| Sheets, not pop-ups | Native form sheets with detents for editing the agreement, notes and settings. The paywall is a full-screen modal. |
| System icons | SF Symbols on iOS (expo-symbols), Material Symbols on Android |
| Touch that feels physical | Haptics on every meaningful tap (light on select, success on Lock in, warning on Bad day); Reanimated springs; press states on every button |
| No waiting | Skeletons instead of spinners; actions saved instantly offline and synced later; FlashList for lists |
| The keyboard behaves | react-native-keyboard-controller, so inputs never hide behind the keyboard |
| Lock-screen actions | The nightly check answered **from the notification** with "Good day" / "Bad day" buttons. The notification names neither the one thing nor the topic |
| System sharing | The native share sheet sends the translation straight into iMessage or WhatsApp |
| Native payments | StoreKit 2 through RevenueCat, the system purchase sheet, and Sign in with Apple |
| Accessibility | Dynamic Type up to the largest sizes without breaking layouts, VoiceOver labels, Reduce Motion respected |
| Permission asks | A short explainer screen before the system mic and notification prompts, asked at the moment they're needed |
| Polish | App icon, launch screen and a short, crisp first animation; 120Hz-smooth on ProMotion iPhones |
| Later (v1.1) | Dark mode; a home-screen widget showing "Days without the same fight" |

A screen is only done when it passes the old spec's **Definition of done** and you've used it on your phone without anything feeling web-like.

## Architecture: separation of concerns

The full rules are in `CLAUDE.md` at the root of the repo, which Claude reads at the start of every session. In short:
- **Each feature lives in its own folder** (vent, translation, paywall, nightly check…). Other code can only reach it through its front door (`index.ts`).
- **Every business rule lives once, in `domain/`, as pure code with full tests:** the disagreement grouping and free limit (same topic within 24h, 2 a month, 3 recordings and 3 rewordings per disagreement, 10 a day), the loop threshold, the counter reset, the warning and the "stopped" rule.
- **The database changes only through migrations, and AI outputs are checked against schemas** before anything uses them.
- **Each fix is made in one place, with a test that proves it.** CI blocks any merge that breaks the folder boundaries or any test, including end-to-end tests of the key flows on a real build.
- **Risky changes go behind feature flags,** so they can be switched off in seconds without a new release.

These are set up in Phase 1, before any feature exists. Retrofitting them later is where most "fix one thing, break another" bugs come from.

## Rough timeline

This assumes 3–5 working sessions a week.

| Weeks | What you'll have |
|---|---|
| 1 | Phase 0 test live; accounts set up; Phase 1 app installed on your phone |
| 2–3 | The AI translation working on real vents (Phase 2), then onboarding through translation on your phone (Phase 3) |
| 4 | Paywall, trial, Free tier and sign-in in sandbox (Phase 4) |
| 5–6 | The partner link end to end (Phase 5), Home and loops (Phase 6) |
| 7–8 | Pro: picks, nightly check, warnings, Stopped (Phase 7) |
| 9 | Notifications, privacy and safety polish (Phase 8) |
| 10–12 | Beta with 5–10 couples, App Store review, launch (Phase 9) |

Expect slippage around App Store review and payments. Those two always take longer than the code.

## Lean: spend only when the previous step proves itself

Each gate must pass before money goes into the next stage.

| Stage | Spend | Gate to pass before moving on |
|---|---|---|
| Phase 0: fake-door test | Ads £150–300. The page runs free on Cloudflare Pages (free tier allows commercial use; a `pages.dev` address is fine for a test). Pixels and the email list are free. | Tap rate at or above break-even for your real cost per link click |
| Phases 1–3: AI and the first 5 screens | About £0. Supabase free tier, Expo Go on your phone (no Apple account needed yet), Anthropic pay-as-you-go (pennies), CI on GitHub's free Linux minutes | You and 5 friends would send the translations it writes |
| Phase 4 onwards: payments and builds | Apple Developer £79/yr (needed for dev builds and sandbox purchases). EAS stays on the free tier, and most changes go out as free over-the-air updates. | Sandbox trial works end to end |
| Phase 9: beta | Supabase Pro ($25/mo), ICO fee (about £50/yr), domain (about £15/yr) | Beta couples vent again in week 2, and at least one partner replies by link |
| Launch | Trademark filing (about £170). Run a free UK IPO search now, file only at launch. | |

**Cut from the first release (added once paying users ask for them):**
- Android
- the AI-written weekly note (Day 7 and Sunday pushes use plain numbers at launch). The early warning **ships**: it's a cron rule, and the paywall promises it
- dark mode and the widget
- cloud end-to-end tests (run the Maestro flows by hand on your phone until beta)

**Pro at launch:** the blind pick, the nightly check, the counter, the fight loop, the early warning and Stopped.

## Before you start: accounts to set up

| Account | Why |
|---|---|
| Apple Developer (£79/yr) and Google Play Console (£20 once) | Store listings, subscriptions, sign-in |
| Supabase (free tier to start) | Database, anonymous auth, storage, Edge Functions, cron |
| Anthropic API key | Translation, loops, agreements (Claude) |
| Speech-to-text: Deepgram and/or OpenAI | Transcribing vents (test both in Phase 2) |
| RevenueCat (free until revenue) | Trials, subscriptions, webhooks |
| PostHog (you already use it) | Funnel analytics |
| Domain `loveth.app` + Cloudflare Pages (free) | Partner web page and the fake-door test page |
| Expo / EAS | Builds and TestFlight |

Check `loveth.app` is available and run the trademark check before paying for anything that prints the name.

## Phase 0: the fake-door test (before writing app code)

- **Build:** one page at `loveth.app/try`, a copy of the paywall (screen 9) on the web with the Meta and Reddit pixels. "Start my free trial" records the tap and shows "Loveth launches soon. You're first on the list" with an email field.
- **Run:** the 3 outcome ads (O1–O3) on Meta and Reddit, with at least 300 visitors per ad.
- **Done when:** you have a tap rate per ad and your real cost per link click. Go or no-go uses the table from the ads discussion: the tap rate needed to break even is (cost per click × 6) ÷ £42.50.

## Phase 1: foundation

- The structure and guardrails from `CLAUDE.md`: folder layout, import-boundary lint, dependency-cruiser, zod contracts, generated database types, GitHub Actions CI (typecheck, lint, unit), Maestro set up with one smoke test, and PostHog feature flags. **Nothing else starts until CI blocks a deliberate boundary violation.**

- Expo (latest SDK, TypeScript, expo-router), plus the old spec's Build standard: tokens, fonts bundled locally, haptics, Reanimated, TanStack Query and MMKV.
- Supabase project, anonymous sign-in on first open, every table from spec section 7 as migrations, and row-level security so each person can only read their own couple.
- PostHog wired up, with `app_open` firing.
- **Done when:** the app installs on a real iPhone and Android phone, opens with no sign-in, and creates a user row.

## Phase 2: the AI pipeline (no screens yet)

This is the riskiest part, so it comes before most of the UI.

- **Edge Functions:** `transcribe`, `safety`, `translate`, `topic`, `loop`, `agree`, `nightly_jobs` (early warning, counter, Day 12). `weekly_note` comes after launch. Each one uses the prompt rules in spec section 5 and returns strict JSON.
- **Test set:** `tests/vents.json` with 50 realistic vents, including 10 safety cases. A script runs the whole set and writes a readable report.
- **Speech-to-text:** test Deepgram and OpenAI on 10 recorded UK-accent vents. Pick one.
- **Done when:**
  - all 10 safety cases are caught;
  - you've read every "meant" and would send each one yourself;
  - a 60s vent goes from upload to translation in under 15 seconds;
  - the cost per vent is logged.

## Phase 3: two front doors, vent, translation and the pick (screens 1–8)

Order of events: `docs/journey.md`. Rules: spec sections 2–3.

- Main with both doors, About (names), Vent, Translating, Translation (fight route); GrowPick (grow route: a 60-second recording, no categories); **Issue** ("Is this what it's really about?") on both.
- **The pick (Agreement)** on both routes: the old Loveth question; options written by AGREE for the confirmed issue, each quoting the person's words; More options (the action library) + Write my own. The schema rejects any option whose quote isn't in the transcript. SAFETY and the vague-wording check on every option.
- **Test set:** add 30 grow-route recordings across very different issues (income gap, in-laws, phones, intimacy worded neutrally, chores, plans) and sign off that every confirmed line and every option fits what was actually said.
- Pledge (hold to commit), with fight wording or "next time this comes up".
- "Keep it just for me" and "Change the wording" both work. The support screen appears on a safety flag.
- **Done when:** a new install reaches a real translation and a locked-in pick on the fight route, and a locked-in pick on the grow route, with no sign-in, on iOS (Android is cut from the first release).

## Phase 4: paywall, money and Loveth Free (screens 9, 10, 17)

- Paywall **after the pick** (yearly default, monthly behind "More plans"), "Start my 14 days free". Gift once per user.
- RevenueCat with the 3 products from spec section 8, sandbox-tested.
- Apple/Google sign-in straight after the trial starts (anonymous account upgraded in place).
- RevenueCat webhook → `subscriptions`. The Day 12 results push is scheduled.
- **Loveth Free (HomeFree):** 2 disagreements a month (spec section 3 rule), sending included; the pick saved, never sent. Paywall reappears at the 3rd disagreement, on the saved pick and at "Found your fight loop". Partner web replies never count.
- **Partner already on his own trial:** the "you're covered, cancel yours in Settings" screen.
- **Trial eligibility** from RevenueCat; the no-trial and monthly versions of the paywall; billed price most prominent; the renewal line.
- **Done when:** a sandbox user can start the trial, gets the Day 12 push, can cancel, and the entitlement covers both partners. A user who declines lands in Free, re-records and rewords one disagreement without losing a second, sends 2 disagreements that month, and hits the paywall on the 3rd and on the saved pick. Unit tests cover the 24-hour edge, the month edge, the caps and SAFETY-stopped recordings.

## Phase 5: the partner link and the partner's pick (screens 11, 13–16)

- **Send:** the share sheet pre-filled. Trial: translation + "pick one for me" line + link. Free: translation + link only.
- **Web page:** `loveth.app/m/<code>` on Cloudflare Pages. Shows the translation, the "Sarah picked one thing for you" card (trial only), **PartnerPick on the web**, a web vent through the same pipeline, "I hear you", and links to the stores.
- **Blind pick and reveal:** PickWaiting (nudge at 24h, temporary self-pick at 48h), PickReveal on both sides at once (web Mark sees it on the same link), "I'll do it", one swap each. No auto-accept.
- **Grow version** of the web page (no translation).
- **Links into the app:** universal links / app links if installed; a deferred deep link joins the couple after install. Reuse CoupleIn's invite deep link code.
- Invite rules from the old spec: 30 days, one partner, can't open your own link.
- **Done when:** a link sent from phone A is opened on phone B with no app; B picks for A on the web; both see the reveal; B installs and lands in the same couple with his one thing ready.

## Phase 6: the nightly check and Pro home (screens 12, 18, 19)

- Trial Home ("Your pick for Mark is in. Waiting for his.", vent button, topic count, trial countdown) and AreaHome.
- **Nightly check:** the old Loveth check (21:30, open until 04:00, good-day / bad-day buttons about the partner, "We argued today", note, "Lock in night N"), with an actionable push. **A one thing is checked only after its owner taps "I'll do it".** Private "Pause nightly check" in You. SAFETY on notes. Until the partner has the app, the payer checks him and checks herself.
- **Counter:** only nights checked in by everyone who checks count; a missed night pauses it.
- Day 3 streak push, Day 7 and Sunday weekly notes.
- **Done when:** a test couple, fast-forwarded with a date override, gets nightly pushes from the night after the reveal, and the counter moves only on fully checked nights.

## Phase 7: fight loop, Day 12, warning and Stopped (screens 20–23)

- **Topic merging:** the `topic` function. 3 vents on one topic → "Found your fight loop" push and the loop map, with one free switch of one things in the first 14 days.
- **Day 12 results (Growth):** nights kept each, days without, disagreements worked through, the honest reminder. Nothing new asked. A version for "Mark hasn't joined yet".
- **Early warning:** a Supabase cron job applies the 2-signals-in-7-days rule, max one a week.
- **Stopped:** 42 counted nights + each one thing kept on at least 80% → Congratulations for both, area to Watching, "Pick your next one thing each".
- **Cancelling and leaving:** partner told 3 days before Pro ends; "Leave this couple" in You.
- **Done when:** a test couple can be fast-forwarded through a full cycle: reveal, nightly checks, a loop, Day 12, Day 14 conversion, a warning, a reset and Stopped.

## Phase 8: notifications, privacy and safety polish

- Every push in spec section 4, with Private notifications mode.
- "Delete everything" in You. Audio deletion verified.
- Encrypted transcripts. The support numbers verified.
- **Done when:** every push fires on a real device, and a deleted account leaves no rows behind.

## Phase 9: beta and launch

- TestFlight and Play internal testing with 5–10 real couples for 2 weeks. Watch the 4 PostHog numbers (spec section 9) and read every "meant" they produce (with consent).
- **App Store prep:**
  - no medical or therapy claims;
  - subscription terms shown on the paywall;
  - privacy labels covering audio and AI processing;
  - a reviewer demo account.
- **Launch:** switch the winning Phase 0 ad from the fake door to the App Store link.

## What is deliberately not in this build

- The 90-day test
- The 36–42 question questionnaire
- The solo route
- The old Resolve
- The intimacy and PMS/PMDD routes
- The pause word
- The calendar and milestones beyond 7, 21 and Stopped

They stay in `docs/build-spec.md` for later. Don't build them now.
