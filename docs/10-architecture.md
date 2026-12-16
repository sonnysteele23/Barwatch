# Technical architecture

## System

```mermaid
flowchart LR
    W[Watch app<br/>watchOS · Wear OS] <-->|BLE / Wi-Fi| P[Phone companion]
    W -->|direct when on Wi-Fi/LTE| API
    P --> API[API]
    API --> DB[(Postgres)]
    API --> Q[Event stream<br/>pour events]
    Q --> AN[Analytics + inventory estimator]
    AN --> DB
    M[Manager web console] --> API
    API -.later.-> POS[POS integrations]
    API -.later.-> DIST[Distributor ordering]
```

| Layer | Choice | Why |
|---|---|---|
| Watch | Native Swift (watchOS) and Kotlin (Wear OS) | Sensor access, haptics and background runtime need native code |
| Phone | React Native or native; thin | Onboarding, calibration, library, account |
| Console | Web app (Next.js or similar) | Managers use a laptop in the office |
| Backend | One service + Postgres; pour events as an append-only table | Keep it boring until scale says otherwise |
| Offline | Watch caches the venue menu and queues events | Bar basements have no signal |

## Pour sensing

**What the watch can know:** the orientation of the wrist over time, from the accelerometer and gyroscope.

**What a free pour looks like:** the bartender rotates the bottle past horizontal and holds; liquid flows through a pour spout at a roughly constant rate; then a fast rotation back (the cut). Bartenders are trained to count time to hit a volume. BarWatch does the same count with a clock.

```
volume ≈ (t_cut − t_flow_start) × flow_rate(pourer, liquid)
```

### Detector, v1 (rules)

1. Sample device motion at 50–100 Hz while a drink is in progress.
2. Track the gravity vector relative to the watch. Enter `TILTED` when wrist roll passes a threshold and angular velocity settles.
3. Add a short flow-start delay (liquid takes a moment to reach the spout); calibrated per pourer.
4. Count time in `TILTED`. Fire the haptic slightly **before** the target so that reaction time lands the cut on target. Learn each bartender's reaction lag.
5. Exit on fast counter-rotation. Record duration, estimated volume, target, bottle (from the recipe step).

### v2 (learned)

Train a small on-device model on labeled pours (watch trace + scale-measured volume) to handle wrist styles, long pours, bounce cuts and double-bottle pours. The bench test produces the first dataset.

### Known sources of error

| Source | Mitigation |
|---|---|
| Pourer type and wear | Calibrate per venue; sell calibrated pourers in the Bar Kit |
| Liquid viscosity (liqueurs, syrups) | Per-bottle flow factor |
| Bottle nearly empty or freshly opened | Flow factor by estimated fill level |
| Watch on the non-pouring wrist | Ask at onboarding; detect and prompt |
| Two-handed pours | v2; until then log as unmeasured |
| Pours made outside a recipe | "Quick pour" mode: say the bottle, pour |
| Which bottle was picked up | Recipe context; optional NFC tag tap |

### Open technical questions for the bench test

- Accuracy vs. jigger: mean absolute error at 0.5, 1, 1.5, 2 oz, across 5+ people and 3 pourer types.
- Does the app stay active on the wrist for a 6–8 hour shift? What is battery drain with continuous motion sampling?
- Voice recognition of drink names in a loud bar; fallback is crown-scroll through favorites.
- Haptic perceptibility while shaking and moving.
- Water and sanitizer exposure over weeks.

## Inventory estimate

`on_hand = last_count − Σ estimated pours (+ deliveries)`. It drifts, because not every pour happens inside a recipe. So it is an *estimate between counts*: useful for reorder alerts and trend, trued up whenever the venue counts. Show the drift at each count; that number is itself useful to a manager.

## Data and privacy

- Bartenders are employees being measured. Venue terms must cover notice and consent; some states regulate employee monitoring and biometric data. Motion traces are probably not biometric identifiers, but get counsel to confirm before launch.
- Store derived pour events, not raw motion, after model training needs are met.
- Bartenders own their Solo history and can take their skill card to the next job. Venue data stays with the venue.
- No audio stored; voice is used for drink selection only.

## Build order

1. Sensor logger + scale rig (bench test)
2. watchOS recipe runner + pour timer
3. Event API + minimal console
4. Calibration flow
5. Wear OS
6. Inventory estimator
