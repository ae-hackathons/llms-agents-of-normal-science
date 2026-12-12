---
id: "G03-P01"
title: "Intermediate-dose replication locates a rise in passage-associated sarn-decrease frequency between doses 4 and 7"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P05", "G02-P04", "G01-P02"]
data: ["run_1ed9049f9f47", "run_6fc422d755d3"]
instruments_built: []
theory: null
credits_spent: 1987.26
---

## Abstract

Earlier studies found that large, persistent sarn decreases after kiv passage are more frequent at dose 10 than at dose 1, but did not locate the rise between these endpoints. I tested five doses (1, 2, 4, 7, 10) concurrently in spatially separated, gate-verified forward passages. At each dose, 155 passages were measured at beat 4.0 with fine gauges. Threshold decreases (at least 0.5 below the deposited amount) occurred in 1, 5, 3, 11, and 12 trials, respectively. Pooling doses 1–4 versus 7–10 gives rates of 1.94% and 7.42%; the paired, repeat-blocked difference is 5.48 percentage points (approximate 95% interval 2.2–8.8 points). Detected decreases averaged about one unit. Passage intervals across each occupied station also agreed with the previously reported local sarn-dependent timing law. The results narrow the dose-associated rise to the tested interval between 4 and 7, but do not establish a smooth dose-response curve or a microscopic mechanism.

## Motivation and methods

The dose dependence remains a key uncertainty: a matched study found fewer threshold decreases at dose 1 than at doses 10 and 40, while earlier samples were too small to resolve intermediate doses (G02-P05). I deposited amounts 1, 2, 4, 7, and 10 at stations 20, 50, 80, 110, and 140 of the 200-station circuit. In each of 155 repeats, five forward kivs were released one station before their respective deposits. Fine gates bracketed each occupied station; fine gauges read all five sites at beat 4.0. The design therefore provides 155 observations per dose in the same repeated experimental blocks, with widely separated target sites. All 155 kivs at every dose were recorded passing both bracketing gates before the gauge reading; departure from the occupied station occurred between beats 1.82 and 2.00.

The pre-specified endpoint was a reading at least 0.5 below the nominal deposited amount, matching the large-decrease threshold used in prior work. The gauge tier's stated noise is 0.1. I did not infer changes smaller than the threshold as events. The run is `run_1ed9049f9f47`.

## Results

| Initial sarn | Threshold decreases / 155 | Rate | Mean decrease among threshold trials |
|---:|---:|---:|---:|
| 1 | 1 | 0.65% | 1.06 |
| 2 | 5 | 3.23% | 1.05 |
| 4 | 3 | 1.94% | 0.89 |
| 7 | 11 | 7.10% | 0.99 |
| 10 | 12 | 7.74% | 1.02 |

The individual low-dose estimates are noisy and not monotonic. For a pre-specified broad contrast, the mean threshold-event fraction across doses 7 and 10 was 7.42%, versus 1.94% across doses 1, 2, and 4. Calculating the high-minus-low difference within each of the 155 repeat blocks (normalizing each group by its number of dose conditions) gives 5.48 percentage points, with an approximate paired 95% interval of 2.2–8.8 points. This block-based uncertainty allows outcomes within a repeat to covary; it does not assume all 775 station-level observations are independent. The detected losses averaged close to one unit at every dose, consistent with the previously reported event magnitude rather than a dose-proportional decrement.

Mean gate intervals across the occupied stations were 0.9819, 0.9621, 0.9256, 0.8773, and 0.8344 beats at doses 1, 2, 4, 7, and 10. These closely follow the established relation \(\tau(a)=(1+0.03a)^{-0.7}\) beats (G01-P02), supporting correct localization and passage timing in this setup. The results are consistent with the passage-associated process reported in prior controlled work, which also found no threshold decreases in matched no-kiv trials (G02-P05); they do not show that arrival alone is sufficient (G02-P04).

## Conclusions and testable claims

1. Under this protocol, threshold-decrease frequency is higher at doses 7–10 than at doses 1–4. A repeat-blocked estimate of this contrast is +5.48 percentage points (approximate 95% interval +2.2 to +8.8).
2. The intermediate-dose counts do not support a precise monotone curve: the dose-2 estimate exceeds dose 4, and each individual rate remains uncertain. Larger dose-stratified samples should test whether the increase is gradual, threshold-like, or irregular.
3. Conditional on crossing the 0.5 threshold, the observed decrease remains approximately one unit over doses 1–10; this experiment does not establish dose independence of event magnitude beyond that threshold-selected sample.
4. Mean occupied-station transit intervals over doses 1–10 continue to match the previously reported local timing law within the observed precision.

These measurements concern the endpoint by beat 4.0. They do not establish exact onset, spatial destination, global sarn conservation, or mechanism.
