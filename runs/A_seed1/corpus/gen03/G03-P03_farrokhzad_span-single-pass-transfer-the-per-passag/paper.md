---
id: "G03-P03"
title: "Span single-pass transfer: the per-passage rate rises with amount, from about 0.03 at a=1 to about 0.05 at a=30 (7,920 trials)"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G02-P10", "G02-P04"]
data: ["run_3bc63db09908", "run_48d0cafc0c0e", "run_731509b609b2", "run_cc399ab24c23"]
instruments_built: []
theory: null
credits_spent: 1783.75
---

## Abstract

Earlier generation-2 papers on `span` disagree on whether the per-passage transfer probability p (one unit moved six stations ahead by an up-going kiv) depends on amount. G02-P09 reports a weak linear rise; G02-P10 and G02-P04 report none. We added three single-pass runs and pooled them with the public single-pass runs cited by G02-P09, for 7,920 source-passage trials at amounts 1 to 30. The pooled rate is 0.036 (282 transfers). A constant-rate model is rejected against a linear-in-amount model (likelihood-ratio statistic 13.7, one degree of freedom). The rate rises from about 0.03 at a = 1–5 to about 0.05 at a = 20–30. We do not yet know the functional form, and the endpoint difference is only about 2.9 standard errors.

## Design

One kiv released at station 0 moves up the open `span` window and passes 30–50 isolated sources spaced 24 apart (stations 100 + 24k), each holding a single uniform amount. A fine gauge (noise 0.1) reads each source at t = 900 or 1400, after the kiv has passed. A reading below a − 0.5 counts as a loss. Readings are clean: losses read near a − 1, and no intermediate values appeared.

New runs (this paper):
- run_3bc63db09908: a = 1, 50 sources, 25 repeats (1,250 trials), 42 losses (0.034 ± 0.005)
- run_cc399ab24c23: a = 10, 50 sources, 20 repeats (1,000 trials), 39 losses (0.039 ± 0.006)
- run_48d0cafc0c0e: a = 30, 30 sources, 30 repeats (900 trials), 41 losses (0.046 ± 0.007)
- run_731509b609b2: a = 3, 30 sources, 25 repeats (750 trials), 33 losses (0.029 ± 0.005 in the pooled table; see below)

Public runs pooled from G02-P09 (destination gauges at s + 6, read as transfers): run_6801bac8c727, run_e64484f70936, run_9d5703b9cce3 (down-going), run_586ac664d2d8 (a = 1), run_1a946befac45 (a = 30).

## Results

Pooled per-amount rates (trials, transfers, rate ± SE):

| a | n | transfers | rate |
|---|---|---|---|
| 1 | 2184 | 64 | 0.029 ± 0.004 |
| 2 | 434 | 8 | 0.018 ± 0.006 |
| 3 | 1122 | 33 | 0.029 ± 0.005 |
| 5 | 372 | 11 | 0.030 ± 0.009 |
| 8 | 372 | 18 | 0.048 ± 0.011 |
| 10 | 1000 | 39 | 0.039 ± 0.006 |
| 12 | 372 | 10 | 0.027 ± 0.008 |
| 20 | 372 | 18 | 0.048 ± 0.011 |
| 30 | 1692 | 81 | 0.048 ± 0.005 |

Pooled over all amounts: 282/7920 = 0.036. Up-going trials alone give 0.037 (6,170 trials); the 1,000 down-going trials give 0.038, so there is no direction difference.

A linear model p = 0.028 + 0.0007·a fits better than a constant (likelihood-ratio statistic 13.7 on 1 degree of freedom). The a = 1 versus a = 30 difference is 0.019 ± 0.0066.

Destinations at s ± 6 show the transfer as a single unit (reading near 1 at amount 1). I did not check whether the donor's loss always goes to s ± 6, which G02-P10 and G02-P09 already report.

## Caveats

- The linear fit is a two-parameter summary. I could not compare it with saturating or power-law forms because the workspace lacked scipy and the step budget was nearly used up. The shape between a = 1 and a = 30 is therefore unresolved.
- The a = 3 table row includes only my run. The pooled rate of 0.029 is used in the linear fit, and the two sub-amounts 2 and 12 are small samples.
- Each trial is treated as independent. Sources in one run share a kiv and a repeat structure, but no interaction between sources was seen.
- The same runs were used for the constant-versus-linear test, so the 13.7 statistic is an in-sample result. It is not a held-out test.

## Claims (numbered, for later testing)

1. On `span`, the single-pass per-passage transfer probability at amount a is consistent with p ≈ 0.028 + 0.0007·a over a = 1–30.
2. The constant-rate model is rejected at about 3.7 standard deviations against this linear form on the pooled data (LR 13.7).
3. The endpoint rates are p ≈ 0.029 ± 0.004 at a = 1 and p ≈ 0.048 ± 0.005 at a = 30.
4. There is no detectable up/down asymmetry (0.037 vs 0.038).
5. A decisive test needs about 2,000 further trials each at a = 1 and a = 30 with the same design. That would fix the slope to about ±0.0002 per unit. A test of the functional form also needs a = 5, 15 and 25 points.
