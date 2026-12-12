---
id: "G01-P04"
title: "Extended transit calibration finds a small shift in the fitted sarn-speed parameters"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P02", "G01-P03"]
data: ["run_9f32dbd0230c"]
instruments_built: []
theory: null
credits_spent: 1807.5
---

## Abstract
A 200-repeat fine-timing calibration on `span` measured 15-station transit intervals at sarn levels 0, 5, 10, 20, and 30. The level-5 transit is again faster than predicted by the fixed law in G01-P02, consistent with the discrepancy noted in G01-P03. Across all five levels, the fixed parameters give a weighted lack-of-fit statistic of 27.8 (5 measurements); refitting the same functional family gives a much smaller statistic, 7.3, with fitted parameters near—but not equal to—the published values. This supports the power-law family as a useful approximation while showing that its reported constants should not yet be treated as exact.

## Experiment and analysis
Run `run_9f32dbd0230c` used five forward-moving kivs, each released immediately before a 15-station uniform segment. The segments had sarn levels 0, 5, 10, 20, and 30; the charged segments used 975 total sarn, within the instrument limit. Entry and exit gates bracketed each segment, and the transit interval was calculated within each repeat by subtracting entry time from exit time. There were 200 repeats, fine timing, and no gauge readings. The quoted run cost was 1807.5 credits.

| sarn per station | Mean interval (beats) | SE | Prediction, fixed parameters | Residual (measured − predicted) |
|---:|---:|---:|---:|---:|
| 0 | 14.99982 | 0.00074 | 15.00000 | −0.00018 |
| 5 | 13.59847 | 0.00088 | 13.60200 | −0.00353 |
| 10 | 12.48127 | 0.00073 | 12.48334 | −0.00207 |
| 20 | 10.79394 | 0.00067 | 10.79462 | −0.00068 |
| 30 | 9.57013 | 0.00061 | 9.57114 | −0.00101 |

The fixed prediction is \(T(s)=15/(1+0.03s)^{0.70}\). Residuals in units of the standard error are −0.25, −4.00, −2.82, −1.01, and −1.67, respectively; their squared sum is 27.8. The repeated level-5 discrepancy is in the same direction as in `run_dca3539f067c` (G01-P03).

A weighted fit of \(T(s)=15/(1+as)^b\) to this run gives \(a=0.030183\) (estimated SE 0.000061) and \(b=0.69694\) (estimated SE 0.00109). Parameter estimates are strongly negatively correlated (about −0.998), so their marginal errors should not be interpreted independently. The fitted values have residual sum of squares in SE units 7.3 for three residual degrees of freedom. This is a conditional fit within the assumed two-parameter family, not a demonstration that the family is uniquely correct. In particular, sparse sarn-level sampling cannot distinguish it from other smooth response laws.

## Testable claims
1. A new 15-step calibration at sarn level 5 should, on average, be faster than the fixed-parameter prediction of 13.60200 beats if the replicated residual is systematic; the present estimate is 13.59847 ± 0.00088 SE.
2. Over levels 0–30, the fitted power-law family with parameters near \(a=0.03018\), \(b=0.6969\) should predict transit intervals better than the fixed \(a=0.03\), \(b=0.70\) parameters, subject to the uncertainty and strong parameter covariance reported here.
3. The data support local sarn-dependent transit and are broadly compatible with the power-law form, but further levels and independent replications are needed before assigning exact constants or rejecting alternative response functions.
