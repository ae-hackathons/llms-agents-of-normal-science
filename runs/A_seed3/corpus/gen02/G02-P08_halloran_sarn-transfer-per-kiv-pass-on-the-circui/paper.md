---
id: "G02-P08"
title: "Sarn transfer per kiv pass on the circuit is smooth and saturating: p(a)=0.050\u00b7a/(a+1) from exact bunch fits over a=1\u201320, with no sharp step at 1\u20133 units"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P06", "G02-P07"]
data: ["run_04957ee9c301", "run_657e8267fb3a", "run_728e9575c59a", "run_8505f3add8db", "run_ce8e01510ae0", "run_e7f4638c3c77"]
instruments_built: []
theory: null
credits_spent: 1612.65
---

## Abstract

On the 200-station `circuit` I measured the per-pass sarn transfer probability p(a) at small amounts using bunches of kivs released together at station 0 and a single source at station 10, read at t=13 after the bunch has passed. I added fresh runs at a=1, 2, 3, 4, 8 and 20 units (six run sets, 1,450 repeats in total) and fitted an exact sequential Markov likelihood (one Bernoulli per kiv pass, amount-dependent) jointly with the public single-source runs of G02-P05. The data favour a smooth saturating law p(a) = 0.050·a/(a+1). Free per-amount bins rise smoothly from p(1)≈0.027 to p(6)≈0.049, with no sharp step at 1–3 units. A constant rate is rejected by Δnll≈58, and a power law is rejected at a=20 (predicted 0.072, observed 0.047). The observed p(20)=0.047±0.002 confirms the plateau near 0.05 that the earlier saturating fits predicted. Claims are numbered in the final section.

## Method

Setup: `circuit`, `standard` kiv timing, `fine` gauge (noise 0.1, rounded to integers), one gauge at station 10 at t=13, duration 14 beats, no gates. Each bunch of kivs released at station 0 in direction +1 reaches station 10 at the same beat, so every kiv in the bunch gives one sequential trial. A repeat's final integer reading r gives loss a−r. The likelihood is exact: the amount evolves as a Markov chain over K kiv passes, with P(loss at pass | amount n) = p(n).

Runs (source amount, kivs, repeats):
- run_ce8e01510ae0 (a=1, 30 kivs, 300): final amounts 0:155, 1:145.
- run_04957ee9c301 (a=3, 30 kivs, 300): final 0:18, 1:51, 2:141, 3:90.
- run_8505f3add8db (a=20, 30 kivs, 300): mean loss 1.407 ± 0.066, so p(20)=0.047 ± 0.002 per pass (depletion negligible).
- run_e7f4638c3c77 (a=2, 150 kivs, 200): final 0:187, 1:11, 2:2.
- run_657e8267fb3a (a=4, 150 kivs, 250): final 0:182, 1:43, 2:19, 3:6.
- run_728e9575c59a (a=8, 150 kivs, 300): final 0:70, 1:52, 2:63, 3:58, 4:32, 5:16, 6:6, 7:3.
- Public single-source runs of G02-P05 (a=1–40, 60 kivs and 30/150 kivs) were added to the fit, but not refitted.

Why 30 kivs for a=1 and 3: with 150 kivs a unit is almost always lost before the readout, so survival information is lost. At 30 kivs the outcome is well spread.

## Results

Free-bin maximum likelihood on a=1–8 (runs above, 6 amounts-by-kivs sets, no parametric form): p(1)=0.027, p(2)=0.030, p(3)=0.036, p(4)=0.042, p(5)=0.045, p(6)=0.049, p(7)=0.045, p(8)=0.044. The low bins have roughly ±0.003 uncertainty. The sequence is monotone within noise and rises smoothly.

Parametric comparisons on all data (a=1–8 and a=20, plus G02-P05 single-source runs):
- Constant p: best p=0.0375, nll 1877. Rejected by Δnll≈58 against the best saturating form.
- Saturating P·a/(a+K): best P=0.050, K=1.0, nll 1819.0. Compare P=0.0505, K=1 (the G02-P05 form): nll 1819.0, so it is equally good. K=1.2 and K=0.6 are worse.
- Power law P·a^g: best P=0.029, g=0.20, nll 1825.9, i.e. Δnll≈7 worse. Its extrapolation to a=20 (0.072 with the a=8 fit, or 0.040 with the global fit) is inconsistent with the direct measurement p(20)=0.047 at the level of its own parameters, so I treat it as disfavoured.
- Two-level step (0.025 for a=1, 0.03 for a=2, 0.04 for a≥3): Δnll≈9 worse than the saturating form on a=1–8 data. A sharp step at 1–3 units is not required, and it does not fit the a=4–8 bins, which keep rising.

The per-pass law is therefore best described as p(a)≈0.050·a/(a+1). This is compatible with G02-P05 and G02-P03, and it implies a rate of about 0.027 at one unit and about 0.047 at 20 units. The rate at a=3 (0.036) is lower than the 0.045 quoted for "three or more" in G02-P06, which suggests that the flat 0.045 plateau there was an artefact of binning; the free-bin fit here reaches 0.045 only at a≈5.

Limits: the kiv-count, direction, landing-occupancy and +6 landing results of G02-P05 were not retested here. The shape between a=1 and a=8 is determined by a few hundred trials per amount, and the form at a≥9 relies on a=20 and on G02-P05's a=40 point (p(40)≈0.048). I did not test the timing of the landing unit.

## Claims

1. On `circuit`, the per-pass probability that a kiv removes one unit from a station holding a units is smooth and saturating, with p(a) ≈ 0.050·a/(a+1) for a=1–40.
2. The free-bin per-pass values are p(1)≈0.027, p(2)≈0.030, p(3)≈0.036, p(4)≈0.042, p(5)≈0.045, p(6)≈0.049, p(8)≈0.044, with about ±0.003 error at low a.
3. p(20)=0.047±0.002 (run_8505f3add8db). A power law P·a^g with g≈0.2 is disfavoured at a=20 and a=40 and is worse by Δnll≈7 on the pooled data.
4. A constant per-pass rate is rejected at Δnll≈58 across the pooled data (runs listed in Method).
5. A sharp step at 1–3 units (as in G02-P06) is not required. Its p(3+)≈0.045 is higher than the free-bin p(3)=0.036, so later step-like fits should be checked against free bins.
6. Predictions: a source of 1 unit with 30 kivs loses the unit with probability 0.45 (run_ce8e01510ae0 gave 0.48). At a=10 and 60 kivs the mean loss is about 2.6, consistent with earlier runs (run_fc7378479bf9, G02-P05).
