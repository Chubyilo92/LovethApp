# Loveth fake-door test (v2)

Goal: find out, for about £100, whether people will tap "Start my 14 days free" at £49.99 a year, before building the app.

Nobody is charged. The button leads to an honest "We're not open yet, you're first in line" page that asks for an email.

## What's here

| File | What it is |
|---|---|
| `site/a/` | Landing page for ad A ("Fights don't happen in a therapist's office"), plus its thank-you and done pages |
| `site/b/` | Landing page for ad B ("Same fight, new day?"), same pages |
| `site/privacy.html` | Short privacy page |
| `ads/ad-a.png`, `ads/ad-b.png` | The two ad images, 1080 × 1350 |
| `build.py` | Rebuilds the pages if the copy changes |

Each ad has its own landing page, so you can count each one's results separately without any tracking cookies.

## Tonight: set-up (about 1 hour)

### 1. Email form: Formspree (5 minutes, free)
1. Sign up at formspree.io and create a new form called "Loveth waitlist".
2. Copy the form ID (the part after `/f/` in the form's URL).
3. In `site/a/thanks.html` and `site/b/thanks.html`, replace `FORMSPREE_ID` with it.
4. In `site/privacy.html`, replace `CONTACT_EMAIL` with your email.

### 2. Host the pages: Cloudflare Pages (10 minutes, free)
1. Sign up at dash.cloudflare.com.
2. Go to **Workers & Pages**, then **Create**, then **Pages**, then **Upload assets**.
3. Name the project `loveth` and upload the `site` folder. You get `https://loveth-7pe.pages.dev`.
4. In `site/a/thanks.html` and `site/b/thanks.html`, replace `REPLACE-WITH-YOUR-SITE` with `loveth-7pe.pages.dev`, then upload again as a new deployment.
5. In the project's settings, turn on **Web Analytics**. It counts visits to each page without cookies.

### 3. Reddit ads (30 minutes)
1. Create an account at ads.reddit.com and add a card.
2. Create one campaign with the **Traffic** objective.
3. Create two ad groups with identical targeting, £25 a day each:
   - **Location:** United Kingdom
   - **Communities:** r/relationship_advice, r/relationships, r/Marriage, r/dating_advice, r/AskUK, r/CasualUK
   - **Devices:** all
4. Put one ad in each ad group:

| | Ad A | Ad B |
|---|---|---|
| Image | `ads/ad-a.png` | `ads/ad-b.png` |
| Headline | Fights don't happen in a therapist's office. They happen at 11pm. Loveth is there for both of you. | Same fight, new day? Loveth helps you both stop having it. |
| Destination | `https://loveth-7pe.pages.dev/a/` | `https://loveth-7pe.pages.dev/b/` |
| Button | Learn More | Learn More |

5. Submit the ads. Reddit's review can take up to a day.

## The funnel (rebuilt as a quiz, the way the best subscription apps do it)

Ad → `/a/` landing (headline matches the ad) → `/a/quiz` (8 questions: names, how often, topics, sticking point, what a fight costs, how heard you feel, the partner's and your own fighting habit) → `/a/plan` ("Sarah, here's what I heard", the pattern, the path, then the paywall) → `/a/thanks` (the tap on "Start my 14 days free").

There are no reviews and no user numbers on the pages, because we have none.

## Reading the results (after 2–3 days, about £100 spent)

In Cloudflare, go to Workers & Pages, then loveth, then Web Analytics. For each ad (`/a/…` or `/b/…`):

| Page | What it tells you |
|---|---|
| `/a/` | Landing visits |
| `/a/quiz` | Started the quiz |
| `/a/plan` | Finished the quiz and saw their result and the price |
| `/a/thanks` | Tapped "Start my 14 days free" |

**Cost per tap** = Reddit spend ÷ visits to `/a/thanks`.

| Cost per tap | Decision |
|---|---|
| Under about £15 | Build |
| £15–30 | Change the offer or the ad, then test again |
| Over £30 | Rethink before spending on the app |

Where people drop off tells you what to fix:
- **Landing to quiz:** the hook isn't working.
- **Quiz to plan:** the quiz is too long.
- **Plan to thanks:** the price or the offer is the problem.
