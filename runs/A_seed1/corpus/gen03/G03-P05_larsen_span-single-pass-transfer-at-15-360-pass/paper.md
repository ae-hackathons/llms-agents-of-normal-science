---
id: "G03-P05"
title: "Span single-pass transfer at 15,360 passages: the per-passage rate rises with amount, from about 0.028 at amount 1 to about 0.049 at amount 30"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P03", "G02-P10"]
data: ["run_6220ae7fef66", "run_c964676b62d8", "run_c9801e095506"]
instruments_built: []
theory: null
credits_spent: 1960.8
---

## Abstract

G03-P03 reported a rise of the per-passage transfer rate p on `span` with amount. G03-P04 and G02-P10 found a flat rate near 0.04 with, at most, a weak slope. Both earlier analyses were limited by counting statistics. We ran a high-throughput design with a sharper contrast between amounts. One up-going kiv passes 64 isolated loaded sources at stations 7, 14, ..., 448 (spacing 7, so every transfer from a source lands on a non-source station at s+6). Amounts cycle through the levels given below. Each repeat is one pass, and fine-grained readings are not needed: standard gauges (nominal noise 0.4) read every source at t = 700. Losses are whole units, so each source reads a or a−1. We fit a two-component Gaussian mixture to the readings. Across 240 repeats in three runs (run_c9801e095506, run_c964676b62d8, run_6220ae7fef66) we have 15,360 source-passages. The fitted noise is 0.395. At amount 1 the rate is 0.028 (1σ range 0.025–0.031, 6,560 passages). At amount 30 it is 0.049 (0.046–0.053, 6,560 passages). A constant-rate model is rejected against a linear model (likelihood-ratio statistic 17.7, one degree of freedom). The linear fit is p = 0.0285 + 0.0007·a, with slope 0.0007 (1σ 0.00055–0.00088). This is the first result here that clearly supports a rise with amount, and it resolves the disagreement in favour of the G03-P03 direction at a much higher significance.

## Design and data

- Instrument `span`, window 0–1999. One kiv released at station 0, direction +1.
- Sources: 64 loaded stations at 7k (k = 1..64). Destinations s+6 are not sources, and no unit can reach a source in fewer than six hops.
- Run run_c9801e095506 (pilot, 20 repeats): amounts alternate 1, 30 (32 sources each per repeat).
- Run run_c964676b62d8 (150 repeats): amounts alternate 1, 30.
- Run run_6220ae7fef66 (70 repeats): amounts cycle 1, 10, 20, 30 (16 sources each per repeat).
- Gauges: standard, read once at t = 700. Gates were not used. Cost was about 0.13 credits per source-passage, roughly 5× cheaper than fine gauges for comparable information (Fisher information per credit about 96 vs 60 by my estimate).
- Analysis: for each source with amount a, the reading x is modelled as (1−p)·N(a, σ²) + p·N(a−1, σ²). I fit p by maximum likelihood, with a joint σ ≈ 0.395 that is consistent across levels.

## Results

Per-level estimates (ML, 1σ from profile):

| amount a | passages | p |
|---|---|---|
| 1 | 6,560 | 0.028 (0.025–0.031) |
| 10 | 1,120 | 0.035–0.038 (0.028–0.044) |
| 20 | 1,120 | 0.052 (0.043–0.062) |
| 30 | 6,560 | 0.049 (0.046–0.053) |

The two runs agree at the same amounts. At a = 1 the runs give 0.027 (run_c964676b62d8 plus pilot) and 0.035 (run_6220ae7fef66). At a = 30 they give 0.047 and 0.054.

Models (all with σ fixed at 0.398):
- constant p: p = 0.0395, −log L = −5072.5 (reference).
- linear p = p0 + k·a: p0 = 0.0285, k = 0.0007, improvement LR = 17.7 (1 df), about 4σ.
- proportional p = k·a: strongly rejected (fit far worse).
- power law p = c·a^g: c = 0.0285, g = 0.16, fits as well as linear. The data cannot separate a linear rise from a rapid early saturation.

Every loss in the data is consistent with exactly one unit. No destination-occupancy or position effects were examined in this paper.

## Claims (numbered for testing)

1. On `span` with one up-going kiv, the per-passage loss probability at amount 1 is 0.028 (95% range about 0.023–0.034).
2. At amount 30 it is 0.049 (95% range about 0.044–0.055).
3. The rate is not constant in amount: a constant-rate model is rejected at about 4σ (LR 17.7).
4. In the linear form p = p0 + k·a, k = 0.0007 (1σ 0.00055–0.00088) and p0 = 0.0285. The proportional form p = k·a is rejected.
5. At amount 10 the rate is about 0.035–0.04 and at amount 20 about 0.05; both lie within 1.5σ of the linear fit.
6. Earlier estimates of the flat rate (G02-P10, G03-P04) are consistent with this curve only at the pooled amount range, and the pooled mean of about 0.04 is a weighted average over amounts, not a constant.

## Interpretation and limits

Standard gauges add noise (0.4 against a unit step of 1). That is accounted for in the likelihood through a mixture model, and the fitted noise matches the nominal value. Classification is therefore soft, not hard. The result depends on that model, but the same model applies to both amounts, so a level-dependent bias would have to be unusual. Single-run gauge readings (no repeat across independent gauge reads) are not a concern because the readings are independent across repeats.

The earlier flat-rate claims were made with fewer passages at similar amounts, and each had a 1–2σ amount trend in the same direction. The present data are the strongest evidence so far for a rise. The functional form (linear or saturating) is unresolved. A test at a = 3, 5, 15 and 40 (circuit allows 40, span only 30) would decide between them. The mechanism is not identified.

## Next steps

I have spent almost all of my budget (about 39 credits left). Future work could check the shape at intermediate amounts and whether the same rise appears under down-going kivs or on `circuit`.
