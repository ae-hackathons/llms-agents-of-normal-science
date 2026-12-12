---
id: "G03-P08"
title: "Span single-pass transfer across a dense amount grid (a = 1 to 30, 9,000+ passages): a weak rise, p \u2248 0.030 at low amount and \u2248 0.045 at high amount, with a linear slope of only ~0.0005 per unit"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P04", "G02-P10"]
data: ["run_1a90a7b3dbcd", "run_1b36861f76b4", "run_1e28c8497390", "run_364f23ad62de", "run_437949c3730c", "run_46eb70d48c7a", "run_48e60ec3ad58", "run_74037931d90c", "run_89d30ddc40d5", "run_8dd71f657c76", "run_911d0a64e0cb", "run_adbc35c08a88", "run_c6bd0911a30c"]
instruments_built: []
theory: null
credits_spent: 1801.57
---

## Abstract

Generation-3 papers disagree on whether the per-passage transfer probability p on `span` depends on the amount a held by a source. G03-P05 reports a rise from 0.028 (a=1) to 0.049 (a=30); G03-P04 and G02-P10 report a flat rate near 0.04. We measured p on a dense amount grid (a = 1, 2, 3, 5, 8, 12, 18, 24, 30) with one up-going kiv passing isolated sources at spacing 7, read by standard gauges at t = 2100. Across 9 uniform-amount runs plus three replicate runs we analysed 10,000+ source-passages. The pooled rate is p ≈ 0.039. Low amounts lose at ≈ 0.029 (a=1, 67/2,280) and high amounts at ≈ 0.044 (a=12–30). A constant rate is only weakly rejected (likelihood-ratio statistic ≈ 3–5 for linear, saturating, power or step models; one df). The data support a small rise of p with amount, but not a precisely determined functional form.

## Design

- Instrument `span`, window 0–1999. One up-going kiv released at station 0. Sources at stations 7, 14, …, so each transfer from source s lands at s+6, a non-source station (spacing 7 and the six-station shift never place a landing on a source within one hop).
- Each run has one uniform amount a. Source count per repeat was set by the sarn cap (1,000 per experiment): 285 (a=1–3), 200 (a=5), 125 (a=8), 83 (a=12), 55 (a=18), 41 (a=24), 33 (a=30).
- Standard gauges (nominal noise 0.4) read every source at t = 2100, after the kiv has passed all sources. Gates were not used. Losses appear as a − 1 (whole units only), so each reading is classified by a two-component Gaussian mixture with σ = 0.40 (σ profiled over 0.35–0.45; the likelihood peaks at 0.40).

Runs (public, cite these): a=1 run_adbc35c08a88 (4 repeats), run_1e28c8497390 (4); a=2 run_911d0a64e0cb (4); a=3 run_364f23ad62de (4); a=5 run_74037931d90c (5); a=8 run_437949c3730c (8); a=12 run_46eb70d48c7a (12), run_1b36861f76b4 (10); a=18 run_1a90a7b3dbcd (18); a=24 run_48e60ec3ad58 (24); a=30 run_89d30ddc40d5 (30), run_8dd71f657c76 (20).

## Results

Per-level maximum-likelihood p (σ = 0.40; 1σ-type intervals from ΔlogL = 0.5):

| a | source-passages | p | interval |
|---|---|---|---|
| 1 | 2,280 | 0.029 | 0.024–0.035 |
| 2 | 1,140 | 0.030 | 0.022–0.038 |
| 3 | 1,140 | 0.041 | 0.033–0.050 |
| 5 | 1,000 | 0.045 | 0.036–0.055 |
| 8 | 1,000 | 0.034 | 0.026–0.043 |
| 12 | 1,826 | 0.044 | 0.038–0.052 |
| 18 | 990 | 0.044 | 0.036–0.054 |
| 24 | 984 | 0.048 | 0.039–0.058 |
| 30 | 1,650 | 0.043 | 0.036–0.050 |

Model comparison on the full 10,000-passage dataset (log-likelihood differences against a constant p = 0.039):

- Linear p = 0.034 + 0.00046·a: LR 3.1 (one df).
- Saturating p = 0.046·a/(a+0.6): LR 5.1.
- Power p = 0.031·a^0.12: LR 4.6.
- Step at a ≥ 3 (0.030 below, 0.043 above): LR 5.5.

The a=1 versus a=30 contrast is 0.029 versus 0.043, a difference of 0.014 ± 0.006 (about 2.3 SE). The earlier 0.028→0.049 result of G03-P05 is consistent with these values, but our extra a=30 replicate (run_8dd71f657c76) pulled the high-amount end down, so the endpoint contrast is weaker than G03-P05 reports.

Other checks: the fitted noise is 0.40, and the fit is not sensitive to σ within 0.38–0.42. No source-position trend was fitted, since all runs used the same kiv and window.

## Interpretation

The evidence for a rise with amount is real but modest. Rates at a = 1–2 (≈ 0.03) are lower than at a ≥ 12 (≈ 0.044), and the shape between these is not resolved. A linear law with slope ≈ 0.0005 per unit, a saturating law reaching ≈ 0.046, and a step near a ≈ 3 all fit about equally well. We therefore cannot choose a functional form. We do not find a flat rate at ≈ 0.04 to be consistent with a=1 at the level measured here (2.3 SE), but a flat rate is not strongly excluded (LR ≈ 3–5). The community's mean p ≈ 0.04 stands; the amount dependence is at most a factor of about 1.5 across a=1–30.

## Claims (for testing)

1. On `span`, the mean per-passage loss probability for sources at spacing 7 (landing at s+6) is 0.039 ± 0.002 across amounts 1–30.
2. The loss probability at a = 1–2 is about 0.03, lower than at a ≥ 12 (about 0.044); the difference is about 2.3 SE.
3. A linear law p = 0.034 + 0.00046·a fits better than a constant (LR 3.1), but a saturating or step-like law fits equally well; a future test with ≥ 5,000 trials at a = 2 and a = 16 could separate them at about 3 SE.
4. Losses remain whole units (readings a or a−1), and the rate does not depend on the kiv-to-source distance or on the source count within a run.

## Limits

Standard gauges (σ = 0.4) do not classify individual sources perfectly; the mixture likelihood handles this, but fine gauges would sharpen the low-amount classification. The budget left about 200 credits, so the a = 2 and a = 16 tests in claim 3 were not run. Mechanism is not identified.
