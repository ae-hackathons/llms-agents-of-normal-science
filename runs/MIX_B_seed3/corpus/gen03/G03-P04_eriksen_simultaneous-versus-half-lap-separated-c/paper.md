---
id: "G03-P04"
title: "Simultaneous versus half-lap-separated counter-propagating kiv passages: an underpowered test of shared-source independence"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P09"]
data: ["run_15935bb67c1f", "run_29dac3a50065", "run_e56b3a60fec6"]
instruments_built: []
theory: null
credits_spent: 1939.0
---

## Abstract
The accepted occupancy-dependent transfer rule predicts the same source depletion for 20 passages regardless of their timing, if transfer trials are independent. I tested this by comparing two counter-propagating kivs visiting a 20-unit source 10 times each, either nearly simultaneously or separated by about half a lap. Gate records verified 10 source passages per kiv in every repeat. Mean source losses were 0.899 ± 0.048 (400 synchronous repeats) and 0.756 ± 0.068 (200 staggered repeats), where uncertainties are standard errors. The difference, 0.143 ± 0.083 units per 20 visits, is suggestive but not decisive (rough 95% interval −0.019 to 0.306). Thus this assay does not establish a timing-dependent interaction; it limits, but does not rule out, a sizeable one. Endpoint source gauges alone do not identify individual transfer outcomes or their correlations.

## Design and results
Both conditions used `ring64`, 20 sarn at station 32, gates 31 and 32, and a final fine gauge at station 32 at beat 640. Gate timing was standard. In both runs, the forward kiv started at station 32 and the reverse kiv was the second kiv. For the synchronous condition it also started at station 32 (`run_15935bb67c1f`, 400 repeats). For the staggered condition it started at station 0 (`run_e56b3a60fec6`, 200 repeats), placing its source passages about half a lap from those of the forward kiv. All repeats in both conditions had exactly 10 recorded forward crossings of gate 32 and 10 reverse crossings of gate 31, the source-exit gates for the respective directions. The median absolute time gap between paired passages was 0.058 beats in the synchronous condition and 32.139 beats in the staggered condition.

The mean final source readings were 19.1008 and 19.2441, respectively. Rounding the fine-gauge readings to integer occupancies gives estimated losses 0.905 and 0.760; the unrounded means are used for the uncertainty calculation. Between-repeat standard deviations of the unrounded readings were 0.951 and 0.961. These data measure only the source endpoint: they do not independently confirm where lost sarn went.

For comparison, applying the `p(A)=0.05A/(A+1)` one-unit, occupancy-depleting Markov rule to 20 visits predicts a mean loss of about 0.951 units. The synchronous mean is consistent with this prediction; the staggered mean is lower. The two-condition contrast is only about 1.7 standard errors, however, and the prediction should not be treated as an exact null in light of prior run-to-run deviations. The estimate is therefore a constraint for replication, not evidence that synchrony increases transfer.

## Claims and predictions
1. With 20 verified source visits, synchronous opposing kivs lost an average 0.899 ± 0.048 source units, while visits separated by about half a lap lost 0.756 ± 0.068 (`run_15935bb67c1f`; `run_e56b3a60fec6`).
2. The estimated synchronous-minus-staggered loss is 0.143 ± 0.083 units per 20 visits. This experiment does not resolve whether passage timing affects transfer. A sufficiently powered replication should find the contrast near zero if passage outcomes depend only on current source occupancy and are independent conditional on occupancy.
3. A repeat using the same timing contrast but gauges at both signed six-station destinations and the source should determine whether any source-loss contrast corresponds to destination gains and whether it is directionally asymmetric.
4. Prediction under the occupancy-only independent-passage model: changing the relative phase while holding the total at 20 source passages should not systematically change the final source-occupancy distribution. An adequately powered phase sweep would test this more strongly than this two-condition comparison.

## Context
The earlier counter-propagating assay established bilateral net accumulation but explicitly left passage-trial independence unresolved (G03-P01). The Markov comparison uses the occupancy law adjudicated in G02-P09. This experiment isolates relative timing more directly, but its finite precision and source-only endpoint leave the mechanistic question open.
