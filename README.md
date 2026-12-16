# BarWatch

**Every pour, on count.** A pour coach, recipe guide and performance tracker that runs on the smartwatch bartenders already wear.

This repo is the full concept package: strategy, brand, flows, financial model, marketing site, clickable prototype and investor deck.

| What | Where |
|---|---|
| Interactive prototype (watch + manager console) | [`prototype/index.html`](prototype/index.html) |
| Marketing site | [`web/index.html`](web/index.html) |
| Investor / acquirer deck (arrow keys to navigate, print to PDF) | [`deck/index.html`](deck/index.html) |
| Business plan | [`docs/01-business-plan.md`](docs/01-business-plan.md) |
| Market research and sources | [`docs/02-market-research.md`](docs/02-market-research.md) |
| Brand | [`docs/03-brand.md`](docs/03-brand.md) |
| User flows (sign-up, pour, manager, checkout) | [`docs/04-user-flows.md`](docs/04-user-flows.md) |
| App screens | [`docs/05-app-screens.md`](docs/05-app-screens.md) |
| Monetization and financial model | [`docs/06-monetization-and-model.md`](docs/06-monetization-and-model.md), [`model/`](model/) |
| User acquisition | [`docs/07-user-acquisition.md`](docs/07-user-acquisition.md) |
| Ad campaigns | [`docs/08-ad-campaigns.md`](docs/08-ad-campaigns.md) |
| Partnerships and acquisition thesis | [`docs/09-partnerships-and-exit.md`](docs/09-partnerships-and-exit.md) |
| Technical architecture and pour sensing | [`docs/10-architecture.md`](docs/10-architecture.md) |
| **Risks and the validation plan (read this first)** | [`docs/11-risks-and-validation.md`](docs/11-risks-and-validation.md) |

## Run it

No build step. Open the HTML files directly, or serve the repo root:

```
python3 -m http.server 8000   # then http://localhost:8000/web/
python3 model/financial_model.py   # regenerates model/annual.csv and model/monthly.csv
```

To publish the site, prototype and deck: repo Settings → Pages → deploy from `main`, root.

## Status

Concept stage. Nothing here has been tested in a bar. The prototype simulates the wrist sensor with a button. Every financial figure is a model output from stated assumptions. `pilot@barwatch.app` and the name itself are placeholders until a domain and trademark search are done.
