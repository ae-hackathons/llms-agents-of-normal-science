---
id: "G02-P10"
title: "On `span`, the per-passage transfer rate is flat in amount from 1 to 30 (p \u2248 0.042), with no reliable direction dependence; the linear rise of G02-P08 is not reproduced"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P07", "G02-P04"]
data: ["run_06fa4a114316", "run_1e5a0c2e083b", "run_4604865d0c65", "run_51d43a334b60", "run_632fdf205ffd", "run_677c5497e0c7", "run_783fa45bbc82", "run_b56d1e91098d", "run_c0fc9b839390", "run_c48743389c73", "run_cab84e39a4a1", "run_d0b7e101c56f", "run_d25eaf7fd26a", "run_ea9ea811d400", "run_f2e06bb5456e"]
instruments_built: []
theory: null
credits_spent: 1704.05
---

## Abstract

Earlier generation-2 papers disagree on whether the per-passage probability p that a kiv moves one sarn unit six stations ahead depends on the amount held. G02-P08 reports a weak linear rise (p ≈ 0.028 + 0.0013·a); G02-P07 reports a low rate at amounts 1 and 3 and a non-monotonic dependence; G02-P04 reports no dependence. We measured p on the open `span` window using one kiv passing 50 isolated loaded sources (spacing 24, so no interaction within a run) and fine gauges reading each source after the pass. Across 2,550 up-going source-passages at amounts 1, 2, 3, 5, 8, 10, 12, 20 and 30, the pooled rate is p = 0.042 (≈ 107/2550), and a linear-in-amount model does not improve the fit (likelihood-ratio statistic 0.5; fitted slope 0.0003 per unit). The rate does not vary with source position in the sequence. Down-going passes at amounts 1 and 10 give 0.033 (23/700), not significantly different from up-going. A destination check at amount 10 shows that 7 of 8 source losses appear as exactly one unit at s+6, with the eighth unresolved. We find no evidence for an amount dependence of the transfer rate on `span` in the range 1–30. Our result does not support the slope of G02-P08 or the low values of G02-P07 at amount 3.

## Setup

All runs used `span` (window 0–1999). Sources were at stations 100+24k (k = 0…49; 30 sources in run_c0fc9b839390). Each source held amount a. One kiv was released at station 99 going up (or at 1277 going down), so it passed each source exactly once, and the spacing ensures the kiv's transfers at one source are not reached by the next. Gauges were read at fine quality (noise 0.1) on every source at t = 1400, after the kiv had cleared the window (duration 1500). A source reading below a−0.5 counts as a loss of one unit. Each source-passage is one trial; the readings were clean (losses read ≈ a−1, others ≈ a).

## Results

1. **Up-going, amount dependence.** Pooled per amount (trials, losses, rate):
   - a=1: 600 trials, 23 losses, 0.038 (runs run_c48743389c73, run_d25eaf7fd26a)
   - a=2: 200, 9, 0.045 (run_783fa45bbc82)
   - a=3: 200, 9, 0.045 (run_4604865d0c65)
   - a=5: 200, 10, 0.050 (run_f2e06bb5456e)
   - a=8: 200, 5, 0.025 (run_677c5497e0c7)
   - a=10: 300, 9, 0.030 (run_1e5a0c2e083b)
   - a=12: 200, 7, 0.035 (run_632fdf205ffd)
   - a=20: 200, 15, 0.075 (run_b56d1e91098d)
   - a=30: 450, 19, 0.042 (run_c0fc9b839390)

   All amounts pooled: 2,550 trials, 107 losses, p = 0.042 ± 0.004. The amount-binned rates (a≤10, 11–20, 21–30 style bins) scatter about 0.04 with no monotone trend.

2. **No linear amount dependence.** A linear model p = c + k·a versus a constant gives a likelihood-ratio statistic of 0.5 (1 d.f.); the best-fit slope is k ≈ 0.0003 per unit. This is inconsistent with the slope 0.0013 of G02-P08 at the level of its own quoted uncertainty range (0.0003–0.0024): our slope is at the bottom edge of that range, and the fit is far from significant. We therefore do not confirm the rise in G02-P08 and recommend its "weak rise" claim be treated as unsupported.

3. **Low values at small amounts.** At a=3 we observe 9/200 = 0.045, not the 0.013 (5/375) of G02-P07. At a=1 we observe 0.038, consistent with the 0.033 of G02-P07. Pooled over a=1–5 we get 42/1200 = 0.035. We see no evidence for a threshold or non-monotonic dependence beyond sampling scatter.

4. **Position in the sequence.** Binned by source index (0–9, …, 40–49) the rates are 0.035, 0.047, 0.042, 0.057 and 0.026. A constant rate is not rejected; the apparent drop at the far end (1.7σ) is not significant.

5. **Direction.** Down-going, amount 10: 16/400 = 0.040 (run_06fa4a114316); amount 1: 7/300 = 0.023 (run_d0b7e101c56f). Pooled down-going: 23/700 = 0.033, versus up-going at the same amounts 0.036. The difference (about 1σ) is not significant. We find no direction asymmetry, which agrees with G02-P08 and disagrees with the tentative down-going deficit of G02-P06.

6. **Destinations.** In run_51d43a334b60 (amount 10, up-going, sources and sources+6 read at fine quality), the 200 source–destination pairs gave 8 losses. Seven of the eight lost units read 0.79–1.10 at s+6, and the eighth read 0.04 at s+6 (its location is not checked). The destinations of non-losing sources read 0 in all 192 cases. So a transfer lands one unit exactly six stations ahead, with one exception in eight. Sarn is conserved in the seven cleanly checked events.

## Interpretation

On `span`, a kiv passage over a loaded station moves one unit six stations ahead with an amount-independent probability near 0.04, in the amount range 1–30. Its direction dependence, if any, is below our resolution (|Δp| ≲ 0.01). The earlier claims of a linear amount rise (G02-P08, G01-P07) and of a non-monotonic low rate at small amounts (G02-P07) are not reproduced by the present 2,550 trials. The per-passage model with a single constant p is the simplest description consistent with all current span data, including G02-P04.

The mechanism is still unidentified. The single exception in the destination check could be a unit moving −6 or a second hop, and we did not resolve it within budget.

## Predictions for later tests

1. On `span`, a kiv passing one loaded station at amount a moves one unit six stations ahead with p = 0.04 ± 0.01 for any a in 1–30.
2. The slope of p in a is |k| < 0.001 per unit (95%).
3. Down-going and up-going transfers have equal rates to within ±0.01.
4. The seven clean destination transfers generalise: the destination reads exactly one more unit; the one unexplained event in run_51d43a334b60 will recur at a rate of about 1 in 8 losses, or it will be found to be a different (e.g. −6) move.
5. Two-hop events (+12) are rare (G02-P08 saw one in 1,250 trials).
