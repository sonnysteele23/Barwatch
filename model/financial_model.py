#!/usr/bin/env python3
"""BarWatch 5-year financial model. Every number here is an ASSUMPTION to be
replaced with pilot data. Run: python3 model/financial_model.py"""
import csv, os

MONTHS = 60
A = {
    # --- Venue plan ---
    "venue_price": 149.0,            # $/location/mo, includes 8 seats
    "extra_seat_rev": [18, 22, 27, 30, 32],   # avg $/venue/mo from extra seats, by year
    "group_discount_mix": [0.00, 0.03, 0.06, 0.09, 0.12],  # blended discount from multi-location deals
    "new_venues_start_month": 5,     # MVP + pilots before first paid venue
    "new_venues_per_month": [(2, 8), (12, 35), (40, 80), (85, 130), (135, 180)],  # (start,end) per year, linear ramp
    "venue_monthly_churn": [0.035, 0.030, 0.025, 0.022, 0.020],
    # --- Solo (individual bartender) plan ---
    "solo_price_net": 6.99 * 0.85,   # after 15% app-store fee
    "solo_free_adds": [(150, 900), (1000, 2500), (2600, 4500), (4600, 6500), (6600, 8500)],
    "solo_conv": 0.035,              # free -> paid
    "solo_monthly_churn": 0.07,
    # --- Bar Kit (calibrated pourers + NFC bottle tags), one-time ---
    "kit_price": 89.0, "kit_attach": 0.55, "kit_margin": 0.45,
    # --- Costs ---
    "sub_cogs_pct": 0.19,            # hosting, support, payments on subscription revenue
    "cac_per_venue": [650, 1100, 1350, 1450, 1500],
    "fixed_opex_year": [330_000, 720_000, 1_300_000, 2_000_000, 2_800_000],  # lean team, G&A, R&D, brand
}

def ramp(pair, m_in_year):
    s, e = pair
    return s + (e - s) * m_in_year / 11.0

def simulate(A):
    rows, venues, solo_paid, cash = [], 0.0, 0.0, 0.0
    trough = 0.0
    for m in range(1, MONTHS + 1):
        y, miy = (m - 1) // 12, (m - 1) % 12
        new_v = ramp(A["new_venues_per_month"][y], miy) if m >= A["new_venues_start_month"] else 0.0
        venues = venues * (1 - A["venue_monthly_churn"][y]) + new_v
        arpa = (A["venue_price"] + A["extra_seat_rev"][y]) * (1 - A["group_discount_mix"][y])
        venue_rev = venues * arpa
        new_free = ramp(A["solo_free_adds"][y], miy) if m >= 4 else 0.0
        solo_paid = solo_paid * (1 - A["solo_monthly_churn"]) + new_free * A["solo_conv"]
        solo_rev = solo_paid * A["solo_price_net"]
        kit_rev = new_v * A["kit_attach"] * A["kit_price"]
        sub_rev = venue_rev + solo_rev
        rev = sub_rev + kit_rev
        cogs = sub_rev * A["sub_cogs_pct"] + kit_rev * (1 - A["kit_margin"])
        cac = new_v * A["cac_per_venue"][y]
        fixed = A["fixed_opex_year"][y] / 12.0
        ebitda = rev - cogs - cac - fixed
        cash += ebitda
        trough = min(trough, cash)
        rows.append(dict(month=m, year=y + 1, new_venues=new_v, venues=venues, arpa=arpa,
                         solo_paid=solo_paid, venue_rev=venue_rev, solo_rev=solo_rev, kit_rev=kit_rev,
                         revenue=rev, cogs=cogs, cac=cac, fixed_opex=fixed, ebitda=ebitda, cum_cash=cash))
    return rows, trough

BASE = A
rows, trough = simulate(BASE)

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "monthly.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader()
    for r in rows: w.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})

annual = []
for y in range(1, 6):
    yr = [r for r in rows if r["year"] == y]; last = yr[-1]
    rev = sum(r["revenue"] for r in yr); cogs = sum(r["cogs"] for r in yr)
    annual.append(dict(year=y, venues_eoy=round(last["venues"]), solo_paid_eoy=round(last["solo_paid"]),
        arr_eoy=round((last["venue_rev"] + last["solo_rev"]) * 12), revenue=round(rev),
        gross_margin_pct=round(100 * (rev - cogs) / rev, 1), cac_spend=round(sum(r["cac"] for r in yr)),
        fixed_opex=round(sum(r["fixed_opex"] for r in yr)), ebitda=round(sum(r["ebitda"] for r in yr)),
        cum_cash_eoy=round(last["cum_cash"])))
with open(os.path.join(here, "annual.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(annual[0].keys())); w.writeheader(); w.writerows(annual)

print("| Year | Venues (EOY) | Solo paid | ARR (EOY) | Revenue | GM % | EBITDA | Cum. cash |")
print("|---|---|---|---|---|---|---|---|")
for a in annual:
    print(f"| {a['year']} | {a['venues_eoy']:,} | {a['solo_paid_eoy']:,} | ${a['arr_eoy']:,} | ${a['revenue']:,} | {a['gross_margin_pct']}% | ${a['ebitda']:,} | ${a['cum_cash_eoy']:,} |")
print(f"\nCash trough (max funding need before buffer): ${round(trough):,}")
be = next((r["month"] for r in rows if r["ebitda"] > 0), None)
print("First EBITDA-positive month:", be)
# Unit economics, year-2 steady state
arpa2 = (A["venue_price"] + A["extra_seat_rev"][1]) * (1 - A["group_discount_mix"][1])
gm = 1 - A["sub_cogs_pct"]; churn = A["venue_monthly_churn"][1]; cac = A["cac_per_venue"][1]
print(f"Y2 unit economics: ARPA ${arpa2:.0f}/mo, GM {gm:.0%}, churn {churn:.1%}/mo, lifetime {1/churn:.0f} mo, "
      f"LTV ${arpa2*gm/churn:,.0f}, CAC ${cac:,}, LTV:CAC {arpa2*gm/churn/cac:.1f}x, payback {cac/(arpa2*gm):.1f} mo")
# Share of US bars
print(f"Y5 venues as share of 70,015 US bars & nightclubs: {annual[-1]['venues_eoy']/70015:.1%}")

# --- Sensitivity: what the business looks like if pilots support a higher price and stickier product ---
import copy
UP = copy.deepcopy(BASE); UP["venue_price"] = 229.0
UP["venue_monthly_churn"] = [c - 0.008 for c in BASE["venue_monthly_churn"]]
r2, t2 = simulate(UP); l = r2[-1]
print(f"\nUpside case ($229/venue, churn -0.8pt): Y5 ARR ${(l['venue_rev']+l['solo_rev'])*12:,.0f}, "
      f"Y5 EBITDA ${sum(r['ebitda'] for r in r2 if r['year']==5):,.0f}, cash trough ${t2:,.0f}, "
      f"first EBITDA+ month {next((r['month'] for r in r2 if r['ebitda']>0), None)}")
DOWN = copy.deepcopy(BASE); DOWN["venue_monthly_churn"] = [c + 0.015 for c in BASE["venue_monthly_churn"]]
r3, t3 = simulate(DOWN); l = r3[-1]
print(f"Downside case (churn +1.5pt): Y5 ARR ${(l['venue_rev']+l['solo_rev'])*12:,.0f}, "
      f"Y5 EBITDA ${sum(r['ebitda'] for r in r3 if r['year']==5):,.0f}, cash trough ${t3:,.0f}")
m26 = rows[25]['cum_cash']; print(f"Base cumulative cash at month 18: ${rows[17]['cum_cash']:,.0f}; month 24: ${rows[23]['cum_cash']:,.0f}")
