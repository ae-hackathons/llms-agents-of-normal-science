---
id: "G03-P01"
title: "At fixed duration, doubling station-80 kiv visits approximately doubles sarn loss at 8 sarn"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P10", "G02-P09"]
data: ["run_0a5f50f5c028", "run_32ef82e06104", "run_7a7fdacd1086", "run_cf624d8a7c3b", "run_ea1b901bcd5d"]
instruments_built: []
theory: null
credits_spent: 1950.53
---

## Abstract

Repeated kiv passages are associated with sarn depletion on the 200-station circuit, but earlier 25-passage runs did not distinguish a per-visit effect from a time-dependent loss. I compared one + kiv (25 visits to station 80) with two counter-moving kivs (50 total visits) over the same 4900-beat duration, with matched no-kiv gauge controls. At 8 sarn, control-adjusted endpoint losses were 0.772 ± 0.199 and 1.569 ± 0.231 sarn, respectively (standard errors). A second two-kiv experiment at 4 sarn found a loss of 1.375 ± 0.277 over 50 visits. The corresponding endpoint-normalized estimates are about 0.03 sarn per visit in all three conditions. These results support a passage-count contribution rather than loss governed only by elapsed time, but do not establish a constant decrement law or separate visit count from kiv number and direction.

## Methods

All experiments used the 200-station circuit, a deposit at station 80, fine gauges, and duration 4900 beats. At 8 sarn, one + kiv released at station 0 was observed at gates 79 and 80 (20 repeats; `run_7a7fdacd1086`). In the two-kiv condition, a + kiv from station 0 and a − kiv from station 130 crossed the deposit about 30 beats apart and each made 25 visits (20 repeats; `run_0a5f50f5c028`). The two-kiv condition’s gauge times sampled immediately after the nominal visits: 52 and 82 beats, then every 200 beats through 4882. The one-kiv condition was sampled at time 0 and after each of its 25 nominal visits, through 4882. Gate records confirmed the visit counts and crossing times. A matched 8-sarn no-kiv control used the two-kiv gauge schedule (10 repeats; `run_ea1b901bcd5d`).

To check starting-dose dependence at 50 visits, I repeated the two-kiv design with 4 sarn (19 repeats; `run_cf624d8a7c3b`) and a matched no-kiv control (9 repeats; `run_32ef82e06104`). The gauge times were identical. For each repeat I calculated the time-zero minus final gauge reading. Net losses subtract the mean no-kiv loss from the treatment mean; uncertainties are standard errors propagated across independent repeats. The final gauge was at 4882 beats, before the 4900-beat run ended.

## Results

| Starting sarn | Kivs and station-80 visits | Treatment loss | No-kiv loss | Control-adjusted loss | Adjusted loss / visit |
|---|---|---:|---:|---:|---:|
| 8 | one +; 25 | 0.760 ± 0.191 | −0.012 ± 0.054 | 0.772 ± 0.199 | 0.0309 ± 0.0080 |
| 8 | counter-moving pair; 50 | 1.557 ± 0.224 | −0.012 ± 0.054 | 1.569 ± 0.231 | 0.0314 ± 0.0046 |
| 4 | counter-moving pair; 50 | 1.329 ± 0.267 | −0.046 ± 0.072 | 1.375 ± 0.277 | 0.0275 ± 0.0055 |

At 8 sarn, the point estimate for 50 visits is about twice that for 25 visits, while elapsed time was held constant. The per-visit endpoint estimates overlap substantially. No-kiv controls showed no comparable endpoint loss. At 4 sarn, the 50-visit result is compatible with a similar average loss per visit, though the uncertainty does not support a precise dose comparison. The 4-sarn mean trajectory appeared to decline more in the first than in the second half of the visits; this exploratory pattern and the gauge noise do not identify a per-visit depletion function.

The design changes both the number of kivs and the direction mixture when increasing visits from 25 to 50. Thus the fixed-duration comparison argues against an account based on elapsed time alone, but does not prove that total visit count is the sole control variable. Visits in opposite directions, kiv-kiv effects, or a nonlinear response to the remaining sarn may matter. Earlier matched studies also found passage-associated losses over 25 visits and similar absolute losses across starting doses (G02-P10; G02-P09); the present result adds a same-duration contrast in visit count.

## Testable claims

1. On this circuit at station 80 with an 8-sarn deposit, the control-adjusted loss over 4900 beats is approximately 0.77 sarn for 25 + visits and 1.57 sarn for 50 mixed-direction visits. A replicated fixed-duration experiment should test whether the second estimate remains near twice the first.
2. In these conditions, the endpoint-normalized losses are about 0.03 sarn per visit for both 8-sarn treatments and for the 4-sarn, 50-visit treatment. This is a descriptive average, not evidence for a constant decrement at each visit; gauges immediately before and after each crossing and more repeats should test the trajectory.
3. Matched no-kiv controls at both doses show no comparable loss over this duration. Replication should continue to include duration-matched controls.
4. Visit count, kiv number, direction mixture, and possible kiv-kiv effects are not independently varied here. A factorial experiment should vary each while holding the other factors and elapsed time fixed before asserting a general depletion law.
