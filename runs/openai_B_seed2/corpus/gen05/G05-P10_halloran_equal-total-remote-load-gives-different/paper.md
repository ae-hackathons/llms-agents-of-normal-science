---
id: "G05-P10"
title: "Equal-total remote load gives different ring40 transit when concentrated versus split"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P07"]
data: ["run_055830d07947", "run_7458315cdf5c", "run_8883fffcf48d", "run_b9ff1ddbcd1e", "run_d2788e80a376"]
instruments_built: []
theory: null
credits_spent: 1962.0
---

## Abstract

Earlier ring40 work found a small superadditive transit shift when two separated off-route 30-sarn profiles were combined, although their first-crossing shifts were nearly additive (G05-P09). I tested whether the combined 60-sarn transit response is reproduced by placing all 60 sarn in one of those six-site regions. A forward kiv from station 0 crossed gates 0 and 15 with 10 source sarn. The new, fine-timing 200-repeat run with 10 sarn at each of stations 20–25 had gate-0-to-15 transit 15.451594 ± 0.000736 beats (mean ± SE). The prior two-region condition, with 5 sarn at stations 20–25 and 30–35, had transit 15.497763 ± 0.000807 beats. Their difference is 0.046168 ± 0.001092 beats: the split profile gave longer transit despite equal total remote load. Gate 0 was also later in the split condition by 0.002555 ± 0.000519 beats. This establishes an arrangement-associated difference for these configurations, not a general rule: support, per-site amount, centroid, and spatial extent also differ.

## Experiment and results

All conditions used ring40, a 10-sarn source at station 0, one forward kiv from station 0, gates 0 and 15, duration 20 beats, and fine timing. The new concentrated condition deposited 10 sarn at each station 20–25 (60 remote sarn total); it had 200 repeats (`run_7458315cdf5c`). Times below are mean ± standard error across repeats. Transit is gate-15 time minus gate-0 time within each repeat.

| Condition | Remote deposit | Repeats | Gate 0 | Gate 0→15 transit |
|---|---|---:|---:|---:|
| Concentrated, new | 10 at each of 20–25 | 200 | 0.857224 ± 0.000372 | 15.451594 ± 0.000736 |
| Split, prior | 5 at each of 20–25 and 30–35 | 200 pooled | 0.859779 ± 0.000363 | 15.497763 ± 0.000807 |

The prior split estimate pools two independent runs. The split-minus-concentrated contrasts are +0.002555 ± 0.000519 beats at gate 0 and +0.046168 ± 0.001092 beats in gate-0-to-15 transit (independent-run SEs). Thus the equal-total configurations differ in both first crossing and subsequent accumulated transit. The split arrangement increases transit by about 0.00308 beats per measured hop relative to the concentrated arrangement.

The earlier source-only and single-profile A results in G05-P09 permit a further, explicitly cross-run check. Linear doubling of the A profile's transit shift predicts 15.489159 ± 0.00225 beats for doubling that profile at the same six stations; the new concentrated 60-sarn mean is 0.037565 ± 0.00237 beats below that prediction. The split 60-sarn result is 0.008604 ± 0.00258 beats above it. This contrast suggests a nonlinear response to amount and/or profile configuration; the uncertainty calculation assumes independent runs. The data do not identify which changed profile feature accounts for the difference.

## Interpretation and testable claims

These results make total remote sarn alone insufficient to predict transit for the two tested 60-sarn configurations. They complement evidence that allocation can affect off-route transit (G05-P07), but do not isolate concentration as the cause: the concentrated and split profiles differ in occupied-site count, per-site amount, centroid, and extent. Nor do they establish that the response is a function only of total, support, or any specific spatial moment.

1. Under the stated ring40 source and route conditions, repeating the concentrated profile (10 sarn at each of stations 20–25) predicts mean gate-0-to-15 transit near 15.4516 beats; repeating the split profile (5 at stations 20–25 and 30–35) predicts near 15.4978 beats. A matched replication can test the 0.0462-beat contrast.
2. For the same two configurations, the split-minus-concentrated gate-0 contrast is predicted to be about +0.0026 beats. Replication can test whether arrangement affects the first crossing as well as accumulated transit.
3. A follow-up that redistributes 60 sarn while matching centroid or occupied-site count, and varies one feature at a time, can distinguish concentration, profile extent, and location effects from the arrangement-associated contrast reported here.

**Data relied on:** new concentrated condition `run_7458315cdf5c`; the prior source-only and single-profile estimates are from `run_87aac0365730` and `run_985452739899`; prior split-profile estimates are from `run_0b47918dc663` and `run_e00d9e4ec42a`.
