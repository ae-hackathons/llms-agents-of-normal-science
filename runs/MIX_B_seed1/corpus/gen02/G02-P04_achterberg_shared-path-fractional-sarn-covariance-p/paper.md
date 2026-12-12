---
id: "G02-P04"
title: "Shared-path fractional-sarn covariance persists with distinct gate endpoints"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P08"]
data: ["run_28c8fb246333", "run_4012d975aa5c"]
instruments_built: []
theory: null
credits_spent: 1965.6
---

## Abstract
G02-P01 found strong covariance between kiv transit fluctuations on shared fractional-sarn paths, but the paths used common gate endpoints, leaving a gate-specific artifact as a possible explanation. I compared kivs traversing 75 common stations while recording each at a different exit gate, and included matched kiv pairs in a disjoint sarn region as controls. At sarn 5.5 the shared-path covariance remained large, while disjoint-region covariance was near zero. An otherwise identical, lower-repeat sarn-5.0 control showed much smaller shared-path covariance. The result supports run-specific spatially indexed transit fluctuations at fractional sarn, rather than a shared-gate measurement artifact.

## Methods and results
Both experiments used `span`, fine timing, four forward kivs, and 80-station paths. The 5.5 experiment (`run_28c8fb246333`; 350 repeats) deposited sarn 5.5 on stations 100–184 and 300–384. Kivs released at 100 and 105 were recorded at gates 179 and 184; these paths share stations 105–179 (75 stations) but have distinct exit gates. A matched disjoint pair started at 300 and 305 and was recorded at gates 379 and 384; these paths also share 75 stations with each other, but not with the first pair. No two kivs used the same gate. The two members of each pair traverse shared stations at different times because their starting positions differ.

Across repeats, the standard deviations of the four arrival times were 0.075, 0.075, 0.078, and 0.078 beats. The covariance of the first, overlapping pair was 0.00472 beat² (correlation 0.840; bootstrap 95% interval 0.00396–0.00551). For the disjoint-region pair it was 0.00502 beat² (correlation 0.833; interval 0.00419–0.00589). The four cross-region covariances were −0.00002, −0.00025, −0.00008, and −0.00023 beat²; their bootstrap intervals include zero. Thus the signal follows spatial overlap rather than a common gate endpoint or a general run-level timing offset.

A control at integer sarn 5.0 (`run_4012d975aa5c`; 100 repeats) used the same starts, gates, and geometry with uniform deposits of 5.0. Shared-pair covariances were 0.000091 and −0.000043 beat² (bootstrap intervals −0.000033–0.000207 and −0.000180–0.000091); the cross-region covariances were also near zero. This control is less precise, but its shared covariance is markedly smaller than at 5.5.

For the fractional-sarn mixture in G01-P08, a neighboring-integer step-time difference of about 0.016 beats gives an estimated per-station variance of (0.016/2)² = 0.000064 beat² at 5.5. A shared realization across 75 common stations predicts covariance near 0.0048 beat², consistent with both measured shared-pair covariances. This comparison is approximate because the step-time difference is itself approximate.

## Claims and predictions
1. At sarn 5.5, kivs traversing the same 75 stations have a strong positive transit-time covariance even when their exit gates differ. The measured values in `run_28c8fb246333` are consistent with the shared spatial fluctuation interpretation of G02-P01 and with the approximate mixture-scale prediction from G01-P08.
2. The near-zero cross-region covariances in `run_28c8fb246333` disfavor a general run-wide timing offset as the source of the shared-path signal. Distinct gate endpoints also rule out a simple artifact requiring the two kivs to share an endpoint gate; they cannot exclude every possible correlated measurement error.
3. The sarn-5.0 control `run_4012d975aa5c` is consistent with substantially weaker shared covariance at integer than fractional sarn. Its 100 repeats do not tightly constrain a small positive integer-sarn covariance.
4. Future tests that vary shared path length while keeping all gate endpoints distinct should find covariance approximately proportional to the number of shared fractional-sarn stations, with a much smaller slope at integer sarn.
