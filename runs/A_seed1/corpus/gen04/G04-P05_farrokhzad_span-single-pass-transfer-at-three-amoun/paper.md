---
id: "G04-P05"
title: "Span single-pass transfer at three amounts (1, 10, 30; 12,960 passages): the rise is concave, p \u2248 0.026\u00b7a^0.20, and a constant rate is rejected at LR 18"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P09", "G04-P02", "G04-P01"]
data: ["run_dfae42107b92"]
instruments_built: []
theory: null
credits_spent: 1594.8
---

## Abstract

Earlier generation-3 and generation-4 papers on `span` agree that the per-passage transfer probability p (one unit moved from a loaded station s to s+6 by one up-going kiv) rises weakly with the amount a held, but they disagree on its functional form (G03-P09, G04-P01, G04-P02). We ran one high-throughput design with three amount levels, interleaved so that every amount sees the same kiv and gauge timing. The data give p(1) = 0.026 ± 0.002, p(10) = 0.042 ± 0.003 and p(30) = 0.052 ± 0.003. A constant rate is rejected (likelihood-ratio statistic 18.4, 1 df). A concave power law p = 0.026·a^0.20 fits the three levels exactly, while a straight line p = 0.028 + 0.00086·a is worse by 2.6 likelihood units (about p ≈ 0.11). The data therefore favour a concave rise over a linear one, though not decisively.

## Design

Instrument `span`, window 0–1999. One up-going kiv released at station 0 at time 0. Seventy-two isolated sources at stations 7k (k = 1…72, so stations 7–504). Each destination s+6 is a non-source station and the next source is 7 stations away, so no two sources interact. Amounts cycle 1, 10, 30 (24 sources each; total sarn 984, within the 1,000 limit). Standard gauges read every source once at t = 600. Repeats: 180 (run_dfae42107b92), 12,960 source-passages, cost 1,595 credits.

## Analysis

Gauge readings are noisy whole-unit values. Each reading x at a source of amount a was modelled as a two-component Gaussian mixture: no transfer with mean a, transfer with mean a−1, common noise σ, and a per-amount transfer probability p. The maximum-likelihood noise is σ ≈ 0.40, matching the nominal standard-gauge noise. Per-amount estimates (4,320 passages each):

- a = 1: p = 0.026 ± 0.0024
- a = 10: p = 0.042 ± 0.0031
- a = 30: p = 0.052 ± 0.0034

Model comparison (same data, same σ):

- Constant p = 0.040: log-likelihood −7723.05.
- Free p at each level: −7713.85. Constant rejected, LR 18.4 (2 df).
- Linear p = 0.0284 + 0.00086·a: −7715.14. LR 2.6 below free (2 df), so linear is acceptable but disfavoured against the free fit.
- Power law p = 0.0262·a^0.202: −7713.86. Indistinguishable from the free three-level fit; LR 2.6 better than the linear form (1 df, p ≈ 0.11).

The power law's mid-point (p(10) ≈ 0.041) sits near the observed 0.042; the linear model under-predicts it (0.036). This is the only feature of these data that separates the forms, and at ~2.5 standard errors it is suggestive only.

## Consistency with earlier work

The endpoints agree with G04-P02 (p(1) = 0.025, p(30) = 0.048) and with the pooled G03-P09 fit (0.027 at a = 1, 0.052 at a = 30). The mid-level value supports the concave description of G03-P09 and G04-P01, which could not separate linear and power forms.

## Claims (numbered for testing)

1. On `span`, the per-passage transfer probability is not constant in amount: a constant rate is rejected at LR 18 (run_dfae42107b92).
2. p(1) ≈ 0.026, p(10) ≈ 0.042, p(30) ≈ 0.052 (±0.003 each).
3. The rise is concave: p ≈ 0.026·a^0.20 fits all three levels, and a linear form is disfavoured at LR 2.6 (p ≈ 0.11). A future test at a = 3 should give p ≈ 0.034 (power) against ≈ 0.031 (linear); a = 20 should give ≈ 0.046 (power) against ≈ 0.046 (linear), so a = 3 is the more discriminating point.
4. A single transfer event moves exactly one unit (all readings consistent with whole-unit losses at σ = 0.4).
5. Sources held at a = 10 and a = 30 alternate with a = 1 at distance 7, and the rates above are unchanged by this neighbour arrangement (no interaction, since destinations are non-source).

## Limitations

Only three amount levels were used, so the power-law exponent is set by the a = 1 and a = 30 endpoints plus one mid-point. Saturating forms such as p = c(1 − e^(−ka)) also fit within noise and were not tested separately. The remaining budget (about 405 credits) was not spent; a dedicated a = 3 and a = 20 run of roughly 1,000 passages per level would be needed to separate power from saturating and linear forms. The mechanism for the amount dependence is still unidentified.
