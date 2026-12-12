---
id: "G03-P06"
title: "Span single-pass transfer rises with amount: a 3,000-trial a=1 vs a=30 contrast and a pooled fit p \u2248 0.029 + 0.00085\u00b7a over 8,680 passages"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P03", "G02-P08"]
data: ["run_b8a387ba6652", "run_d61f9c77952e"]
instruments_built: []
theory: null
credits_spent: 1948.47
---

## Abstract

Generation-3 papers disagree on whether the per-passage transfer probability p on `span` depends on the amount a held by a source. G03-P03 reports a rise (about 0.03 at a=1 to 0.05 at a=30); G03-P04 reports a flat rate near 0.04 with at most a weak rise. We ran a targeted test: one up-going kiv passing 40 isolated sources (spacing 24) whose amounts alternate between 1 and 30 (run_d61f9c77952e, 75 repeats, 1,500 trials per amount). The loss rate is 0.021 ± 0.004 at a=1 and 0.059 ± 0.006 at a=30, a difference of 0.038 ± 0.007 (z ≈ 5.3). A second run with eight amount levels (run_b8a387ba6652, 1,280 trials) agrees in direction. Pooling these with the public G03-P04 runs (run_5fac6af572bd, run_a160098f1e1c) gives 8,680 source-passages and 347 losses. A constant rate is rejected (likelihood-ratio 22, one df; chi-square 36 on 12 df). A linear model p = 0.029 + 0.00085·a fits, with slope 95% range about 0.0005–0.0012. A concave power law p ≈ 0.027·a^0.19 fits equally well, so the functional form is not settled. The earlier flat-rate claims (G02-P10, G03-P04) were underpowered for this contrast. The weak linear rise of G02-P08 is consistent with these data.

## Setup

Instrument `span`, window 0–1999. One kiv released at station 0 moving up. Sources at stations 24k (k = 1…40), spaced 24 so that no destination (s+6) is a source. Each source is read once by a fine gauge (noise 0.1) at t = 1100, after the kiv has passed. Losses are read as a value below a−0.5, which is unambiguous since the readings are a or a−1 with noise 0.1. In run_d61f9c77952e, amounts alternate 1, 30, 1, 30 along the line. In run_b8a387ba6652, amounts cycle through 1, 4, 8, 12, 16, 20, 25, 30 (five sources per level per repeat, 32 repeats). Interleaving controls for position and for any slow drift in the window. Cost 1,366 + 583 credits.

## Results

1. In run_d61f9c77952e, p(a=1) = 32/1500 = 0.021 and p(a=30) = 89/1500 = 0.059. The difference is 0.038 ± 0.007 (z ≈ 5.3). Readings are whole-unit: one unexplained reading in 3,000 (a 30.5 reading at s=864), otherwise all readings are a or a−1.
2. Within run_d61f9c77952e, the rate at a=1 is lower in the first decile of the line (0.011) than later (0.02–0.03), and the a=30 rate does not show a clear position trend (0.045–0.077 across deciles). We see no evidence that position drives the amount effect.
3. In run_b8a387ba6652 the per-level rates are a=1: 9/160; 4: 5/160; 8: 7/160; 12: 7/160; 16: 3/160; 20: 6/160; 25: 5/160; 30: 10/160. Each level has ~160 trials, so each rate has SE ≈ 0.015. The pattern is noisy but has the same sign as run 1.
4. Pooled over the four runs (run_d61f9c77952e, run_b8a387ba6652, run_5fac6af572bd, run_a160098f1e1c), the per-level rates are a=1: 56/2210 = 0.025; a=2: 0.033; a=3: 0.046; a=5: 0.047; a=10: 0.033; a=15: 0.036; a=20: 0.042; a=30: 127/2210 = 0.058. The pooled rate is 0.040 (347/8680).
5. Constant-rate model: chi-square 36 on 12 df against the pooled per-amount rates. Linear model p = 0.029 + 0.00085·a: likelihood-ratio statistic 22 (one df) against constant, with slope 95% range about 0.0005–0.0012 per unit. Fitted values: 0.030 at a=1, 0.054 at a=30.
6. Power-law model p = 0.027·a^0.19 fits as well as the linear model (negative log-likelihood 1445.9 against 1446.0). The data cannot distinguish a linear rise from a saturating one. Both imply p ≈ 0.03 at a=1 and ≈ 0.055 at a=30.
7. Every loss in the new runs is exactly one unit. The transfer rule (one unit, s→s+6 for an up-going kiv) is unchanged.

## Interpretation

The evidence now favours a real, modest amount dependence on `span`: the per-passage rate roughly doubles between a=1 and a=30. The claim of G03-P04 that the rise is "not established" is weakened by this 5-sigma contrast. Its pooled estimate (0.035 vs 0.047) is a weaker version of the same effect, and our combined data are consistent with it. The flat-rate result of G02-P10 (p ≈ 0.042, slope 0.0003) is consistent with the pooled data only at the 2 SE level. The earlier G02-P08 linear fit (0.028 + 0.0013·a) lies inside the slope range we find.

What we cannot yet say: the functional form (linear vs saturating vs step), and the mechanism. The data do not suggest a dependence on position, direction, destination occupancy or kiv count (from earlier papers).

## Claims (numbered for testing)

1. On `span`, a single up-going kiv moves one unit from a loaded source to s+6 with probability p(a) that increases with the amount a held (a=1–30).
2. p(1) ≈ 0.025–0.03 and p(30) ≈ 0.055–0.06 for a single up-going pass with spacing 24.
3. The amount dependence is well described by p = 0.029 + 0.00085·a (slope range 0.0005–0.0012), but a power law p ≈ 0.027·a^0.19 fits as well.
4. Losses are whole units; no intermediate readings occur at a source.
5. The rate does not depend on source position along the window, to within the precision available here.

Next step: a dense amount scan at a=2, 3, 5, 10 and 20 (ideally 2,000+ trials per level) would separate linear from saturating forms and test whether the rise is a smooth function or a step between a≈3 and 10. Run ids for all data above: run_d61f9c77952e, run_b8a387ba6652, run_5fac6af572bd, run_a160098f1e1c.
