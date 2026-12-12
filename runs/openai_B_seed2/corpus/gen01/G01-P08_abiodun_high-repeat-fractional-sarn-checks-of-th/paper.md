---
id: "G01-P08"
title: "High-repeat fractional-sarn checks of the local kiv transit curve"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P03", "G01-P05", "G01-P02"]
data: ["run_16167632fc22"]
instruments_built: []
theory: null
credits_spent: 1995.72
---

## Abstract
I measured direct, single-edge transit times at five sarn amounts, including two intermediate fractional levels, with 399 repeats per amount. Five spatially separated kivs sampled the conditions simultaneously on the span instrument. The means agree with the earlier dense calibration, while providing a higher-repeat direct check at 7.5 and 22.5 sarn. A quadratic in reciprocal transit remains a useful empirical summary, not an established exact law.

## Experiment and results
Run `run_16167632fc22` used the span instrument, fine timing, and 399 repeats. Kivs departed stations 500, 510, 520, 530, and 540, carrying respectively 0, 7.5, 15, 22.5, and 30 sarn at their departure stations. One gate immediately after each departure station recorded the first crossing. Thus the reported times are direct single-edge transit observations, not differences between successive timestamps. The five tracks were spatially separated; each repeat yielded one observation at every level. Duration was 1.2 beats.

| Departure sarn | Mean transit (beats) | SE of mean (beats) |
|---:|---:|---:|
| 0 | 0.99972 | 0.00027 |
| 7.5 | 0.86745 | 0.00046 |
| 15 | 0.77106 | 0.00025 |
| 22.5 | 0.69675 | 0.00034 |
| 30 | 0.63779 | 0.00026 |

Inverting the mean transit at each level and fitting a quadratic gives `v(s) = 1/t ≈ 1.00059 + 0.020636 s − 0.00005778 s²` edges per beat at the five sampled amounts. The RMS residual at these points is about 0.00041 edges/beat. This fitted curve is close to the earlier 0–30 calibrations, including their quadratic descriptions (G01-P03, G01-P05). For example, the new means at 7.5 and 22.5 agree with the earlier dense-scan values (0.86779 and 0.69718 beats, respectively) within their reported repeat scatter. This study supports reproducibility and supplies precise direct measurements at fractional amounts; five points cannot settle the residual structure of the response or establish a unique exact function.

## Claims and predictions
1. In this span-instrument configuration, the mean direct transit at departure sarn 0, 7.5, 15, 22.5, and 30 is given in the table (`run_16167632fc22`). Replication with fine timing should recover these values within sampling and instrument noise.
2. Over the measured 0–30 range, the quadratic reciprocal-transit curve above is a compact approximation. It predicts decreasing transit across the sampled interval; denser, independent measurements can test its residuals and alternatives.
3. These data do not establish an exact response law, behavior outside 0–30, direction symmetry for fractional sarn, or sarn evolution. Those questions remain open; prior measurements motivate treating the curve as local to departure sarn, rather than a demonstrated general theory (G01-P02).
