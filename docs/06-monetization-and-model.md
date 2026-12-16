# Monetization and financial model

## Pricing

| Plan | Price | Includes |
|---|---|---|
| **Solo** | Free | 12 core cocktails, pour drills |
| **Solo Pro** | $6.99/mo or $49/yr | Full library, progress history, skill card |
| **Venue** | $149/location/mo ($1,490/yr) | 8 seats, console, custom menu, inventory estimate. Extra seats $9/mo |
| **Group** | From $119/location/mo, 5+ locations | Roll-ups, integrations, onboarding |
| **Bar Kit** | $89 one-time | 24 calibrated pourers, 48 NFC bottle tags |

30-day free pilot for venues, no card.

### Why not $1 per employee

The brief floats $1 per employee per month. A 10-bartender bar would pay $10. One sales visit costs more than a year of that revenue, and a price that low tells an owner the product doesn't matter. Bars already pay $249 a month for scale-based inventory. If BarWatch saves even a few hundred dollars of liquor a month, $149 is easy to justify; if it doesn't, no price works. Price per venue, with seats as the expansion lever.

### Revenue to add later

1. **POS tier** (+$50–80/mo): poured vs. rung, per bartender.
2. **Distributor referral** on reorders sent through the console.
3. **Brand-sponsored training**: a spirits brand pays to feature a cocktail module. Keep it clearly labeled.
4. **Certification** for Solo users, co-issued with a bartending school.

## Model

`model/financial_model.py` builds a 60-month projection. Run it to regenerate `annual.csv` and `monthly.csv`. Every input is at the top of the file.

### Key assumptions

| Input | Value |
|---|---|
| First paid venue | Month 5 |
| New venues per month | 2→8 (Y1), 12→35 (Y2), 40→80 (Y3), 85→130 (Y4), 135→180 (Y5) |
| Venue churn per month | 3.5% (Y1) falling to 2.0% (Y5) |
| Revenue per venue | $149 + $18–32 extra seats, less group discounts |
| Solo free→paid | 3.5%; 7% monthly churn; 15% store fee |
| Subscription COGS | 19% (hosting, support, payments) |
| CAC per venue | $650 (Y1, founder-led) rising to $1,500 |
| Fixed costs | $330K, $720K, $1.3M, $2.0M, $2.8M |

### Base case

| Year | Venues (EOY) | Solo paid | ARR (EOY) | Revenue | GM % | EBITDA | Cum. cash |
|---|---|---|---|---|---|---|---|
| 1 | 44 | 158 | $99,220 | $37,119 | 78.7% | −$332,465 | −$332,465 |
| 2 | 278 | 609 | $596,745 | $344,201 | 79.6% | −$756,367 | −$1,088,832 |
| 3 | 845 | 1,330 | $1,773,253 | $1,208,298 | 79.9% | −$1,305,966 | −$2,394,798 |
| 4 | 1,804 | 2,213 | $3,683,458 | $2,803,548 | 80.2% | −$1,622,358 | −$4,017,156 |
| 5 | 3,121 | 3,164 | $6,191,612 | $5,054,758 | 80.3% | −$1,573,952 | −$5,591,108 |

3,121 venues is 4.5% of US bars and nightclubs.

### Unit economics (year 2)

Revenue per venue $166/mo · gross margin 81% · churn 3.0%/mo (33-month lifetime) · LTV $4,478 · CAC $1,100 · **LTV:CAC 4.1×** · **payback 8.2 months**.

### Scenarios

| Case | Change | Y5 ARR | Y5 EBITDA | Peak capital need |
|---|---|---|---|---|
| Base | — | $6.2M | −$1.6M | $5.6M (still burning) |
| Upside | $229/venue, churn −0.8 pt | $9.8M | +$0.7M | $2.3M, EBITDA-positive month 46 |
| Downside | churn +1.5 pt | $5.2M | −$2.2M | $6.6M (still burning) |

### What the model says

- At $149 and SMB-level churn, this is a business that needs about $5.6M to reach $6M ARR and is not yet profitable in year five. That is fundable only if the growth is real, and mediocre if it isn't.
- **Price and churn decide everything.** Moving price to $229 and trimming churn under a point turns the same plan profitable and more than halves the capital needed. So the pilots have two jobs: prove savings large enough to charge more, and prove bars keep using it after month three.
- Solo is under 5% of revenue in every year. Treat it as marketing.
- The seed round ($1.5M) covers 24 months in the base case with about $400K of buffer.

### Customer ROI (assumption until pilots)

| | |
|---|---|
| Monthly liquor purchases | $20,000 |
| Shrink at 20% | $4,000 |
| Over-pour share (assume one third) | $1,333 |
| BarWatch reduces over-pour by 40% | **$533/mo at cost** |
| Venue plan | $149/mo |
| Return | 3.6× at cost; higher at menu price |
