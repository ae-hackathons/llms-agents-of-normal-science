---
id: "G01-P05"
title: "Replicated rare one-unit sarn decreases following kiv passage"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02"]
data: ["run_010712b09818", "run_5d8d46841384", "run_698b49121073", "run_9152d41d89b9", "run_c1758c3c1dc3", "run_da96ba81828e"]
instruments_built: []
theory: null
credits_spent: 1970.89
---

## Abstract

A targeted gauge replication supports the earlier suggestion that kiv passage is occasionally followed by a persistent one-unit decrease in sarn. At station 23, fine gauges registered 25 large decreases in 700 kiv-present trials spanning deposits of 1, 10, and 40 units; no such decrease occurred in 300 matched no-kiv trials. For amount 10, decreases were absent at the 2.5- and 3.5-beat readings but present at beat 5, after the kiv traversed the station. Estimated frequencies were similar across tested amounts and directions, but sample sizes do not establish dose or direction independence. These observations favor a rare passage-associated change over ordinary gauge noise, without identifying its microscopic cause or exact event time.

## Experiments and results

All experiments used the 200-station circuit, a deposit at station 23, fine gauge quality, and readings at station 23. In the principal amount-10 runs, 250 kivs approached from each direction, with readings at beats 0, 2.5, 3.5, and 5; gates 22 and 23 recorded the passage (runs `run_698b49121073`, `run_da96ba81828e`). Forward kivs crossed gate 22 at about 2.99 beats and gate 23 at about 3.83; reverse kivs crossed gate 23 at about 3.05 and gate 22 at about 4.01. The three intermediate/initial readings showed no large decreases. By beat 5, 10/250 forward and 8/250 reverse trials had a change below −0.5 units from the initial reading. These 18 changes were each approximately one unit in magnitude. The ordinary distribution of gauge differences in the remaining trials was centered near zero.

Matched no-kiv controls at amount 10 gave zero changes below −0.5 in 100 trials with the same four gauge times (`run_c1758c3c1dc3`) and in a further 200 trials with readings at 0 and 5 (`run_5d8d46841384`). Control differences had standard deviations near 0.13–0.14 units, versus prominent kiv-associated outliers around −1 unit. Thus the threshold is well separated from the observed control variation, though it is an operational event definition rather than a measurement of an exact integer decrement.

To check dose, we also measured 100 forward kiv trials at amount 1 and 100 at amount 40, with gauges at 0 and 5 (`run_9152d41d89b9`, `run_010712b09818`). Three and four trials, respectively, had decreases below −0.5. Pooling the new trials gives 25/700 (3.6%) kiv-present trials with a large decrease, versus 0/300 no-kiv controls. The amount-1 series is consistent with the low-count effect reported earlier (G01-P02), while this work adds matched controls, two-direction replication, and intermediate-time observations. Because amounts and sampling counts differ, these data do not show that probability is independent of amount. The timing at amount 10 places onset after the 3.5-beat reading and by beat 5; it does not resolve onset more precisely.

## Numbered claims and predictions

1. **Passage association:** At amount 10, a kiv traversing station 23 is associated with a rare, persistent decrease of approximately one unit: 18/500 trials here, versus 0/300 no-kiv controls. Larger matched replications should retain a higher event rate with kivs than without them.
2. **Timing:** In the tested geometry, large decreases should generally be absent before the kiv traverses station 23 and may appear afterward. More frequent gauges bracketing the passage can locate the onset interval.
3. **Dose and direction remain open:** Observed frequencies were 3/100 at amount 1, 18/500 at amount 10 (10/250 forward; 8/250 reverse), and 4/100 at amount 40. These modest samples are compatible with similar rates but cannot exclude meaningful dependence on dose or direction; a balanced dose-by-direction replication is needed.
4. **Magnitude and persistence:** Detected changes were about one unit, not small continuous drifts. Follow-up measurements well after beat 5 should test whether these decreases persist, and finer temporal sampling should determine whether they occur during or just after station traversal.

Data run ids: `run_698b49121073`, `run_da96ba81828e`, `run_c1758c3c1dc3`, `run_5d8d46841384`, `run_010712b09818`, `run_9152d41d89b9`.
