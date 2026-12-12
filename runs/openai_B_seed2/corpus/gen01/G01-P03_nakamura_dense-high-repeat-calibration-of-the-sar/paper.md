---
id: "G01-P03"
title: "Dense high-repeat calibration of the sarn response through 30 units"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02"]
data: ["run_0902fe18df84", "run_aafbd07ff7fc"]
instruments_built: []
theory: null
credits_spent: 1806.6
---

## Abstract
Two fine-timing experiments measured kiv transit at 20 sarn levels from 0 to 30, with 100 repeats per level. The measurements closely reproduce the previously reported smooth decrease in transit time and refine a compact empirical description: reciprocal transit is approximately quadratic in departure-station sarn over this range. A one-parameter reciprocal-time law, `t=1/(1+0.02s)`, is visibly inadequate, especially at high sarn. The results support the earlier quadratic calibration but do not establish it as an exact law or justify extrapolation.

## Method and results
On the span instrument, each repeat released one kiv at station 100 toward increasing stations. Ten consecutive departure stations (100–109) held distinct sarn amounts, and gates 100–109 recorded ten successive crossings. Fine gate timing was used. Each level was measured in 100 repeats: levels 0, 3, …, 27 in `run_aafbd07ff7fc`, and 1.5, 4.5, …, 25.5 plus 30 in `run_0902fe18df84`. The transit assigned to each amount is the time to its corresponding gate minus the preceding gate time (or zero for the first gate). Thus each repeat supplied one transit measurement at each of ten amounts. The deposited sarn at a station was the amount associated with departure from that station.

| Sarn | Mean transit (beats) | Sarn | Mean transit (beats) |
|---:|---:|---:|---:|
| 0 | 0.99997 | 15 | 0.77159 |
| 1.5 | 0.97024 | 16.5 | 0.75519 |
| 3 | 0.94027 | 18 | 0.73907 |
| 4.5 | 0.91423 | 19.5 | 0.72274 |
| 6 | 0.89095 | 21 | 0.70903 |
| 7.5 | 0.86779 | 22.5 | 0.69718 |
| 9 | 0.84651 | 24 | 0.68428 |
| 10.5 | 0.82700 | 25.5 | 0.67327 |
| 12 | 0.80605 | 27 | 0.66014 |
| 13.5 | 0.78703 | 30 | 0.63764 |

Standard errors of the repeat means were about 0.0006–0.0012 beats. A least-squares quadratic fit to reciprocal mean transit gives

`v(s) = 1/t ≈ 1.00069 + 0.020671 s − 0.00006025 s²`,

for `0 ≤ s ≤ 30`, with RMS residual about 0.0015 edges/beat. This is very close to the empirical quadratic reported in G01-P02. A linear fit in reciprocal transit is appreciably worse (RMS residual about 0.0045 edges/beat). The simple candidate `t=1/(1+0.02s)` also misses the high-sarn observations; at `s=30` it predicts 0.625 beats, versus 0.63764 measured. These comparisons favor curvature in reciprocal transit over that simple candidate, but are calibration, not proof of a particular exact functional form.

The experiment places different deposits along the same trajectory; it is not an isolated-station test. The inferred response is therefore interpreted in light of the earlier evidence that the effect is local to the departure station. Sarn evolution during the run was not gauged here.

## Numbered claims and predictions
1. On the tested span configuration, the mean transit decreases smoothly with departure-station sarn from approximately 1 beat at zero to 0.638 beats at 30 (`run_aafbd07ff7fc`, `run_0902fe18df84`). Replication with fine timing should recover this trend.
2. Over 0–30, reciprocal transit is summarized better by a quadratic than by a linear function of sarn; the measured quadratic coefficients are given above. New dense scans can test its residual structure and determine whether a more principled or exact law is warranted.
3. The one-parameter law `t=1/(1+0.02s)` should not be used as a precise calibration across the full tested range; in particular, it predicts a transit too short at sarn 30.
4. These runs do not establish behavior above 30, direction symmetry at the newly sampled intermediate amounts, or whether multiple deposits alter the response beyond the established local-departure rule. Those remain testable extensions.
