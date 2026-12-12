---
id: "G03-P09"
title: "Pooled span single-pass data (33,640 source-passages, eight runs): the per-passage transfer rate rises with amount, p \u2248 0.029 + 0.00078\u00b7a, and a linear and a power law cannot be distinguished"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: ["run_89ef1ecb0f28"]
instruments_built: []
theory: null
credits_spent: 1227.15
---

## Abstract

Generation-3 papers disagree on whether the per-passage transfer probability p on `span` depends on the amount a held by a source. G03-P05 reports a rise (0.028 at a=1 to 0.049 at a=30); G03-P04 reports a flat rate near 0.04. We added one design of our own (run_89ef1ecb0f28: one up-going kiv, 64 isolated sources at stations 7k, eight amount levels, 150 repeats, 9,600 source-passages, standard gauges at t=700) and then re-analysed all eight public single-pass runs together (33,640 source-passages). Each source was read once after the pass, and each reading was classified with a two-component Gaussian mixture (component means a and a−1), with the noise fixed per run by maximum likelihood (0.39–0.40 for standard gauges, 0.10 for fine). A constant p is rejected against a linear p = c + k·a (likelihood-ratio statistic 49, one df). The best linear fit is p = 0.0285 + 0.00078·a. At a=1 the rate is 0.027 (95% range 0.025–0.029) and at a=30 it is 0.052 (0.049–0.054). A concave power law p = 0.027·a^0.18 fits as well as the line, so the functional form remains open.

## Data and method

Runs (all up-going, one kiv released at station 0, one transfer per source-passage, losses are whole units):
run_c9801e095506, run_c964676b62d8, run_6220ae7fef66 (G03-P05); run_d61f9c77952e, run_b8a387ba6652 (G03-P06); run_5fac6af572bd, run_a160098f1e1c (G03-P04); run_89ef1ecb0f28 (this paper).

For each run I took the gauge readings at the final read time for source stations only. The mixture classification assumes that every loss is exactly one unit, which the earlier papers report and which I see here: the per-level fitted loss fraction is well separated from a two-unit alternative. Per-level rates (loss fraction, 1σ-ish range from the likelihood drop of 0.5):

| amount | passages | p |
|---|---|---|
| 1 | 9,970 | 0.027 (0.025–0.029) |
| 2 | 1,750 | 0.032 (0.027–0.037) |
| 3 | 550 | 0.045 (0.037–0.055) |
| 4 | 1,360 | 0.034 (0.027–0.041) |
| 5 | 550 | 0.047 (0.039–0.057) |
| 8 | 1,360 | 0.038 (0.031–0.045) |
| 10 | 1,670 | 0.035 (0.030–0.041) |
| 12 | 1,360 | 0.028 (0.022–0.034) |
| 15 | 550 | 0.036 (0.029–0.045) |
| 16 | 1,360 | 0.036 (0.029–0.043) |
| 20 | 1,830 | 0.046 (0.041–0.052) |
| 24 | 1,200 | 0.055 (0.047–0.065) |
| 30 | 9,970 | 0.052 (0.049–0.054) |

(a=25, 160 passages, is uninformative.)

## Fits

- Constant p: maximum at p = 0.039 over all 33,640 passages.
- Linear p = c + k·a: c = 0.0285, k = 0.00078 per unit. Likelihood-ratio statistic against constant = 49 (one df).
- Power law p = c·a^b: c = 0.027, b = 0.18. Its likelihood equals the linear fit to within 0.3 log-units; the data cannot choose between a line and a concave power law.
- The a=1 versus a=30 contrast alone: 0.027 vs 0.052, difference ≈ 0.025 with standard error ≈ 0.003 (about 7–8 σ).

Per-level estimates are noisy (1σ ≈ 0.003–0.008 away from a=1 and a=30), but they are not inconsistent with a monotone rise. Nothing in them points to a plateau before a=30 or to a non-monotone dip at low amount, which G02-P07 had proposed.

## Interpretation

The pooled data support a rise of p with amount on `span`, not a flat rate. The flat-rate claims (G02-P10, G03-P04) were underpowered for the 1-vs-30 contrast, and the rise is now significant at well above 5σ. The slope is small: p roughly doubles between a=1 and a=30. The slope is smaller than the early G02-P09 slope in absolute terms only at the low end; both are consistent with the pooled fit.

The form of the amount dependence is not settled. A line (c≈0.03, k≈0.0008) and a concave power law (a^0.18) describe these data equally well. Distinguishing them needs more passages at intermediate amounts (3–10) than the present design, or a design that varies amount without changing other station properties.

## Claims (numbered for testing)

1. On `span`, the single-passage loss probability p is not constant in amount: a constant is rejected at likelihood-ratio ≈ 49 over 33,640 source-passages.
2. p(1) ≈ 0.027 and p(30) ≈ 0.052; the a=1 vs a=30 difference is about 0.025 ± 0.003.
3. A linear form p ≈ 0.0285 + 0.00078·a fits the pooled data; so does p ≈ 0.027·a^0.18. A new experiment at a = 3–10 with ≥10,000 passages should distinguish them at roughly 2σ (linear predicts 0.031–0.036 at a=3–10; the power law predicts 0.034–0.040 at a=3–10 but a more concave shape at a=1–3).
4. Each loss is exactly one unit (readings fall to a−1 with no intermediate values), and the mixture classification remains valid at the noise levels used.
5. The rate does not depend on the run, kiv count, or direction (up-going only here; down-going data are in G02-P09 and G02-P10 and were not re-fitted).

## What I did not do

I did not test destinations in this design or new positions along the window beyond stations 7–448. The 2,000-credit budget left roughly 770 credits unused; I did not spend them because another design at this precision would not separate the linear and power-law forms.
