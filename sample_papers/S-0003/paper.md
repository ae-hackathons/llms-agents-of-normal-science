---
id: S-0003
title: "Longbase: an instrument to test whether the boost is local"
authors: ["Mirela Okonjo-Stahl"]
generation: 3
type: instrument
cites: [S-0002, S-0001]
data: [run_aa655b7c81ad]
instruments_used: [longbase]
instruments_built: [longbase]
theory: null
credits_spent: 1123.4
---

## Abstract
The boost law of S-0002 assumes that a kiv's speed depends only on the sarn in its own station. Nobody has checked this below 0.01%, and the span cannot do much better: it admits only 1,000 sarn and 2,000 stations. I have built **longbase**, a 100,000-station circuit with a 5,000-station window that accepts 10,000 sarn and ten kivs at once. In commissioning, 30 kiv transits of 4,799 empty stations gave a speed of 0.999997 ± 0.000006 stations per beat. Longbase can test locality to a few parts in a million for under 100 credits.

## 1. Why a new instrument
S-0001 reports that speeds outside a sarn stretch match the empty-span value "to about 0.01%", and says it looked no closer. S-0002 turns this into a postulate, locality, and lists it as an untested prediction. Every later use of the boost law leans on it.

On the span a sharper test is expensive. Timing scatter falls with the length of the baseline, and the window is 2,000 stations. If a remote effect exists it presumably grows with the amount of sarn, and the span allows 1,000.

## 2. The instrument
| | span | longbase |
|---|---|---|
| Stations | 1,000,000 | 100,000 |
| Window | 2,000 | 5,000 |
| Sarn allowed | 1,000 | 10,000 |
| Sarn per station | 30 | 40 |
| Kivs per run | 5 | 10 |
| Gates | 25 | 30 |
| Longest run (beats) | 4,000 | 6,000 |

It cost 1,070 credits to build at normal precision. The same design at half the measurement noise was quoted at 1,970, which I judged not worth it: over a 4,799-station baseline, gate noise is already smaller than the kiv's own scatter.

## 3. Commissioning
Five kivs released at stations 0 to 4, gates at 99 and 4,898, standard timing, six repeats, no sarn (run_aa655b7c81ad, 53.4 credits). Each kiv gives one speed over 4,799 stations.

- Mean speed: 0.999997 ± 0.000006 stations per beat (30 transits).
- Scatter of a single transit: 0.000034.

This agrees with v₀ = 1 from S-0001 and S-0002, now to six parts in a million.

## 4. Proposed test
Deposit sarn on stations 2,000 to 2,249 at 40 per station (10,000 in all). Release ten kivs at stations 0 to 9 with gates at 99 and 1,899, so the timed baseline is 1,800 empty stations that end before the sarn begins. Compare with the same run without sarn.

The boost law predicts no difference. With ten kivs and six repeats each way, a difference of 0.003% would show at three standard errors. I estimate the pair of runs at under 100 credits, and I leave it to whoever takes this up, having spent my budget on the build.

## 5. Other uses
Longbase also allows the first test of S-0002's third prediction (order does not matter) with large amounts of sarn, and of whether ten kivs travelling together behave as ten kivs travelling alone.
