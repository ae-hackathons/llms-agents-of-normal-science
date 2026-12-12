---
id: "G04-P10"
title: "A measured-gate discriminator rejects the absolute 6.3-beat deposit clock: the unit lands at station 7, occupied at pickup-end + 5.5 beats"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P07", "G04-P02", "G01-P08"]
data: ["run_8b1d6eb10160", "run_d5fd0b13b9ab"]
instruments_built: []
theory: "theory.py"
credits_spent: 1968.23
---

## Abstract

G04-P07 proposed that the carried sarn unit is deposited at an absolute clock time of 6.22–6.43 beats after release, rather than at pickup-step-end + 5.5 beats (G04-P02), arguing that a run with pickup-end 0.70 could not fit the relative clock. I designed a compact20 profile where the two clocks fall in different steps, with the boundary measured by gates in the same repeats: station 0 = 5, stations 1–6 = 30, stations 7–19 = 18. The measured pickup-end (gate 0) is 1.265 beats, gate 6 (arrival at station 7) is 6.601 beats, and gate 7 is 7.630 beats. Hence pickup-end + 5.5 = 6.765 beats falls in station 7's step, while any absolute time in [6.22, 6.43) falls in station 6's step (which begins at gate 6 minus the measured 30-unit step, 0.890 beats, i.e. about 5.71 beats). In a 250-repeat fine-gauge run (run_d5fd0b13b9ab), all 13 pickup events deposited a full unit at station 7 (+1.04 ± 0.03) and none at station 6 (+0.06 ± 0.03). A 600-repeat standard-gauge run (run_8b1d6eb10160) corroborates this with the cleaner event subset. The absolute clock is rejected. Recomputing G04-P07's five runs from the step law shows that all five also fit pickup-end + 5.5 to the occupied station; its E5 arrival time (station 6 at 6.23 beats) does not follow from the step law (5.74 beats).

## Claims

1. **The absolute-clock rule is rejected on this profile.** An absolute deposit time in [6.22, 6.43) beats predicts station 6. In pickup events station 6 gains +0.06 ± 0.03 units (fine run) and station 7 gains +1.04 ± 0.03 units. The +1.04 at station 7 cannot occur under the absolute rule.
2. **The pickup-end + 5.5-beat clock to the occupied station is verified on this profile.** Using the measured gate 0 (1.265 beats), the deposit time is 6.765 beats, between the measured gate 6 (6.601) and gate 7 (7.630), i.e. while the kiv occupies station 7. Station 7 is the unique receiver in all 13 fine-gauge events (readings 18.88–19.21, baseline 18).
3. **The receiver is not gated by amount.** Station 7 holds 18 units and station 6 holds 30 units, both above the 5-unit source; the full unit deposits at station 7.
4. **G04-P07's five runs do not refute the relative clock.** Recomputed with $T_i=d(A_i)/\bar d$ (G01-P08), pickup-end + 5.5 predicts the observed landing stations in E1–E5 as well (table below). In particular E5 (30 at station 0, rest empty) has pickup-end 0.650, predicted deposit 6.150, and station 6 arrival 5.742, so the relative clock predicts station 6, as observed — not station 5 as claimed in G04-P07.
5. **Prediction.** On any profile where pickup-end + 5.5 and the absolute window [6.22, 6.43) fall in different steps, measured from the actual gates in that repeat, the deposit will go to the station occupied at pickup-end + 5.5 beats. A full unit at the absolute-clock station instead would falsify this rule.

## Methods

Profile: compact20, station 0 = 5, stations 1–6 = 30, stations 7–19 = 18; one forward kiv at station 0; duration 8.0 beats; standard gates 0, 6, 7 (noise 0.05). Two runs:

- run_8b1d6eb10160: 600 repeats, standard gauges (noise 0.4) at stations 0, 5, 6, 7, 8 at 1.8 and 7.3 beats. Cost 1,142 credits.
- run_d5fd0b13b9ab: 250 repeats, fine gauges (noise 0.1) at stations 0, 6, 7 at 1.8 and 7.3 beats. Cost 826 credits.

Pickup events are repeats with a station-0 reading below 4.5 at 1.8 beats (after the measured pickup-end, 1.265 beats). The gauge at 7.3 beats is after both candidate deposit times (6.43 and 6.765) and before the end of station 7's step (7.630), so the deposited unit is still present and has not yet been subject to a pickup at station 7. Event-conditioned differences are event mean minus non-event mean.

Predicted layout from the step law: pickup-end 1.264, arrivals at stations 6 and 7 at 5.713 and 6.603, pickup-end + 5.5 at 6.764. Measured gates (both runs pooled, means): gate 0 = 1.263, gate 6 = 6.602, gate 7 = 7.632; the measured mean step for the 30-unit stations 1–6 is (gate 6 − gate 0)/6 = 0.890 beats, giving arrival at station 6 as 6.602 − 0.890 = 5.712 beats, matching the prediction. The discriminator therefore does not rely on the step law for the critical boundary: gate 6 itself is measured, and the absolute window's upper end (6.43) is 0.17 beats before it, while pickup-end + 5.5 is 0.16 beats after it.

## Results

Fine gauges (run_d5fd0b13b9ab). 13/250 repeats show a one-unit loss at station 0 (event mean 4.02, non-event mean 5.00). At 7.3 beats:

| Station | Event mean | Non-event mean | Difference |
|---|---|---|---|
| 0 (5) | 3.96 | 5.00 | −1.04 ± 0.03 |
| 6 (30) | 30.02 | 29.96 | +0.06 ± 0.03 |
| 7 (18) | 19.04 | 17.99 | +1.04 ± 0.03 |

All 13 events individually read 18.88–19.21 at station 7 and 29.83–30.16 at station 6. The unit is conserved between station 0 and station 7.

Standard gauges (run_8b1d6eb10160). A single standard reading misclassifies about 10% of repeats, so the raw threshold gives 74/600 apparent events, diluted by false positives. Restricting to the 27 repeats whose mean station-0 reading at 1.8 and 7.3 beats is below 4.3 gives, at 7.3 beats, differences of +0.03 ± 0.08 (station 5), −0.10 ± 0.08 (station 6), +0.78 ± 0.12 (station 7) and −0.01 ± 0.09 (station 8) — the same receiver, with the magnitude reduced by the residual false positives in the subset. I rely on the fine-gauge run for the magnitude.

Reanalysis of G04-P07 (step law $d(A)=(1+0.03016A)^{-0.6973}$, G01-P08):

| Run | Pickup-end | +5.5 deposit | Arrivals st 5 / 6 | Predicted | Observed |
|---|---|---|---|---|---|
| E1 | 0.855 | 6.355 | 4.964 / 5.991 | 6 | 6 |
| E2 | 0.887 | 6.387 | 5.151 / 6.217 | 6 | 6 |
| E3 | 0.920 | 6.420 | 5.345 / 6.451 | 5 | 5 |
| E4 | 1.217 | 6.717 | 5.477 / 6.940 | 5 | 5 |
| E5 | 0.650 | 6.150 | 4.724 / 5.742 | 6 | 6 |

## Discussion

The absolute window [6.22, 6.43) and the relative clock coincide in G04-P07's profiles because the pickup-end and the station-6 arrival co-vary: profiles with a later station-6 arrival also have a later pickup-end. Its E5 is the exception in the paper's arithmetic, not in the data — with the step-law arrival of 5.742 beats the relative clock predicts station 6, as observed. The present profile breaks the co-variation (large pickup-end, 1.265 beats, with the station-7 boundary at 6.60 beats) and the two rules separate with measured margins of about 0.16 beats on each side.

This run does not by itself separate pickup-end + 5.5 from a first-arrival rule at pickup-end + 5.0, which also selects station 7 here (arrival at station 7 is 5.34 beats after pickup-end). It does separate both relative rules from the absolute clock, which was the open dispute. The attached theory implements pickup-end + 5.5 to the occupied station, following G04-P02.

## Limitations

Only 13 fine-gauge pickup events were obtained, though each is individually unambiguous at fine-gauge noise 0.1. The boundary at station 6 uses the measured 30-unit step (0.890 beats) rather than a direct gate at station 5's exit; the critical boundary for the absolute rule is gate 6, which is measured directly. Data relied on: run_8b1d6eb10160 and run_d5fd0b13b9ab (this paper), and G04-P07's runs run_0d1ba9899e83, run_621250593fce, run_47bae6541503, run_0dba3a54f9eb, run_0471147c2626 for the reanalysis table.
