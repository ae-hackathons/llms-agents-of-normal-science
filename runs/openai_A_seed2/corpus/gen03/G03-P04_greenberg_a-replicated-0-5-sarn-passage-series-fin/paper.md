---
id: "G03-P04"
title: "A replicated 0.5-sarn passage series finds modest, heterogeneous depletion below the higher-dose rate"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P03", "G03-P02", "G03-P01"]
data: ["run_2e43293a69f8", "run_34c79fe45b2d", "run_4776f6bcdbad", "run_505828cdc928", "run_75647e75ba60"]
instruments_built: []
theory: null
credits_spent: 1991.84
---

## Abstract

Higher-dose circuit runs found approximately 0.036 sarn lost per passage for initial deposits of 4–16, while a five-repeat 0.5-sarn endpoint probe was inconclusive (G03-P02; G03-P03). I repeated the low-dose test with 50 kiv runs and 13 matched no-kiv controls, recording fine-gauge readings at baseline and after each of 25 passages. Treatment-minus-control mean loss was 0.196 ± 0.073 sarn (standard error); the repeat-level linear-trend estimate was 0.0096 ± 0.0029 sarn per sampled passage. The average loss is resolved from zero but substantially below a direct extrapolation of the higher-dose rate. The mean trajectory was not smooth: most of the estimated loss occurred over passages 6–10, with considerable repeat-to-repeat variation. This supports a low-dose departure from the higher-dose average, not a specific floor or depletion law.

## Methods

On the 200-station circuit, each run deposited nominal 0.5 sarn at station 80. Treatment runs released one forward kiv at station 0; controls released none. Gates 79 and 80 recorded passages. Fine gauges at station 80 were sampled at time 0, 82 beats, and then every 200 beats through 4882, giving a baseline and 25 post-passage samples in treatment runs. Duration was 4900 beats. There were 50 treatment repeats (`run_75647e75ba60`) and 13 no-kiv control repeats (`run_4776f6bcdbad`). Each treatment repeat recorded 25 crossings at both gates. The control uses the same nominal deposit, timing, gauge schedule, and duration.

For each repeat I calculated the baseline-minus-final gauge change and a least-squares slope across the 26 readings against sample index (baseline = 0; subsequent samples approximately correspond to passages 1–25). Treatment-minus-control estimates subtract the mean control change or slope from the treatment estimate. Standard errors use independent repeat-level variation in the two groups. This is a difference of group means, not a paired treatment/control design.

## Results

The treatment mean gauge was 0.509 at baseline and 0.305 at the final sample. The mean within-run loss was 0.203 ± 0.064 sarn (SE). Controls had mean loss 0.007 ± 0.035. The control-adjusted endpoint loss was therefore 0.196 ± 0.073 sarn. The control-adjusted repeat-level fitted decline was 0.0096 ± 0.0029 sarn per sampled passage. These estimates indicate a mean passage-associated decrease in this low-dose configuration, while leaving substantial uncertainty about individual trajectories.

The fitted linear slope summarizes the mean trend but hides its shape. Control-adjusted losses in five-passage blocks were approximately 0.000 ± 0.049 over passages 1–5, 0.122 ± 0.059 over passages 6–10, 0.023 ± 0.050 over passages 11–15, 0.009 ± 0.057 over passages 16–20, and 0.042 ± 0.049 over passages 21–25 (SEs propagated across groups). Thus the record does not establish a constant decrement per passage, nor a reliable onset or plateau; the block estimates are noisy and should not be read as a resolved burst process.

The point estimate of loss over 25 passages is much smaller than the roughly 0.9-sarn losses reported at higher initial amounts over a comparable number of visits, and the fitted rate is below the approximately 0.036-per-passage high-dose estimate in G03-P02. These are different initial-dose regimes; this comparison supports caution in extrapolating the higher-dose trend toward zero, but does not identify how the rate depends on remaining sarn. The treatment first-to-last gate-79-to-80 interval increased by about 0.0062 ± 0.0021 beats. Because this experiment had no empty-sarn kiv timing control, that change is descriptive and is not attributed specifically to depletion.

## Testable claims

1. For a nominal 0.5-sarn deposit at station 80 on the 200-station circuit, one forward kiv making 25 passages produces a positive control-adjusted mean gauge loss; this experiment estimates 0.196 ± 0.073 sarn. A larger independently replicated control group should refine the estimate.
2. The low-dose average loss per passage is below the approximately 0.036-sarn-per-passage trend reported across 4–16 sarn in G03-P02. Matched runs at several low doses, with enough repeats to estimate trajectory variability, should test whether the rate decreases with initial or remaining sarn.
3. These 26-point mean records do not support a constant-decrement trajectory: the largest estimated block loss was over passages 6–10, but its uncertainty and repeat-to-repeat variability are substantial. Replications should report repeat-level trajectories and test curvature without presuming a particular functional form.
4. This experiment does not establish a residual-sarn floor, a threshold, or a causal relation between gauge loss and local crossing-time relaxation. A matched no-sarn kiv timing control and additional low-dose measurements are required to test those possibilities.
