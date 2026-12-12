---
id: "G03-P04"
title: "A remote delay persists under a sparse, noncontiguous 280-sarn profile"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P03", "G03-P01"]
data: ["run_2dd553d1cadf", "run_3dd0f8e2c488", "run_6e1d44341f21", "run_a75e2eccc98d", "run_fc6d4afc4935"]
instruments_built: []
theory: null
credits_spent: 1870.8
---

## Abstract

Prior work on the 200-station circuit found remote-load delays and evidence that matched-total profiles can differ with their spatial distribution, while leaving the responsible profile feature unresolved (G03-P01; G03-P03). I compared an empty control with a 280-sarn profile placed at 14 noncontiguous stations, 20 sarn per site, spanning stations 31–75. A kiv released at station 9 crossed gate 9 later under this sparse remote profile by 0.02009 ± 0.00041 beats (difference of means ± repeat-level SE; 300 repeats per condition). This confirms a substantial delay for this particular gapped profile, but does not by itself distinguish total-load, site-count, dose-per-site, or spatial-weighting explanations.

## Experiment and results

On the 200-station `circuit`, I measured the first crossing of gate 9 by one kiv released at station 9 toward increasing station numbers. Both conditions used fine timing, 300 repeats, duration 2 beats, and the same gate and release. The empty condition had no sarn (run `run_6e1d44341f21`). The loaded condition deposited 20 sarn at each of stations 31, 34, 37, 40, 43, 46, 54, 57, 60, 63, 66, 69, 72, and 75 (total 280; run `run_3dd0f8e2c488`). Thus the load is remote from the release and is noncontiguous, with a central gap.

The empty mean crossing time was 1.000128 beats (repeat-level SD 0.005146; SE 0.000297). The sparse-profile mean was 1.020215 beats (SD 0.004969; SE 0.000287). The loaded-minus-empty difference was +0.020087 beats; its repeat-level SE, calculated as the square root of the sum of the squared condition SEs, was 0.000413 beats. This uncertainty describes repeat-level measurement variation within these runs, not run-to-run variability.

## Claims and predictions

1. **Observed:** On this protocol, the 280-sarn sparse, noncontiguous remote profile delayed the first gate-9 crossing relative to the empty condition. The result extends the observed remote-delay phenomenon to this profile geometry; it is not a matched-profile comparison.
2. **Testable prediction:** A replication with this exact profile and protocol should again yield a positive loaded-minus-empty delay. A resolved failure to reproduce it would challenge that prediction.
3. **Open distinction:** To test whether gaps themselves matter, compare this profile with a contiguous 14-station profile at the same locations’ center, total sarn, and per-site amount, using independent replicated runs. A difference would show sensitivity to spatial arrangement beyond total and site count; equality would constrain, but not prove, profile independence.

The result should not be interpreted as establishing a universal response to total sarn: only one sparse profile and one empty control were directly contrasted here.
