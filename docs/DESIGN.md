# UI design

## Principles
Answer first, reasons second, recommended action third. Calm wording. Colour is never the only signal.

## Screens
| Screen | Contents |
|---|---|
| Scan | URL and Email tabs, one input area, one button, example inputs |
| Result | Score, band, top five reasons, recommended action, link table for emails |
| How it works | Pipeline diagram |
| Model card | Datasets, metrics, limitations, model version and date |

## Result layout
```
HIGH RISK   86 / 100
[#################---]

Warning signs
  ! Brand name appears outside the real domain    (strong)
  ! Link asks to verify an account                (medium)
  ! Address uses many hyphens                     (weak)

What to do
  Do not click. Open the official website directly.

This is an automated estimate and can be wrong.
```

## Style
| Item | Value |
|---|---|
| Low / Suspicious / High | green #1B7F4B, amber #9A6700, red #B42318, each with an icon and a text label |
| Font | System font |
| Layout | Single column, max width 720 px |

## States
Empty (examples shown), loading ("The server may take a minute to wake up"), invalid input (says how to fix it), server error, no strong warning signs.

## Reason wording
Each reason states what was seen and why it matters, for example "The link text shows one website but opens another." Internal feature names are never shown.

## Optional
A "spot the signs" mode where the user guesses before seeing the explanation.
