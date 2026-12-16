# App screens

A working version of the watch flow and the manager console is in [`prototype/index.html`](../prototype/index.html). This is the full screen inventory.

## Watch (watchOS / Wear OS)

| # | Screen | Content | Input |
|---|---|---|---|
| W1 | Ready | Large mic button, bartender name, time | Press to speak; crown / swipe for menu list |
| W2 | Listening | Waveform, heard text | Voice |
| W3 | Confirm | "Mojito?" + glass | Confirm / No |
| W4 | Action step | Step n/N, icon, one line ("Muddle ½ lime + mint") | Tap = next |
| W5 | Timed action | Icon, countdown ring (shake 10s, stir 20s) | Auto-detects shake where possible; tap = next |
| W6 | Pour step | Bottle name, ring filling to target, count number, oz | Wrist tilt starts; haptic at target |
| W7 | Over / short | Ring red "STOP" or amber "Short. Keep pouring" | Resume tilt or tap |
| W8 | Recipe list | All steps, done ones struck through | Tap a step to jump |
| W9 | Drink done | Name, make time, pour accuracy | "Next order" |
| W10 | Drill | Target volume, no recipe, running streak | Tilt |
| W11 | Shift summary | Drinks, accuracy, best streak | Scroll |

Rules: one idea per screen; black background; no text under 13pt; every state also has a haptic so the watch works without a glance; water-lock friendly (large targets, no small buttons).

## Phone, bartender

| # | Screen | Content |
|---|---|---|
| P1 | Welcome / sign in | Apple, Google |
| P2 | Pouring hand | Left / right, with a picture |
| P3 | Calibration | Guided three water pours into a jigger |
| P4 | Home | Today's drills, streak, drinks to learn |
| P5 | Library | Search, filter by spirit, saved |
| P6 | Recipe detail | Ingredient list and steps, HelloFresh-style: everything you need, then one step at a time |
| P7 | Progress | Accuracy trend, drinks mastered, skill card to share with employers |
| P8 | Join venue | Enter venue code |
| P9 | Upgrade | Solo Pro |

## Web, manager

| # | Screen | Content |
|---|---|---|
| M1 | Live | Drinks made, pour accuracy, avg make time, over-pour cost, drink log |
| M2 | Team | Leaderboard, per-bartender trend, restarts, strongest and weakest drinks |
| M3 | Bartender detail | History, coaching notes, drill assignments |
| M4 | Menu | Drinks on / off, add special, edit spec, house pour sizes |
| M5 | Recipe editor | Steps as pour / action, bottle picker, amounts |
| M6 | Inventory | Estimated level per bottle, par levels, alerts, enter count |
| M7 | Orders | Reorder list, export |
| M8 | Reports | Weekly email, pilot before/after report |
| M9 | Staff and seats | Invite, remove, roles |
| M10 | Billing | Plan, seats, invoices, kit orders |

## Future

Guest tab view on the bartender's phone (drinks with timestamps and running total), bill sent by text, POS poured-vs-rung, pattern flags for missing rings.
