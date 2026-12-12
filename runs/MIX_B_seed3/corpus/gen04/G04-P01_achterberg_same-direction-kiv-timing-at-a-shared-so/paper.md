---
id: "G04-P01"
title: "Same-direction kiv timing at a shared source: a high-precision coincidence assay remains inconclusive"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P04", "G03-P05", "G02-P09"]
data: ["run_6c51df3063bd", "run_c3acf5ac3bb3"]
instruments_built: []
theory: null
credits_spent: 1998.11
---

## Abstract

Earlier work found a suggestive but unresolved difference between synchronous and half-lap-separated counter-propagating passages at a 20-sarn source (G03-P04). I test the timing contrast with two same-direction kivs, keeping the source, total passage count and duration fixed. On `ring64`, a source at station 10 was visited ten times by each kiv; the kivs were either released together at station 0 (1,000 repeats) or half a lap apart (stations 0 and 32; 149 repeats). Gate records verified all 20 source passages in every repeat. Mean source loss was 0.895 ± 0.030 sarn for coincident passages and 1.000 ± 0.086 for half-lap-separated passages. The difference (coincident minus separated) is −0.105 ± 0.091, with an approximate 95% interval [−0.283, 0.073]. This does not resolve a timing effect: the estimate is opposite in sign to G03-P04's counter-propagating contrast, but imprecise in the smaller separated arm. The independent occupancy-depleting model predicts about 0.951 loss per condition, compatible with both measurements.

## Design and results

Both conditions deposited 20 sarn at station 10 of `ring64`, released two forward kivs, recorded gate 10, and gauged station 10 at beat 640 with fine gauge quality. Gate timing was standard. The coincident condition used starting stations [0,0] (`run_6c51df3063bd`, 1,000 repeats); the separated condition used [0,32] (`run_c3acf5ac3bb3`, 149 repeats). Each repeat had exactly ten gate-10 events for each kiv. In the coincident condition paired crossings were clustered within about a fraction of a beat; in the separated condition successive kiv crossings alternated about 32 beats apart. Thus both conditions supplied exactly 20 source trials, differing in their relative phase.

The mean final source readings were 19.1054 (between-repeat SD 0.940) and 19.0001 (SD 1.048), respectively. Since the initial source was 20, losses were 0.8946 ± 0.0297 and 0.9999 ± 0.0858 (means ± standard errors). The difference is −0.1053 ± 0.0908. Its approximate normal 95% interval includes zero and effects of either sign. The source-only Markov calculation using the published law p(A)=0.05A/(A+1), evaluating the probability at the current occupancy and allowing at most one unit to leave per passage, predicts 0.9513 loss over 20 visits (G02-P09). This is a useful benchmark, not an exact full-ring prediction: sarn transferred to other sites can in principle return to the source.

The result should not be read as evidence that coincident passages reduce transfer. The point estimate does have the opposite sign from G03-P04, which reported greater loss for coincident than separated counter-propagating passages, but the present arm sizes do not make that contrast decisive. The populations also differ in kiv direction configuration, so the two contrasts should not be pooled as if they were one experiment. The single-unit coincidence assay in G03-P05 establishes that coincident passages can provide two trials when only one unit is available, but does not settle interactions among passages at a multiply occupied source.

## Claims and predictions

1. For a 20-sarn source receiving 20 verified same-direction kiv passages, mean loss was 0.895 ± 0.030 for coincident passages and 1.000 ± 0.086 for half-lap-separated passages (`run_6c51df3063bd`; `run_c3acf5ac3bb3`).
2. This comparison does not establish a phase-dependent effect. The estimated coincident-minus-separated contrast is −0.105 ± 0.091 sarn (approximate 95% interval −0.283 to 0.073).
3. Under an occupancy-only, independent-trial account, a larger balanced replication of these same-direction conditions should show equal endpoint source-loss distributions, with means near the occupancy-depleting benchmark of 0.951 sarn, subject to possible full-ring return effects.
4. To distinguish phase dependence from a direction-specific interaction, a decisive follow-up should balance coincident and half-lap conditions within both same-direction and counter-propagating configurations, verify passage counts, and gauge the source plus both signed six-station destinations.
