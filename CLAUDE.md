# Loveth: rules for every session

Read `docs/mvp-spec.md` and `docs/build-plan.md` first. Build only what the spec says. If the spec and the design disagree, ask.

## Separation of concerns (non-negotiable)

A fix in one place must never break another. That is enforced by structure and tooling, not by being careful.

### Folder layout

```
app/                 Routes only (expo-router). Thin: compose a feature's screen, nothing else.
features/
  onboarding/  vent/  translation/  partner-link/  paywall/
  home/  loops/  area/  nightly-check/  notifications/  account/
    ui/              The feature's components and screens
    model/           Hooks and state for this feature only
    api/             This feature's server calls
    index.ts         The ONLY thing other code may import from this feature
domain/              Pure TypeScript business rules. No React, no Supabase, no I/O.
                     (questionnaire → action mapping, disagreement grouping and free limit, loop threshold, counter reset, warning rule, stopped rule,
                      trial dates, invite link rules)
shared/
  ui/                Design system: tokens, Text, Button, Card, Sheet, Skeleton
  lib/               haptics, analytics, dates, logger. Thin wrappers, no business logic
  api/               The Supabase client and generated database types
supabase/
  migrations/        The ONLY way the database changes
  functions/<name>/  One Edge Function = one job (transcribe, safety, translate, topic, loop, weekly_note, nightly_jobs)
  functions/_shared/ Prompt rules, JSON schemas, the Claude client
```

### Import rules (enforced in lint and CI)

- `features/A` may not import from `features/B` except through `features/B/index.ts`.
- **Each feature decides what it exposes.** It exposes as little as possible: screens and the hooks other features genuinely need.
- **`domain/` imports nothing** except other `domain/` files.
- **`shared/` never imports from `features/` or `domain/`.**
- **`app/` imports features only through their `index.ts`.**
- **Enforcement:** ESLint `import/no-restricted-paths` (or `eslint-plugin-boundaries`) plus `dependency-cruiser`. A violation fails CI.

### Contracts

- Every AI output and every API response is validated with a zod schema at the edge. Bad data stops at the boundary, never deep in a screen.
- Database types are generated from migrations (`supabase gen types`) and never hand-written.
- Business rules live only in `domain/`, and the UI and server both call them. A rule exists in exactly one place.

### Tests that guard each layer

| Layer | Test |
|---|---|
| `domain/` | Unit tests for every rule and edge case (date boundaries, resets, limits). Must stay at 100%. |
| Edge Functions | A contract test per function, plus the 50-vent AI test set for the prompts |
| Features | Component tests for each screen's states (loading, empty, error, locked, normal) |
| Critical flows | Maestro end-to-end tests: onboarding → translation; paywall → trial (sandbox); decline → Free → limit hit; send → partner web → reply; nightly check from a notification |

### How every change is made

1. **One branch per change.** It touches one feature folder where possible.
2. **Touching `domain/`, `shared/`, a migration or a prompt** means the change states what else depends on it, and adds or updates tests first.
3. **Every bug fix adds a test** that fails before the fix, so the bug can't come back.
4. **CI must be green to merge:** typecheck, lint (including the boundaries), unit, contract and Maestro.
5. **Risky changes ship behind a PostHog feature flag.** JS-only changes go out through EAS Update with a rollback ready.
6. **No drive-by edits.** If you notice something unrelated, note it in `docs/todo.md`, don't fix it in the same change.

## Native feel

Follow the "Native standard" table in `docs/build-plan.md`. Native stacks and tabs, SF Symbols, sheets, haptics, skeletons, Dynamic Type. Nothing may feel like a web page in a box.

## Copy that must survive any topic

Any screen that shows an AI-generated topic must pass the stress-test board (`design/translator/TopicStress.dc.html`) with "the house", "his ex" and "coming home late at night". Topics never appear on the lock screen. Naming rules are in the spec, section 1b.

## Secrets

Keys live only in EAS secrets and Supabase secrets. Never in code, never in chat, and never in the app bundle (all AI calls go through Edge Functions).
