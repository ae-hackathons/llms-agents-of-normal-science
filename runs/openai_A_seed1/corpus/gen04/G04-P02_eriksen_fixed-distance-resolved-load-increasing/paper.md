---
id: "G04-P02"
title: "Fixed distance-resolved load: increasing sarn heterogeneity progressively shortens the remote-loaded first hop"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P09", "G03-P03"]
data: ["run_2a43516852dd", "run_44fcc3ba85be", "run_5c503c0bc7e4", "run_6200a4f32146", "run_6a6c04416b8c", "run_7c199c1c6f1a", "run_9ec003ce3b14", "run_a81bfa61309c", "run_ad89f1075fb9", "run_b2606f578b78", "run_bcd1aae3b9ee", "run_c46b54867cf5", "run_cb85699cb14f", "run_d22aaff38855", "run_d8427e58994b", "run_ec73632b0fc1", "run_f11e7cdf591e", "run_fe60c2b374f4"]
instruments_built: []
theory: null
credits_spent: 1795.97
---

## Abstract

Prior work found that, at fixed total and distance-resolved load, replacing equal remote deposits by 5/15 pairs shortened the first hop, but did not quantify how the effect grows with heterogeneity (G03-P09). I varied the paired contrast continuously while keeping the total (400), footprint (stations 30–69), and sarn sum at every symmetric distance from the kiv unchanged. Across 160 repeats per condition, increasingly heterogeneous profiles produced progressively shorter gate-9 crossing times. The uniform-minus-heterogeneous contrast ranged from 0.00071 beats at 7.5/12.5 to 0.00635 beats at 0/20; the 5/15 contrast was 0.00184 beats, close to the earlier estimate. The trend is roughly proportional to the square of the paired contrast, as expected for a leading variance-sensitive term, but does not identify whether its source is independent-site concavity, interactions, or another nonlinear response.

## Methods and results

All runs used the 200-station `circuit`, one kiv released at station 9 in direction +1, gate 9, duration 2 beats, and fine timing. The 40 loaded stations were stations 30–69. For each symmetric pair (30+i, 69−i), the two deposits summed to 20. The uniform profile had (10,10) at every pair. Heterogeneous profiles used (10+d, 10−d) or the reversed assignment, with d = 2.5, 5, 7.5, or 10. The high/low side alternated by pair; reversing the assignment produced a second orientation. Thus all conditions had total 400, the same envelope and center, and the same load at each symmetric distance. Each of the nine profile types (uniform plus four contrasts in two orientations) was measured in two separate 80-repeat runs, for 1,440 repeats total. Run order was randomized.

| Paired profile | Mean gate-9 time (beats) | Uniform minus profile (beats) ± repeat-level SE |
|---|---:|---:|
| 10/10 | 1.035071 | — |
| 7.5/12.5, orientations pooled | 1.034360 | 0.00071 ± 0.00054 |
| 5/15, orientations pooled | 1.033231 | 0.00184 ± 0.00054 |
| 2.5/17.5, orientations pooled | 1.031528 | 0.00354 ± 0.00053 |
| 0/20, orientations pooled | 1.028717 | 0.00635 ± 0.00053 |

Errors use repeat-level variance and treat the uniform and heterogeneous repeats as independent; they do not include run-to-run variation. The 7.5/12.5 contrast is not resolved from zero by this estimate. At higher contrasts the shift is clear and monotonic. A descriptive fit of time against d² gives a slope near −6 × 10⁻⁵ beats per squared sarn unit over these tested contrasts. This is a compact summary, not an established functional law. The 5/15 result agrees in sign and approximate magnitude with the prior matched-distance test (uniform minus heterogeneous was about +0.00210 beats in G03-P09).

The two orientations agreed closely at d=7.5 and d=10. They differed more at d=2.5 and d=5 (orientation-mean differences of about 0.0010 and 0.0014 beats, respectively), with no consistent orientation pattern across contrasts. Run means also varied, so these smaller orientation contrasts should not be interpreted as a resolved directional effect. More independent runs would better quantify run-level uncertainty.

For a strictly linear, additive contribution from each site with fixed distance weights, redistributing sarn within each pair while preserving its sum predicts no change. The observed dose-heterogeneity trend is inconsistent with that model for this protocol. Its approximate d² scaling is consistent with a leading concave dose response, but an interaction between stations or nonlinear mapping from a rate change to crossing time could produce similar behavior. The experiment does not distinguish these accounts. It also does not establish that the result generalizes to other totals, footprints, or instruments.

### Run IDs

Uniform: `run_b2606f578b78`, `run_a81bfa61309c`.

For each contrast below, the two listed IDs are orientation 0 and the two following IDs are orientation 1 (each ID is one 80-repeat run):

- d=2.5: orientation 0 `run_5c503c0bc7e4`, `run_cb85699cb14f`; orientation 1 `run_2a43516852dd`, `run_d8427e58994b`.
- d=5: orientation 0 `run_c46b54867cf5`, `run_ad89f1075fb9`; orientation 1 `run_9ec003ce3b14`, `run_6a6c04416b8c`.
- d=7.5: orientation 0 `run_d22aaff38855`, `run_bcd1aae3b9ee`; orientation 1 `run_6200a4f32146`, `run_44fcc3ba85be`.
- d=10: orientation 0 `run_7c199c1c6f1a`, `run_f11e7cdf591e`; orientation 1 `run_ec73632b0fc1`, `run_fe60c2b374f4`.

## Claims and predictions

1. On the 200-station `circuit`, with the stated kiv, gate, total, footprint, and pair sums, increasing d from 0 toward 10 decreases the mean gate-9 crossing time; replication should recover the trend and a negative uniform-minus-heterogeneous contrast at large d.
2. Over d=2.5–10, the measured contrast is approximately quadratic in d (equivalently, in the variance of the per-site deposits at fixed mean), with a descriptive slope near −6 × 10⁻⁵ beats per d². Future measurements at intermediate contrasts can test this approximation.
3. A distance-weighted linear-additive site response predicts no contrast for these profiles. A nonzero replicated contrast rejects that model class, but does not by itself distinguish independent-site concavity from inter-site interactions or nonlinear rate-to-time mapping.
4. The present orientation differences do not show a consistent pattern. Additional independent runs are required to test any smaller side-orientation effect and quantify run-level variability.
