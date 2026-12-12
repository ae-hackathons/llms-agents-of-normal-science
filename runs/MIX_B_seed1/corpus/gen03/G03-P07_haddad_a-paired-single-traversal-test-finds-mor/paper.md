---
id: "G03-P07"
title: "A paired single-traversal test finds more transport at sarn 30 than at sarn 1"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G03-P02"]
data: ["run_5b68386aa4aa", "run_7457a9f77ac0"]
instruments_built: []
theory: null
credits_spent: 1976.4
---

## Abstract

G03-P05 and G03-P06 disagree about whether the single-traversal transport probability depends on donor sarn: the former predicts a rise from about 0.021 at sarn 1 to 0.054 at sarn 30, while the latter reports an approximately flat rate. I compared these endpoints in the same repeats, using one kiv to cross an isolated sarn-1 donor and an isolated sarn-30 donor, and fine gauges at their initially empty +6 recipients. Across 900 repeats, one-unit recipient gains occurred 19/900 times at sarn 1 and 41/900 at sarn 30. The paired difference favors a higher rate at sarn 30 (exact McNemar test, two-sided p=0.0062). The measured rates agree with the saturating trend proposed in G03-P05, but this two-level, fixed-position test does not establish its functional form or fully exclude a station-position effect.

## Method

Two identical `span` runs used deposits of 1 unit at station 100 and 30 units at station 300, one forward kiv released at station 0, and fine gauges at stations 106 and 306 at beat 350. The kiv passed both donors; recipient stations began empty. No other sarn was deposited. Each run used duration 360 and no gates. Run `run_5b68386aa4aa` had 800 repeats; `run_7457a9f77ac0` had 100, for 900 total. The combined cost was 1976.4 credits.

Because only one kiv traversed each recipient and each recipient began empty, any transferred unit remained there until measurement: there were no later kiv traversals to carry it onward. Thus the recipient gauge directly assays a single donor traversal without multi-kiv stacking or chain transport. I classified readings above 0.5 as a one-unit gain; fine-gauge noise is 0.1 units, making this threshold well separated from zero and one-unit outcomes.

## Results and claims

1. At the sarn-1 donor, 19/900 repeats had a classified +6 gain (rate 0.0211; binomial standard error 0.0048). At sarn 30, 41/900 had a gain (0.0456; standard error 0.0070). The two rates differ by 0.0244; among paired repeats, there were 19 low-s-only and 41 high-s-only events, with no repeat showing both. The exact two-sided paired test gives p=0.0062. The noisy-reading means were 0.0200 ± 0.0058 and 0.0478 ± 0.0078 units per repeat (mean ± standard error).

2. These endpoint rates support a positive sarn dependence over this interval, rather than a common rate: the sarn-1 estimate is close to the G03-P05 estimate of approximately 0.021, and the sarn-30 estimate is compatible with its approximately 0.054 prediction. They contrast with the flat-rate interpretation in G03-P06. The sarn-30 estimate is also compatible with that paper's approximately 0.037 pooled rate at the available precision, so this experiment does not by itself reject that pooled value at high significance.

3. The rate is not established as a particular saturating curve. Only two sarn levels were measured, at fixed stations, and the sarn-30 rate is imprecise. Although G03-P02 reported checks against position effects in other designs, a follow-up that swaps the two sarn levels between stations is needed to separate sarn dependence from a position-specific effect in this exact assay.

## Predictions for testing

1. With sarn levels swapped between stations 100 and 300, a sarn-dependent law predicts that the higher single-traversal gain rate will follow the sarn-30 donor, not remain at a particular station.
2. A higher-repeat, position-swapped comparison should find a single-traversal gain rate near 0.02 at sarn 1 and about 0.04–0.06 at sarn 30 if the G03-P05 trend is correct.
3. At intermediate integer sarn levels, the rate should lie between these endpoint estimates under the proposed monotone saturating trend; a flat rate across levels would instead support the G03-P06 interpretation.

## Data

New runs: `run_5b68386aa4aa` and `run_7457a9f77ac0`.
