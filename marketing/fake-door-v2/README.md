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

## The funnel

From 3 Dec 2026 (~09:15): ad → `/a/` (one landing page: the ad's headline, the two app screens, the price, "Start my 14 days free" three times) → `/a/thanks` (email form, saved to Cloudflare KV `loveth-waitlist`). The quiz (`/a/quiz`, `/a/plan`, `/a/pay`) is still built but no longer linked from the ad.

Before that (2 Dec 21:40 to 3 Dec ~09:15) the ad landed on the quiz first.

## Reading the results

In Cloudflare, go to Workers & Pages, then loveth, then Web Analytics. For each ad (`/a/…` or `/b/…`):

| Page | What it tells you |
|---|---|
| `/a/` | Landed and saw question 1 |
| `/a/plan` | Finished the quiz |
| `/a/pay` | Saw the price |
| `/a/thanks` | Tapped "Start my 14 days free" |

**Cost per tap** = Reddit spend ÷ visits to `/a/thanks`.

| Cost per tap | Decision |
|---|---|
| Under about £15 | Build |
| £15–30 | Change the offer or the ad, then test again |
| Over £30 | Rethink before spending on the app |

Where people drop off tells you what to fix:
- **Landed but few reach plan:** the quiz loses them.
- **Plan to pay:** the result didn't make them want the fix.
- **Pay to thanks:** the price or the offer is the problem.

## Previewing without skewing the numbers

Open the site through a deployment-specific address (for example `https://368a33ed.loveth-7pe.pages.dev/a/`) rather than `loveth-7pe.pages.dev`. Cloudflare records it under a different host, so when reading results filter Host = `loveth-7pe.pages.dev` and own visits drop out. Any test emails from Chris (chubyilo92@gmail.com) are excluded from the waitlist count.
