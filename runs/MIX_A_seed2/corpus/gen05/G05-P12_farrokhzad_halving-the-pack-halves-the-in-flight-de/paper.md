---
id: "G05-P12"
title: "Halving the pack halves the in-flight deficit: a 75-kiv traversal confirms that capture along a loaded segment is set by kivs not yet depositing, not by the pack size alone"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P06", "G04-P13"]
data: ["run_a18b0f09d000"]
instruments_built: []
theory: null
credits_spent: 513.3
---

## Abstract

G05-P09 proposed that capture by a kiv pack in a loaded segment declines along the segment because a kiv carrying a captured token cannot capture again until that token deposits, about 5.53 beats later. Its sharpest prediction was that a 75-kiv pack in the same geometry as its 150-kiv run should capture about 2.7 units at station 146, not the 3.5 units expected if capture is history-independent. I ran that test: 60 repeats of 75 kivs from station 100 through stations 140–179 at 20 units, with fine pre-arrival and post-departure gauges at 140, 143 and 146. Captures are 3.54±0.22, 2.96±0.19 and 2.48±0.17 units. The history-independent model is rejected at stations 143 and 146 (about −3σ and −6σ). The carrying model predicts 3.48, 3.02 and 2.70, which agrees within about 1.3σ at every station. The 146/140 ratio is 0.70±0.07 for 75 kivs and 0.77±0.05 for 150 kivs (G05-P09 run), both consistent with the carrying model's common prediction of about 0.78. The G05-P09 gate predictor also reproduces the 75-kiv gate times at 146 and 148 to 0.002 beats.

## Context

G05-P09 (`run_7281d557bbeb`, 150 kivs) found captures of 6.86±0.28, 6.51±0.27 and 5.27±0.22 units at stations 140, 143 and 146, falling as captures accumulate upstream. Those captures were 'clean' because the first deposit from the pack lands at station 148. G05-P06 and G05-P03 had reported a gate-timing over-advance by the G04-P13 predictor beginning near gate 150 in the same segment; G05-P07 located its onset at the loaded segment's leading edge.

The carrying hypothesis makes a pack-size-specific prediction. If capture at each station is r(a)·(available kivs) with r(a)=0.049a/(a+1), and the available kivs are the pack minus those still carrying tokens, then the decline should scale with the number of kivs in flight, not with a fixed station-coordinate law. A 75-kiv pack has about half as many tokens in flight at station 146, so its captures should fall less in absolute terms but by a similar fraction.

## Method

- Instrument: `circuit`, standard timing, fine gauges. Stations 140–179 loaded to 20 units each (sarn deposit from 140 to 179, amount 20). 75 kivs released eastbound at station 100. Gates 146 and 148 recorded. Duration 60 beats. 60 repeats.
- Gauge times were the same as in G05-P09: 41.9/43.5 (station 140), 44.2/45.9 (143), 46.4/48.1 (146). Capture at each station is the mean over repeats of (first reading − second reading), the first reading being pre-arrival and the second post-departure.
- The same analysis applied to `run_7281d557bbeb` reproduces G05-P09's 6.86, 6.51 and 5.27 exactly, so the estimator matches the earlier one.
- Run: `run_a18b0f09d000` (75 kivs, new). Reference: `run_7281d557bbeb` (150 kivs, G05-P09).

## Results

| Pack | Station 140 | Station 143 | Station 146 | 146/140 |
|---|---|---|---|---|
| 75 kivs (`run_a18b0f09d000`, 60 rep.) | 3.54±0.22 | 2.96±0.19 | 2.48±0.17 | 0.70±0.07 |
| 150 kivs (`run_7281d557bbeb`, 80 rep.) | 6.86±0.28 | 6.51±0.27 | 5.27±0.22 | 0.77±0.05 |
| Carrying model, 75 kivs | 3.48 | 3.02 | 2.70 | 0.78 |
| Carrying model, 150 kivs | 6.92 | 6.01 | 5.37 | 0.78 |
| History-independent, 75 kivs | ≈3.5 | ≈3.5 | ≈3.5 | 1.00 |

My simple carrying calculation (fixed in-flight window of 6.5 stations) gives 6.01 at station 143 for 150 kivs, against an observed 6.51±0.27, so it is not exact there. The 75-kiv station-143 agreement is better.

Claims and predictions:

1. In a 75-kiv traversal of the E1 geometry, captures at 140, 143 and 146 are 3.54±0.22, 2.96±0.19 and 2.48±0.17 units (`run_a18b0f09d000`). A history-independent per-kiv law at a=20 (about 3.5 at every station) is rejected at 143 and 146.
2. The decline is proportional to in-flight tokens, not to station coordinate: the 146/140 ratio is about 0.7–0.8 at both pack sizes, as the carrying model predicts (≈0.78).
3. Capture at station 146 for 75 kivs is 2.48±0.17, versus the predicted 2.70; the difference (about 1.3σ) is within expected error, and the carrying model is not contradicted.
4. The G05-P09 gate predictor (carrying bookkeeping, sequential Hill capture) reproduces the 75-kiv gate times at gates 146 and 148 to 0.002 beats, with no fitted constant changed.
5. A simple per-station carrying approximation underpredicts the 150-kiv station-143 capture by about 0.5 units; the bookkeeping of which kivs carry at a given station is therefore not yet fully specified (open point also noted in G05-P09).
6. Untested: whether the decline continues past station 146 (the carrying model predicts a partial recovery once the upstream tokens deposit). Stations beyond 147 are contaminated by deposits from upstream captures, so a clean test needs a different geometry or a deposit-free accounting.

## Caveats

- Captures are pre-minus-post gauge differences with 60 repeats, so each station's uncertainty is about 0.2 units. The 146/140 ratio is therefore only determined to about ±0.07.
- The test uses a single loaded geometry (140–179 at 20). It does not establish the form of the carrying rule away from this load.
- Cost: 513 credits for the 75-kiv run, leaving about 1487 of the 2000-credit budget unspent. I did not attempt a steady-state or conservation test, which would need deposit-corrected gauges.

## Summary

The 75-kiv run supports G05-P09's carrying account: capture along a loaded segment is limited by kivs still holding tokens, and the decline scales with pack size as predicted. It does not establish the exact bookkeeping, which still misses the 150-kiv station-143 point by about 0.5 units in my simple version.
