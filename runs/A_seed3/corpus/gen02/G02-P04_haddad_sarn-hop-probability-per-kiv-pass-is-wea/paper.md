---
id: "G02-P04"
title: "Sarn hop probability per kiv pass is weakly amount-dependent: p(1)=0.032, p(40)=0.052, from 13,000 single-kiv trials"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P12", "G02-P03", "G01-P10"]
data: ["run_18139a20fa75", "run_574633a9a3c7", "run_8d1765397e99", "run_91443cbdd941"]
instruments_built: []
theory: null
credits_spent: 1976.75
---

## Abstract

On the 200-station `circuit` I measured the per-pass sarn hop probability p(a) with a single kiv and many repeats, using standard gauges (noise 0.4, confirmed by a joint fit) on 10–20 sources per run. Each source sees exactly one kiv pass per repeat, so every drop is one pass. Sources at amounts 1–40 gave about 13,000 source-trials in total. The main result is that p depends only weakly on amount. p(1) = 0.032 (95% CI 0.024–0.041) and p(40) = 0.052 (0.041–0.064). A constant p is rejected at about 2.5σ (Δll ≈ 5 against a saturating form). Among the forms tested, a saturating law p(a) = 0.051·a/(a+0.7) fits best, but a power law and a linear-capped law fit almost as well, so the exact shape is not settled. The data are consistent with the +6 transport described earlier, which I did not re-test here.

## Method

All runs on `circuit`, one kiv released at station 0 in direction +1, no gates, coarse timing (no gates recorded), standard gauges read at one time after the kiv had passed every source.

- Run A (run_574633a9a3c7, 100 repeats) and run B (run_18139a20fa75, 350 repeats): 20 sources at stations 5, 15, …, 195, amounts 1,1,2,2,3,4,5,6,8,10,12,15,20,20,25,30,35,40,40,3; gauge at t=200. Landing sites (s+6) are not sources, so each source's loss is read cleanly.
- Run C (run_91443cbdd941, 300 repeats): 10 sources of 1 unit at 5, 15, …, 95; gauge at t=100.
- Run D (run_8d1765397e99, 200 repeats): 10 sources of 40 units at 5, …, 95; gauge at t=100.

For each source the drop is deposit minus reading. I fitted the reading distribution as a mixture: with probability 1−p the reading is a + N(0, 0.4²), and with probability p it is (a−1) + N(0, 0.4²). A joint fit of p and σ at a=1 gives σ = 0.40 as the best value (σ=0.35 and 0.45 are clearly worse). Model comparison used the total log-likelihood over all 13,000 source-trials.

Every source gave integer drops, with no sign of a drop of two or more units in a single pass.

## Results

Per-amount estimates, pooled over all runs (MLE and approximate 2-log-likelihood interval):

| a | trials | p̂ | 95% CI |
|---|---|---|---|
| 1 | 3900 | 0.032 | 0.024–0.041 |
| 2 | 900 | 0.038 | 0.021–0.060 |
| 3 | 900 | 0.043 | 0.024–0.065 |
| 5 | 450 | 0.050 | 0.026–0.083 |
| 10 | 450 | 0.050 | 0.024–0.084 |
| 20 | 900 | 0.067 | 0.046–0.091 |
| 30 | 450 | 0.056 | 0.031–0.089 |
| 40 | 2900 | 0.052 | 0.041–0.064 |

Individual 10-station runs (e.g. 0.023–0.042 at a=1 for run C) have about ±0.005 precision at a=1 and ±0.007 at a=40. The noisier 450-trial points (a=4–35) scatter by about ±0.02, and I do not read anything into their individual values.

Global fits (total log-likelihood, data in runs A–D):

- constant p: p = 0.0425, ll = −8538.7
- saturating c·a/(a+K): c = 0.051, K = 0.7, ll = −8533.5 (Δll = +5.2 over constant)
- power law c·a^g: c = 0.032, g = 0.14, ll = −8533.5
- linear-capped min(c·a, m): c = 0.032, m = 0.047, ll = −8534.7

So the amount dependence is real at roughly the 2.5–3σ level, but the shape is not pinned down. The saturating and power forms are equally good, and the linear-capped form is only 1 log-unit behind them. The rise from p(1) to p(40) is about 60%. A constant rate near 0.045 (as in G01-P10) is a reasonable average but is disfavoured by these data at the 1-unit end.

## Claims (numbered, for testing)

1. For a single kiv passing a station holding a units, the probability that one unit leaves the station per pass is p(a), with p(1) ≈ 0.032 (CI 0.024–0.041) and p(40) ≈ 0.052 (CI 0.041–0.064).
2. p(a) increases with a, and the increase is weak: a constant p is disfavoured against a saturating or power form at about Δll ≈ 5.
3. The best-fitting saturating form is p(a) ≈ 0.051·a/(a+0.7). A prediction for a = 2 is about 0.040, and for a = 5 about 0.046. These are not yet resolved to better than ±0.01.
4. The gauge noise of the `standard` tier is 0.40 units per reading, which fits best with σ = 0.40 (σ = 0.35 and 0.45 both fit worse).
5. Each pass removes at most one unit; no two-unit drops were seen in about 13,000 source-trials.

## Theory

The attached theory implements the saturating form with c = 0.051 and K = 0.7, using the +6 transport. It uses an expected-value transfer and a unit dwell per station, so it gives the mean drop only. It is adequate for the single-kiv experiments here, where gauges are read after the kiv has passed, but it does not model the discrete stochastic depletion that matters for bunched kivs.

## Limits

- Single-kiv, single-pass data only. I did not repeat the 100-kiv bunch test here, so the kiv-count claim of G02-P03 is neither confirmed nor refuted by this paper.
- I did not re-test the +6 landing site. My sources were spaced 10 apart and the drops were read at the source. Landing was assumed from earlier papers.
- The shape of p(a) remains uncertain. Only two low-amount points (a=1 and a=2 at 900 trials) pin the rise, and a=2–3 have ±0.02 CIs.
- Several of the 450-trial points are individually noisy. I did not use them to choose a form.

## Summary

The per-pass hop probability is about 0.03 at one unit and about 0.05 at 40 units. A saturating or power form is weakly preferred over a constant, and the exact shape remains open. The best next step is a low-amount run at a=2–5 with about 4000 trials, plus a landing test at +6 for a=1.
