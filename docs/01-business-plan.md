# Business plan

## Summary

BarWatch is a smartwatch app for bartenders and a web console for bar managers. The watch guides a bartender through a drink one step at a time, times each free pour from the rotation of the wrist, and vibrates when the target volume is reached. Each drink produces a record: who made it, how long it took, how close each pour was to spec. Managers see pour accuracy and speed per bartender, control the menu and specs, and get a running inventory estimate.

It needs no scale, no smart spout and no installation. The cost to a venue is a monthly subscription.

## Problem

1. **Over-pouring.** Beverage-audit firms put typical bar inventory loss around 20%, from over-pours, comps, spills and theft combined. Over-pouring is the part that is unintentional and trainable.
2. **Recipe gaps.** A guest orders something the bartender doesn't know. The bartender steps away to look it up on a phone, or guesses.
3. **Blind management.** Counting tools report variance weekly and per venue. They can't say which bartender, which drink or which shift.
4. **Turnover.** About 129,600 bartender openings a year in the US. Each hire relearns a menu and a pour standard on the venue's liquor.

## Solution

| For | What they get |
|---|---|
| Bartender | Voice-selected recipes, one step per screen, a timed pour with a haptic stop, tap for next, hold to restart. Practice mode with water. |
| Manager | Per-bartender pour accuracy, make time, restarts. Menu and spec control. Inventory estimate and reorder alerts. |
| Owner | Lower pour cost, faster ramp for new hires, consistent drinks. |

## Positioning

"The pour coach on your wrist." BarWatch is a training and behavior tool first and an inventory tool second. Scale-based products measure loss after it happens; BarWatch works at the moment of the pour. It sits alongside a counting tool or an audit service and gives them a cause for the variance they find.

Do not sell it as a replacement for inventory counts. See [risks](11-risks-and-validation.md).

## Customers

- **Primary buyer:** owner or bar manager of an independent cocktail bar, neighborhood bar, or restaurant with a full bar; 4 to 15 bartenders; free-pour house.
- **Primary user:** working bartenders, especially those in their first two years or new to a venue.
- **Secondary:** bartending students and career changers (Solo plan); multi-unit groups (Group plan).
- **Not a fit:** jigger-only craft bars (they already measure), high-volume clubs on gun systems, venues that prohibit wrist wear.

## Product roadmap

| Phase | Months | Scope |
|---|---|---|
| 0 · Bench test | 0–2 | Sensor logging app. Does wrist timing predict volume within ±10%? Go / no-go. |
| 1 · MVP | 2–6 | watchOS app: voice order, recipes, pour timer, haptics. Phone companion for onboarding. Basic web console. 10 design-partner bars. |
| 2 · Venue | 6–12 | Wear OS. Leaderboard, custom menu editor, calibration flow, Solo app, billing. |
| 3 · Inventory | 12–18 | Depletion estimate, count reconciliation, reorder alerts, NFC bottle tags. |
| 4 · Integrations | 18–30 | POS (poured vs. rung), distributor ordering, group roll-ups. |
| Later | | Tab view per guest, SMS check, theft pattern flags. |

## Business model

Monthly subscription per venue ($149 with 8 seats, $9 per extra seat), a consumer Solo tier, and an optional $89 Bar Kit. Detail and projections in [06](06-monetization-and-model.md).

## Go to market

Founder-led, in person, Boston then New York. Free 30-day pilots with before/after counts. Detail in [07](07-user-acquisition.md).

## Team needs

| Role | When |
|---|---|
| Founder / product and design / engineering | now |
| Field lead with bar industry relationships (Karl) | now |
| watchOS / Wear OS sensor engineer (contract, then hire) | month 1 |
| Full-stack engineer | month 6 |
| Customer success / onboarding | month 9 |
| Sales reps, city by city | year 2 |

## Funding

$1.5M seed for 24 months. Base-case model shows about $1.1M cumulative burn at month 24, 278 venues and roughly $600K ARR. The round funds the three proofs that matter: sensing accuracy, bartender adoption, and measured pour-cost reduction.

## Milestones

| When | Milestone |
|---|---|
| Month 2 | Bench test result: accuracy vs. jigger across 5 bartenders, 3 pourer types |
| Month 6 | 10 design-partner bars live, first before/after counts |
| Month 9 | First 25 paying venues, published case study |
| Month 12 | 44 venues, Wear OS shipped |
| Month 24 | 278 venues, ~$600K ARR, 6-month retention data, Series A or profitability decision |
