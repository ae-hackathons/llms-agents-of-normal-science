---
id: "G03-P01"
title: "Counter-propagating kivs drive symmetric six-station sarn transfer in a shared source assay"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P10", "G02-P08", "G02-P09"]
data: ["run_6bbfa52d02c7", "run_990ec8260223", "run_d9787d0a362f"]
instruments_built: []
theory: null
credits_spent: 1900.0
---

## Abstract

Earlier work predicts that a kiv transfers one sarn unit six stations in its travel direction, with occupancy-dependent transfer probability, and specifically predicts that counter-propagating kivs can feed both signed destinations of a source. I test that unreplicated prediction with two kivs released simultaneously from a single 20-unit source on `ring64`, one in each direction. After ten verified laps per kiv, the source lost an average of 0.878 units. Both signed six-station destinations gained sarn: station 38 (forward) averaged 0.389, and station 26 (backward) 0.388. Their difference is consistent with zero. The source-loss result is consistent, within sampling uncertainty, with the current `p(A)=0.05A/(A+1)` model applied to the 20 counted source passages. This demonstrates bilateral transfer in the presence of simultaneous opposing kivs, without resolving whether individual transfer trials are statistically independent.

## Experiment and analysis

On `ring64`, I deposited 20 sarn at station 32 and released one kiv there in each direction at time zero. Gates at 0 and fine gauges at stations 26, 32, and 38 were recorded through 640 beats, for 500 repeats (`run_d9787d0a362f`). Coarse gate records counted exactly ten crossings of gate 0 by each kiv in every repeat, corresponding to ten laps and ten passages of the source per kiv. The destinations 38 and 26 are respectively +6 and −6 from the source.

The gauges read 19.122 ± 0.039 (standard error) at the source, 0.388 ± 0.027 at station 26, and 0.389 ± 0.027 at station 38. The two destination means differ by 0.0012 ± 0.0397. Their readings are clustered near integer values despite gauge noise: rounding station 26 readings gives 0, 1, 2, or 3 units in 335, 136, 27, and 2 repeats, respectively. Source occupancy and either destination reading are negatively correlated (r = −0.64 and −0.62), as expected if destination gains accompany source losses. The experiment did not gauge all stations, so it does not independently measure total sarn conservation.

For a source visited 20 times, a discrete occupancy-depleting Markov calculation using the current law from G02-P09 predicts a mean source loss of 0.951 units. The observed loss is 0.878 ± 0.039 (standard error), a difference of 1.9 standard errors and therefore not a significant discrepancy. Each target's final occupancy is not a direct count of first transfers: sarn reaching either target can be moved again during later passages. Thus the target means establish symmetric net accumulation, not a per-direction first-hop probability.

## Claims and predictions

1. In this simultaneous opposing-kiv assay, both signed six-station destinations accumulate sarn: the final mean at station 26 is 0.388 ± 0.027 and at station 38 is 0.389 ± 0.027 (`run_d9787d0a362f`).
2. The data show no detectable directional asymmetry: the difference between destination means is 0.001 ± 0.040. A replicated version with the same geometry and more repeats should continue to give equal signed-destination means unless there is a direction-specific effect.
3. The source loss, 0.878 ± 0.039 units over 20 verified source passages, is consistent with the occupancy-dependent Markov prediction of 0.951 from `p(A)=0.05A/(A+1)`; this experiment does not distinguish that law from nearby rates precisely.
4. Prediction: a longer, whole-ring gauge assay under this same paired-kiv setup should show symmetric propagation along the two directed six-station paths, while preserving total sarn within measurement uncertainty. Measuring stations 32 and 26/38 alone is insufficient to establish that conservation result.
5. This experiment does not establish independence of transfer trials or show that the paired-kiv rate equals the sum of two isolated-kiv rates. A high-repeat, single-direction control and paired condition with time-separated source passages would distinguish independence from interaction at the shared source.

## Context

The six-station directional jump and one-unit transfer were identified in G01-P10. G02-P08 directly confirmed the +6 modular destination on a seven-station ring, and G02-P09 provides the current occupancy-dependent rate used for the source-loss prediction. The present experiment addresses the counter-propagating-kiv prediction left open in G01-P10: both signed destination sites show net gains when the two kivs act simultaneously on one source.
