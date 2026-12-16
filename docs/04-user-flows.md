# User flows

Diagrams render on GitHub (Mermaid).

## 1. Making a drink (the core loop)

```mermaid
flowchart TD
    A[Guest orders a mojito] --> B[Bartender presses the watch button]
    B --> C[Says 'mojito']
    C --> D[Watch repeats: 'Mojito?']
    D -->|No| C
    D -->|Confirm| E[Step 1 on screen + light tick]
    E --> F{Step type}
    F -->|Action: muddle, ice, shake| G[Icon + one line of text]
    G -->|Tap| N
    G -->|Timed action| G2[Countdown, three taps when done] -->|Tap| N
    F -->|Pour| H[Screen: bottle name + target count]
    H --> I[Bartender tilts bottle. Watch detects tilt, starts count]
    I --> J{Reached target?}
    J -->|Yes| K[Two firm taps: STOP]
    K --> L[Bartender cuts. Watch records volume]
    J -->|Cut early| M[Screen: 'Short. Keep pouring'] --> I
    L --> N{More steps?}
    N -->|Yes| E
    N -->|No| O[Drink complete: time + pour accuracy]
    O --> P[Logged to venue: bartender, drink, pours, time]
    E -. Press and hold .-> R[Restart drink, counted as a restart]
    E -. Corner button .-> S[Full recipe as a list, jump to any step]
```

Notes:
- The recipe step tells the watch which bottle to expect, so the watch never has to identify a bottle. Optional NFC tags confirm it.
- Over-pours are recorded, not scolded. The screen turns red and says STOP; nothing else happens on the wrist.
- A mojito is a rum drink. The brief's example has Tito's in it; the starter menu uses rum, and a venue can change any spec.

## 2. Bartender sign-up (Solo)

```mermaid
flowchart TD
    A[Download phone app] --> B[Sign in with Apple / Google]
    B --> C[Which wrist is your pouring hand?]
    C --> D[Install watch app]
    D --> E[Calibration: pour water into a jigger three times]
    E --> F[First drill: 1.5 oz pour to the buzz]
    F --> G[Pick 3 drinks to learn]
    G --> H{Work at a bar?}
    H -->|Have a venue code| I[Join venue, get its menu and specs]
    H -->|No| J[Solo free: 12 cocktails + drills]
    J -. hits library limit .-> K[Upgrade to Solo Pro]
```

The pouring-hand question matters: the watch must be on the wrist that tilts the bottle. Many people wear a watch on the other one.

## 3. Manager sign-up and venue setup

```mermaid
flowchart TD
    A[Site or in-person pilot offer] --> B[Create venue: name, address, role]
    B --> C[Pick starting menu from library]
    C --> D[Set house pour sizes: 1.25 / 1.5 / 2 oz]
    D --> E[Add or edit drinks, e.g. house shots]
    E --> F[Enter bottles on hand, or import from inventory tool]
    F --> G[Invite bartenders by text: venue code]
    G --> H[Calibrate the house pourer type once]
    H --> I[30-day pilot starts. Baseline count recorded]
    I --> J[Day 30: second count + results report]
    J -->|Convert| K[Checkout]
    J -->|Not yet| L[Exit survey, keep data export]
```

## 4. Manager daily and weekly use

```mermaid
flowchart LR
    A[Open console] --> B[Tonight: drinks, accuracy, make time]
    B --> C[Team: leaderboard, trends per bartender]
    C --> D[Coach: share one number in pre-shift]
    A --> E[Inventory: estimate + low-stock alerts]
    E --> F[Add to distributor order]
    A --> G[Menu: add special, change spec, pull a drink]
    G --> H[Pushed to every watch next sync]
    E --> I[Weekly count entered] --> J[Estimate trued up, variance shown]
```

## 5. Checkout (e-commerce flow)

```mermaid
flowchart TD
    A[Pilot results page or pricing page] --> B[Choose plan: Venue monthly or annual]
    B --> C[Seats: 8 included, add extras]
    C --> D{Add Bar Kit?}
    D -->|Yes| E[Kit: calibrated pourers + NFC tags, shipping address]
    D -->|No| F
    E --> F[Payment: card or ACH via Stripe]
    F --> G[Order summary: today's charge, renewal date, cancel anytime]
    G --> H[Confirm]
    H --> I[Receipt by email, venue stays live with no interruption]
    I --> J[Kit ships, tracking link]
    H -. card fails .-> K[Retry, 7-day grace, venue stays live]
```

Solo Pro is bought through the App Store / Play Store in-app purchase, not this flow.

## 6. Low-stock alert

```mermaid
flowchart LR
    A[Pours deplete bottle estimate] --> B{Below par level?}
    B -->|Yes| C[Console alert + optional text to manager]
    C --> D[One tap: add to order list]
    D --> E[Export list or send to distributor portal]
```
