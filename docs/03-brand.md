# Brand

## Name and line

**BarWatch** — *Every pour, on count.*

The name says where it lives (the bar, the watch) and what a manager wants (someone watching the bar). The line borrows the bartender's own word: a free pour is a *count*.

Check before committing: trademark search in classes 9 and 42, the `.com` / `.app` domains, and the app store names. "Bar Watch" may already be in use in nightlife security; if so, alternates that keep the idea: **Fourcount**, **Cutline**, **Onpour**.

## Personality

A good bar back: fast, calm, on your side. Talks like someone who has worked a Saturday. Never corporate, never cute.

| Do | Don't |
|---|---|
| "Pour to the buzz." | "Leverage real-time pour analytics." |
| "Mia's heavy on tequila this week." | "Employee 4 has a negative variance." |
| "Short. Keep pouring." | "Insufficient volume detected." |

The product must read as a coach to bartenders. Words to avoid in anything a bartender sees: monitor, surveil, track, violation, mistake count. Use: count, on target, heavy, short, restart.

## Color

| Token | Hex | Use |
|---|---|---|
| Backbar | `#12100E` | Background. Watch faces are black; so are bars. |
| Walnut | `#1D1915` | Cards and raised surfaces |
| Rail | `#2B251F` | Borders |
| Cream | `#F5EDE0` | Text |
| Foam | `#B9AD9B` | Secondary text |
| Amber | `#F2A33A` | Brand, primary action, pour in progress |
| Lime | `#B7E36B` | On target, stop, success |
| Bitters | `#E2533B` | Over-pour, low stock |

Dark by default: bars are dim, OLED watch screens save battery on black, and a bright screen on a wrist is a distraction to guests. Color carries state on the watch, so amber, lime and bitters never mean anything else.

## Type

- **Bricolage Grotesque** (800 / 600) for headlines. Has some hand-lettered bar-sign character without being a costume.
- **Inter** for body.
- **JetBrains Mono** for every number: counts, ounces, seconds, money. Numbers are the product.

On the watch: nothing under 13pt, one idea per screen, readable at arm's length mid-reach.

## Logo

A rounded-square watch face in amber outline with a single hand at about the 1 o'clock tilt: the angle of a bottle mid-pour. Wordmark in Bricolage 800, tight tracking. CSS implementation in `assets/brand.css` (`.logo`).

## Haptic language

Haptics are part of the brand; a bartender should know the state without looking.

| Event | Pattern |
|---|---|
| Step advanced | one light tick |
| Pour target reached | two firm taps |
| Timer done (shake, stir) | three short taps |
| Restart | long-short-short |
| Drink complete | two soft taps |

## Imagery

Hands, wrists, bottles, bar rails, low light. Real working bars. No stock cocktails on white, no flair bartending, no neon "nightlife."
