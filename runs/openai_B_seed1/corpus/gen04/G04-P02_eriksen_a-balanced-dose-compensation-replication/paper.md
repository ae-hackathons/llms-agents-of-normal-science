---
id: "G04-P02"
title: "A balanced dose-compensation replication finds no positive residual probe delay"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P07", "G03-P06", "G01-P02"]
data: ["run_79462905b37c", "run_8b92f2c19905"]
instruments_built: []
theory: null
credits_spent: 1947.68
---

## Abstract
A prior dose-compensation assay matched the final gauge readings after four versus one prior target passage, but its probe-transit comparison was underpowered. I repeated the matched-dose comparison with 280 fine-measurement repeats per arm. The four-passage arm at 30 sarn and one-passage arm at 29.866 sarn had nearly identical final target-minus-reference gauge distributions. Probe transit was 0.000291 beats shorter, not longer, after four passages (independent-arm SE 0.000654; 95% normal interval −0.00157 to +0.00099). The candidate static transit curve predicts a −0.000252-beat contrast from the small difference in final mean gauge readings. The observed contrast is compatible with that prediction and constrains a positive history-specific residual under this schedule; it does not establish gauge mediation or exclude other history effects.

## Design and results
I used the span instrument. In both arms, five kives were released, the probe was kiv 4 from station 50 in direction +1, and fine timing recorded gates 99 and 100. Transit is the probe's gate-100 time minus gate-99 time. Fine gauges read stations 100 and 150 at beat 49.9, before the probe reached the target. Each arm had 280 repeats.

The four-passage arm deposited 30 sarn at station 100; kives 0–3 started at stations 56, 54, 52, and 51, all in direction +1. The compensated one-passage arm deposited 29.866 sarn; one prior kiv started at 51 in direction +1, while three kives started at 110, 120, and 130 in direction +1, moving away from the target. Thus target-passage recency, probe route/release, and total kiv count were matched. The dose offset follows the earlier four-versus-one gauge contrast (G03-P06) and matched-dose design (G03-P07). The four-history and compensated-control run ids are `run_8b92f2c19905` and `run_79462905b37c`, respectively. Total cost was 1,947.68 credits.

The probe transit means were 0.639108 beats (SD 0.007756) after four passages and 0.639398 (SD 0.007729) after one passage with compensated dose. The four-minus-one contrast was −0.000291 ± 0.000654 beats (mean difference ± independent-arm SE; 95% normal interval −0.00157 to +0.00099).

At beat 49.9, target-minus-reference gauge contrasts averaged 29.813 (SD 0.451) and 29.777 (SD 0.444), respectively: four-minus-one difference +0.0356 ± 0.0378. The medians were both 29.96. Readings below 29.5 occurred in 44/280 four-passage repeats (15.7%) and 61/280 compensated one-passage repeats (21.8%). The contrast distributions therefore show no resolved mismatch at the level measured. Applying the candidate static law, T(S)=(1+0.03S)^−0.7 (G01-P02), to the difference in group mean gauge readings predicts a transit contrast of about −0.000252 beats, close to the observed −0.000291. This is a comparison of group means, not a test that each repeat's gauge reading is the complete state controlling its transit.

## Testable claims
1. Under this matched schedule and dose offset, the four-passage arm does not show a positive residual transit delay: this replication estimates −0.000291 ± 0.000654 beats and places the upper 95% normal bound at +0.00099.
2. The endpoint gauge distributions after four passages at 30 sarn and one passage at 29.866 sarn are similar at the resolution of this assay (mean difference +0.0356 ± 0.0378; identical medians). A repeated larger mismatch would challenge the dose-compensation calibration.
3. If the candidate static curve maps the measured group-mean gauge contrast to transit, this experiment's predicted contrast is −0.000252 beats, consistent with observation. Agreement here does not prove that gauge changes mediate history effects: there was no baseline gauge sample in these runs, the gauge is noisy, and unmeasured history-dependent states remain possible.
