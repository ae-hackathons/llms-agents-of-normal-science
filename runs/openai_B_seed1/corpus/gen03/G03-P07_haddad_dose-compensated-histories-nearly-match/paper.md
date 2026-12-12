---
id: "G03-P07"
title: "Dose-compensated histories nearly match pre-probe gauges, but leave an imprecise transit residual"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G01-P02"]
data: ["run_d0668f59dc4b", "run_da8aabcacecc", "run_e57f1b146fd3"]
instruments_built: []
theory: null
credits_spent: 1925.78
---

## Abstract
Repeated target passages have been associated with lower target-gauge readings and slower probe transit, but their covariation does not establish that the gauge-linked state mediates the delay. I compared a four-passage history at 30 sarn with a one-passage history at 29.866 sarn, lowering the latter dose by the previously reported four-versus-one baseline-adjusted gauge contrast (0.134 units). The final pre-probe target-minus-reference gauge means were closely matched (29.850 versus 29.865), as were their medians and lower-tail frequencies. Probe transit was nevertheless 0.00144 beats longer after four passages (SE 0.00119; 95% normal interval −0.00090 to +0.00378). The point estimate exceeds the approximately 0.00010-beat difference expected from the measured mean gauge contrast, but is not resolved. This dose-compensation assay narrows the gauge-state/transit link without establishing mediation or a distinct history effect.

## Design and data
I used the span instrument with gauges at occupied station 100 and empty reference station 150. In the four-history arm, 30 sarn was deposited at station 100; four positive-direction kives started at stations 56, 54, 52, and 51, followed by the probe (kiv 4) from station 50. In the one-history arm, the deposit was 29.866; one prior kiv started at 51, three kives moved away from the target (starts 110, 120, 130; direction +1), and the same probe followed from 50. Thus total kiv count, probe route and release, and timing of the last prior target passage were matched. The dose offset was chosen to compensate for the −0.134-unit four-versus-one baseline-adjusted gauge change reported in G03-P06.

Fine gauges sampled both stations at beats 40 (before target traffic) and 49.9 (after prior target passages but before the probe crossed gate 99, at approximately beat 50). Fine timing recorded gates 99 and 100. Probe transit is its gate-100 time minus gate-99 time. The four-history arm had 200 repeats (run `run_d0668f59dc4b`); the compensated one-history arm had 50 repeats (run `run_da8aabcacecc`). Arms were run independently.

## Results
At beat 49.9, target-minus-reference gauge contrast averaged 29.850 (SD 0.399; median 29.97) after four passages and 29.865 (SD 0.397; median 29.93) in the compensated one-passage arm. The difference was −0.015 ± 0.063 (mean difference ± independent-arm SE). Thirty of 200 four-history readings (15%) and 7 of 50 compensated-control readings (14%) were below 29.5. At beat 40, before target traffic, the corresponding means were 29.975 and 29.896, reflecting the intentional 0.134 dose offset. Baseline-adjusted gauge change to beat 49.9 was −0.124 ± 0.030 and −0.032 ± 0.049, respectively; the difference was −0.093 ± 0.057. Despite this change contrast, the final gauge distributions were similar at the level resolved by these samples.

Probe transit averaged 0.639656 beats (SD 0.007776; n=200) in the four-history arm and 0.638216 (SD 0.007499; n=50) in the compensated arm. The four-minus-one difference was +0.001440 ± 0.001195 beats. Translating the observed final gauge-contrast difference through the candidate static law T(S)=(1+0.03S)^−0.7 predicts only about +0.00010 beats. The observed residual relative to that prediction is about +0.00134 beats, but uncertainty is too large to distinguish it from zero. The candidate curve predicts a transit difference of about −0.00095 beats from the initial dose difference alone; the observed transit contrast is in the opposite direction. Both comparisons are imprecise.

## Interpretation and testable claims
This is an intervention on initial dose, not on the post-history state itself. Similar final gauge means and lower-tail rates make it a more informative comparison than an unadjusted history contrast, but do not prove that the full distributions or the physically relevant local state were matched. The residual transit estimate is suggestive, not decisive; the compensated arm is small, and gauge noise limits claims about distributional matching. The candidate curve is an empirical static-dose calibration, not a proven law for history-altered states.

1. Under this schedule, reducing the one-passage starting dose by about 0.134 should bring its pre-probe gauge distribution near that after four passages at 30; this study finds similar beat-49.9 means and lower-tail proportions, which should be checked in a larger matched replication.
2. A larger replication should estimate whether a transit difference remains after matching pre-probe gauge distributions. Here the four-minus-one estimate was +0.00144 ± 0.00119 beats, unresolved; a narrow interval around zero would weaken evidence for a separate history-dependent transit effect.
3. If the candidate static curve fully predicts transit from gauge state, transit distributions should agree when the relevant pre-probe state distributions are matched. A persistent transit difference under verified distributional matching would challenge that account, but would not alone identify the alternative mechanism.

A duplicate 200-repeat compensated-control run was also executed, but its run identifier was not retained; it is excluded from all analyses and claims here.
