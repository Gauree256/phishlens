# Design

## Principles
Answer first, reasons second, action third. Calm language. Colour is never the only signal.

## Screens
| Screen | Contents |
|---|---|
| Home / Scan | Two tabs: URL and Email. One input area, one button, "try an example" |
| Result | Score, band, top 5 reasons, what to do, link table for emails |
| How it works | Simple pipeline picture |
| Model card | Dataset, metrics, limitations, version and date |

## Result layout
```
HIGH RISK   86 / 100
[#################---]

Warning signs
  ! Brand name appears outside the real domain    (strong)
  ! Link asks you to verify your account          (medium)
  ! Address uses many hyphens                     (weak)

What to do
  Do not click. Open the official website yourself.

This is an automated estimate and can be wrong.
```

## Style
| Item | Value |
|---|---|
| Low / Suspicious / High | green #1B7F4B, amber #9A6700, red #B42318, each with icon and text |
| Font | System font |
| Width | Single column, max 720 px |

## States
Empty (show examples), loading ("Server may take a minute to wake up"), invalid input (say how to fix), server error, no strong warning signs.

## Reason writing
Say what was seen and why it matters. Good: "The link text shows one website but opens another." Bad: "feature_17 = 0.83".

## Extra screen idea
"Spot the signs" mode: the user guesses first, then sees the explanation. Good for the demo.
