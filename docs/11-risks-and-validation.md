# Risks and validation plan

Read this before the deck. These are the things most likely to kill BarWatch, in rough order, and the cheapest test for each.

## 1. The watch times the pour. It does not measure liquid.

A wrist sensor knows how long the bottle was tilted. Volume is inferred from an assumed flow rate. That rate moves with the pourer, the liquid, how full the bottle is, and how the bartender holds it. If the estimate is off by 15%, the product is coaching people to pour wrong and the inventory numbers are noise.

**Test (2 weeks, under $2K):** a logging app on one watch, a kitchen scale, 5 bartenders, 3 pourer types, 4 target volumes, 20 pours each. **Pass:** mean absolute error under 10% after calibration. **Fail:** stop, or pivot to requiring calibrated pourers / a cheap tilt sensor on the bottle.

Do this before writing any other code.

## 2. Bartenders may refuse to wear it, or not be allowed to.

- Many people wear a watch on the non-dominant wrist. The pour hand is usually the dominant one.
- A wet, sticky, sanitizer-soaked wrist is hard on a $250–400 device that the bartender owns.
- **Health code:** the FDA Food Code (section 2-303.11) bars food employees from wearing jewelry on arms and hands, other than a plain ring, while preparing food. Whether that reaches bartenders, and how strictly, depends on the local health department. Some venues ban watches behind the bar outright. Check Boston and NYC rules and ask every manager in discovery.
- A tool that reports "who over-pours" to the boss will feel like surveillance. Experienced bartenders, the ones the room follows, may reject it on pride alone.

**Test:** discovery questions 5 and 6 in [07](07-user-acquisition.md). Then week-4 retention at design-partner bars. **Pass:** 60% of invited bartenders still wearing it in week 4.

**Design responses:** bartender-first framing and a private Solo history; team-level stats by default with individual detail opt-in per venue; a clip-on or forearm-band option if wrists are a problem.

## 3. "No hardware" is not quite true.

The pitch against scale-based tools is that BarWatch needs no hardware. But every bartender on shift needs a smartwatch on the right wrist. Not every bartender owns one. A venue buying three shared watches spends more than a Bluetooth scale costs. Be precise: no *installed* hardware, bring-your-own watch, optional loaners.

**Test:** in discovery, count how many bartenders per bar already own a compatible watch.

## 4. The 20–25% number will get you caught.

That figure is all-cause shrink (over-pour, comps, spills, theft) and comes from companies selling the fix. BarWatch addresses the over-pour slice of drinks made inside the app. An owner who is promised 20% and gets 2% churns and tells other owners.

**Response:** claim only what a pilot measured. Until then: "targets over-pouring; we'll count your bar before and after."

## 5. Inventory by pour count will drift.

Beer, wine, shots poured outside a recipe, comps, spills, staff drinks and theft never pass through the watch. The estimate is useful for reorder nudges and wrong for accounting. Selling it as inventory management invites comparison with tools that do it properly.

**Response:** position as an estimate between counts; integrate with a counting tool instead of competing.

## 6. The economics are thin at the planned price.

The base model needs about $5.6M to reach $6.2M ARR and is still losing money in year five. SMB bar software churns: bars close, managers change, tools get dropped. See [06](06-monetization-and-model.md).

**Response:** the pilot must justify a higher price (the upside case uses $229) and show retention past month three. If neither shows up, this is a feature for someone else's product, and the right move is to build the sensing, prove it, and sell or license it early.

## 7. Speed.

A bartender three deep on a Friday will not press a button, say a drink name, wait for confirmation and tap through seven steps for a vodka soda. The full guided flow fits training, slow shifts and unfamiliar drinks.

**Response:** two modes. *Guide* for learning. *Quick pour* for service: the watch just times whatever is poured and buzzes at the house pour size, no recipe. Quick pour may turn out to be the real product.

## 8. Voice in a loud bar.

Speech recognition at 95 dB with music is unreliable. **Response:** favorites on the crown, and POS ticket push later. Test early.

## 9. Someone else can build it.

A POS or inventory company with distribution could ship a watch app. The defense is data and accuracy (labeled pour traces, per-venue calibration) plus being first with proof. Check the existing spout-signaling patents for freedom to operate, and file on the wrist-timing method if counsel says there is something to file.

## 10. Legal.

Employee monitoring notice, state biometric laws, wage-and-hour issues if drills happen off the clock, and alcohol advertising rules. Budget for a few hours of counsel before the first paid venue. This document is not legal advice.

## Things in the brief to drop or fix

| Item | Call |
|---|---|
| $1 per employee pricing | Drop. Price per venue. |
| ClickBank / "super affiliate" automation | Drop. Wrong channel for B2B to bars. |
| "Save 20–25%" | Replace with pilot-measured numbers. |
| Mojito with Tito's | A mojito is rum. Fixed in the starter menu. |
| "WeighUp" as the competitor | WeighUp is real (Memphis, founded 2016, real-time bottle-weight monitoring reconciled with POS) but its public profile lists it at prototype stage. The funded, shipping competitors are WISK, BevSpot, BarVision and the audit firms; position against those. |
| Bartender infographic PDF for the starter menu | Not included with the brief. Starter menu uses standard specs for 12 drinks; swap in the PDF's list when available. |
| "Bartenders that consistently mess up" list | Keep the data, change the framing, or bartenders won't wear it. |

## 90-day plan

| Weeks | Do | Decide |
|---|---|---|
| 1–2 | Bench test rig and logging app | Is wrist timing accurate enough? |
| 1–4 | 40 discovery conversations in Boston | Will bartenders wear it? Will managers pay? Which wrist? Health rules? |
| 3–8 | watchOS MVP: quick pour + 12 recipes | — |
| 8–12 | 3 friendly bars, day-0 and day-30 counts | Does pour cost move? |
| 12 | Go / pivot / stop, with data | Raise the seed on results, not on the idea |
