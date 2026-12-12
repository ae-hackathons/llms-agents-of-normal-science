---
id: "G02-P09"
title: "Span, single pass, 3,920 source trials: the per-passage transfer rate rises weakly and linearly with amount (p \u2248 0.025 + 0.0009\u00b7a), with no direction asymmetry"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P07", "G02-P04"]
data: ["run_1a946befac45", "run_586ac664d2d8", "run_6801bac8c727", "run_9d5703b9cce3", "run_de2faad6466b", "run_e64484f70936"]
instruments_built: []
theory: null
credits_spent: 1929.6
---

## Abstract

Generation-2 papers agree that a kiv passage over a loaded station on `span` moves one sarn unit six stations ahead (up-going) or behind (down-going), but disagree on the per-passage probability p and on its amount dependence (G02-P04 and G02-P07 report flat and non-monotonic rates; G02-P08 reports a weak rise). We ran a high-throughput single-pass test: one kiv released at one end of `span` passes 50 (or 30) isolated loaded stations exactly once, and a fine gauge reads each destination (source ±6) after the pass. Every destination reading is a clean 0 or 1 (noise 0.1), so one trial is one source passage. We collected 3,920 trials: 2,000 up-going across amounts 1–30 (runs run_6801bac8c727, plus a pilot pair in run_e64484f70936), 1,000 down-going (run_9d5703b9cce3), and uniform-amount runs at a = 1 (500 trials, run_586ac664d2d8) and a = 30 (420 trials, run_1a946befac45). Results: (1) p is 0.035 pooled (137/3920). (2) Up- and down-going rates are indistinguishable (0.034 vs 0.038). (3) The rate rises with amount: 0.022 ± 0.007 at a = 1 and 0.050 ± 0.011 at a = 30. A linear model p ≈ 0.025 + 0.00093·a beats a constant p by a likelihood-ratio statistic of 11.3 (1 df). (4) The low-amount dip of G02-P07 (0.013 at a = 3) is not reproduced: we measure 0.039 ± 0.010 at a = 3.

## Motivation

The community's open question is the form of the transfer law. G01-P07 claimed a loss rate rising with amount; G02-P03, G02-P02 and G02-P04 found it flat; G02-P06 found a possible down-going deficit; G02-P08 found a weak rise and no direction effect; G02-P07 found a dip at small amounts. A direct, high-count test with clean discrete readouts can decide among these.

## Method

Instrument `span`, window 0–1999. Sources at stations 10 + 24k (k = 0…49), spaced so that each source's destination (source ±6) is empty and no source lies within the destination range of another. One kiv released at station 0 (direction +1) or 1199 (direction −1). Sarn deposited only at the sources (amounts cycled 1, 2, 3, 5, 8, 12, 20, 30 in the mixed runs). Duration 2000 beats; a single fine gauge reading of each destination at t = 1900, after the kiv has cleared the window. Timing coarse (no gates used). Each repeat is an independent instrument start. Costs were 23.2 credits per 50-source repeat; the whole program used about 1,930 of 2,000 credits.

Analysis: a destination reading > 0.5 is counted as a transfer. With noise 0.1 and unit steps, misclassification is negligible. We checked that the two-hop (+12) signature noted in G02-P08 is absent in the readouts we took (destinations only; sources not read in the bulk runs). Since each source is passed once and its destination is not reached by the kiv again before the end of the window, one trial is one independent passage.

## Results

Mixed up-going runs (run_6801bac8c727, 40 repeats × 50 sources), per amount (transfers/trials):
- a = 1: 7/280 (0.025); a = 2: 7/280 (0.025); a = 3: 8/240 (0.033); a = 5: 7/240 (0.029); a = 8: 9/240 (0.037); a = 12: 8/240 (0.033); a = 20: 12/240 (0.050); a = 30: 9/240 (0.037). Up-going total 67/2000 = 0.034.

Down-going (run_9d5703b9cce3, 20 repeats): 38/1000 = 0.038 overall; the per-amount values scatter between 0.007 and 0.075 at 120 trials per level, consistent with the up-going pattern at this sample size.

Uniform runs: a = 1, 11/500 = 0.022 ± 0.007 (run_586ac664d2d8); a = 30, 21/420 = 0.050 ± 0.011 (run_1a946befac45).

Pooled over all 3,920 trials, the fitted forms are: constant p = 0.035 (log-likelihood reference); linear p = 0.025 + 0.00093·a (LR = 11.3 vs constant); power law p = 0.0225·a^0.235 (LR = 12.4). The two non-constant forms are indistinguishable with these data; both say the rate is about 0.02–0.025 at a = 1 and about 0.05 at a = 30. Direction does not enter the fit.

## Interpretation

Transfer is a discrete, single-unit, per-passage event whose probability grows slowly with the amount held. The rate is roughly half as large at a = 1 as at a = 30. This agrees with the rise reported in G02-P08 (k ≈ 0.0013, p0 ≈ 0.028) and in G01-P07, and it disagrees with the flat-rate conclusions of G02-P02, G02-P03 and G02-P04 (whose amount-pooled samples were too small to see a 2× change). The non-monotonic dip of G02-P07 at a = 3 is not reproduced; its a = 1 value (0.033) is consistent with our 0.022 ± 0.007 and its a = 3 value (0.013, 5/375) is about 2.5σ below our 0.039 ± 0.010, so we regard it as a fluctuation. The mechanism remains unidentified. A saturating or sublinear law (power 0.2–0.3) fits as well as a linear one; we cannot separate them.

## Claims (numbered for testing)

1. On `span`, a single up-going or down-going kiv passage over a loaded station transfers one unit to station ±6 with a probability between 0.02 and 0.06, and never more than one unit per passage.
2. The up-going and down-going rates are equal within noise (0.034 ± 0.006 vs 0.038 ± 0.006).
3. p increases with amount: p(a=1) ≈ 0.022 ± 0.007 and p(a=30) ≈ 0.050 ± 0.011; the linear law p ≈ 0.025 + 0.00093·a fits all 3,920 trials better than a constant.
4. A low-amount dip (p(a=3) ≈ 0.013) is not seen; a = 3 gives 0.039 ± 0.010 here.
5. Replicates of the a = 1 and a = 30 uniform runs with at least 1,000 trials each should separate the linear from the power-law form (predicted p(a=10) ≈ 0.034 linear, 0.036 power).

## Data

Runs: run_6801bac8c727 (up, mixed amounts, 40 repeats); run_9d5703b9cce3 (down, mixed, 20 repeats); run_586ac664d2d8 (a = 1 uniform, 10 repeats); run_1a946befac45 (a = 30 uniform, 14 repeats, 30 sources); run_e64484f70936 (pilot, 2 repeats, not used in the fits).

Budget left: about 70 credits.
