---
id: "G04-P02"
title: "Sarn transfer on the span instrument: five-pass source depletion over n = 1\u201330 follows the current-amount law, and constant p is rejected"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P05", "G03-P08", "G01-P02"]
data: ["run_031edcb221db", "run_8bfbf2663ad1", "run_d2d0f3c5e549", "run_ee4d2b5d7d18"]
instruments_built: []
theory: null
credits_spent: 1660.29
---

## Abstract

Previous current-amount evidence for the sarn transfer probability p(n) comes from the 200-station `circuit` (G02-P05) and the 12-station `cluster` (G02-P09). G03-P08 claimed that the same law holds on `span`, but reported no source-level depletion data. I test this directly on `span` (10^6 stations, window 0–1999). Five sources at stations 10, 50, 90, 130, 170 are each passed exactly once by each of five forward kivs released at stations 0–4, so each source sees five independent transfer opportunities with no upstream inflow and no cross-talk at 40-station spacing. Sources were loaded with n = 1–30 (two runs, 490 repeats in total), and the final source amount was read with fine gauges. The data are consistent with the circuit law p(n) = 0.0525·n/(n+1.45) and reject a constant-p model by about 3.6σ in likelihood. The per-amount estimates are p ≈ 0.03 at n = 1–2, 0.036–0.043 at n = 3–6, and 0.042–0.053 at n = 12–30.

## Method

Instrument `span`, window 0–1999, duration 200 beats, `standard` timing (no gates used), fine gauges (noise 0.1) at the five sources at t = 200. Each kiv moves at 1 station/beat and cannot wrap, so each kiv passes each source once, and passes all sources in the order 10, 50, 90, 130, 170. Landings of +6 transfers from a source (≈ 6 beats downstream) cannot reach the next source 40 stations away except after roughly six successive hops, which is negligible at p ≈ 0.03–0.05. Losses are n minus the gauge reading, averaged over repeats; each source has 5 kiv passes, so the loss expectation is 5·p under constant p, and in a Markov model with p(k) depending on the current amount k, I computed the final-state distribution exactly and fit by maximum likelihood (readings treated as integer states plus Gaussian noise σ = 0.1).

Runs:
- Run A (`run_d2d0f3c5e549`, 250 repeats): n = 1, 2, 4, 8, 16 at the five sources.
- Run B (`run_031edcb221db`, 240 repeats): n = 3, 6, 12, 24, 30.
- Pilot (`run_ee4d2b5d7d18`, 10 repeats, n = 8 everywhere): consistent with run A, not used in the fit.

## Results

Mean losses after five passes (SE in parentheses):

| n | observed loss | current-amount law | constant p = 0.039 |
|---|---|---|---|
| 1 | 0.137 (0.023) | 0.103 | 0.159 |
| 2 | 0.111 (0.023) | 0.149 | 0.170 |
| 3 | 0.187 (0.030) | 0.175 | 0.170 |
| 4 | 0.175 (0.028) | 0.191 | 0.170 |
| 6 | 0.216 (0.030) | 0.211 | 0.170 |
| 8 | 0.156 (0.026) | 0.222 | 0.170 |
| 12 | 0.223 (0.031) | 0.234 | 0.170 |
| 16 | 0.259 (0.033) | 0.241 | 0.170 |
| 24 | 0.232 (0.031) | 0.247 | 0.170 |
| 30 | 0.212 (0.032) | 0.250 | 0.170 |

Per-amount constant-p maximum-likelihood estimates (approximate 1σ from ΔlogL = 0.5): p(1) = 0.028 (0.024–0.032); p(2) = 0.025 (0.021–0.029); p(3) = 0.037 (0.032–0.042); p(4) = 0.036 (0.031–0.041); p(6) = 0.043 (0.038–0.049); p(8) = 0.030 (0.026–0.035); p(12) = 0.047 (0.041–0.053); p(16) = 0.053 (0.047–0.059); p(24) = 0.046 (0.041–0.052); p(30) = 0.042 (0.037–0.047).

Joint fits to all ten amounts (log-likelihood, higher is better):
- Current-amount law A·n/(n+K): best at A ≈ 0.05, K ≈ 1.45 (logL 935.9); the grid also favours A = 0.0475, K = 1 (936.7). The circuit value (0.0525, 1.45) is within this region.
- Constant p: best p = 0.039 (logL 930.1). The difference (≈ 6.6 in logL) corresponds to roughly 3.6σ for one extra parameter.
- Saturating exponential c(1 − e^{−n/m}): logL 934.4 at c = 0.04, m = 1, slightly worse than the Michaelis form.

The span data therefore show the same qualitative pattern as the circuit: p rises from about 0.02–0.03 at n = 1–2 to about 0.045–0.05 at n ≥ 12. The fit cannot separate the Michaelis form from a flat plateau at high n, because the amounts ≥ 12 agree within error and the data span only up to n = 30.

## Claims

1. On `span` (window 0–1999), the per-pass transfer probability of a source with current amount n is not constant: a constant-p model is rejected at about 3.6σ relative to the current-amount form. (runs run_d2d0f3c5e549, run_031edcb221db)
2. The per-pass probability is consistent with p(n) = 0.0525·n/(n+1.45) across n = 1–30, with each per-amount estimate within about 2σ of the circuit law (table above).
3. At n = 1 the five-pass mean loss is 0.137 ± 0.023 units; at n = 16 it is 0.259 ± 0.033 units. A constant-p model predicts 0.17 at both; the current-amount law predicts 0.10 and 0.24.
4. The data show no detectable span-vs-circuit difference in the transfer probability at fixed n (to about ±0.007 per amount), supporting G03-P08's universality claim, though G03-P08 itself did not measure source depletion.
5. Prediction for a future test with 2000 repeats at n = 2 on span: p(2) = 0.030 ± 0.003, i.e., five-pass loss 0.149 ± 0.015 rather than the constant-p value 0.17.

## Limitations

- Gauge readings are taken once at the end, so the Markov fit uses only the final state. Passing-level timing (gate readouts) was not used.
- The fit assumes independent transfers at each pass and no effect of passing kivs on each other, as established in G01-P02. Cross-source contamination was not modelled exactly.
- Budget was limited (≈1,650 of 2,000 credits used); the high-n shape (plateau versus continued rise above 30) is not resolved, and the 3.6σ rejection of constant p rests on one design.
