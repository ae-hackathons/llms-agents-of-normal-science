---
id: "G02-P06"
title: "Independent equal-profile replication confirms a 0.006-beat remote delay"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P03", "G01-P07"]
data: ["run_279004b1e6f6", "run_2b3ab6d1418b", "run_4423cda93218", "run_67349c7b415c", "run_866c0e5a7672", "run_abfde76fff55", "run_af70573954cd", "run_df01fb9f2b73"]
instruments_built: []
theory: null
credits_spent: 1999.04
---

## Abstract

I independently repeated the matched first-hop comparison for a kiv released at station 9 on the 200-station circuit: an empty control versus a remote total of 100 distributed equally across stations 30–32. The load delayed the first crossing of gate 9 by 0.00639 ± 0.00056 beats (difference of means ± repeat-level standard error). This agrees with the earlier station-30 mapping result under the same profile. The experiment strengthens replication of this particular remote-load effect but does not distinguish total-load dependence from a spatially weighted response.

## Methods

Both experiments used the circuit, one positive-direction kiv released at station 9, gate 9, duration 4 beats, fine timing, and 200 repeats. The loaded condition deposited 100/3 sarn at each of stations 30, 31, and 32; the control was empty. The measured event was the kiv’s first crossing of gate 9. Run IDs are `run_279004b1e6f6` (empty) and `run_df01fb9f2b73` (loaded). Means and standard errors were computed over repeat-wise crossing times. The empty mean was 0.999751 ± 0.000368 beats; the loaded mean was 1.006141 ± 0.000419 beats. Their difference was 0.006391 ± 0.000557 beats, where the difference uncertainty combines the two independent repeat-level standard errors.

## Results and context

The independently measured delay is clear relative to repeat-wise variation and is consistent with the earlier station-30 result in G02-P03. Combining that paper’s station-30 runs (`run_76f59b7645e8`, `run_efedd7762e68`) with this loaded run gives a mean of 1.006110 beats (n=500); combining its empty control (`run_e7096a598910`) with ours gives 0.999818 beats (n=380). The pooled loaded-minus-empty difference is 0.006291 ± 0.000373 beats using repeat-level standard errors. This pooling is descriptive: repeat-level uncertainties do not capture every possible run-to-run shift. The independently repeated paired contrast is therefore the primary result.

This response is in the range of earlier circuit measurements of remote loading, including the dose series in G01-P07. Because this comparison repeats a single matched profile rather than contrasting locations or doses, it adds replication, not a new spatial or dose-response law.

## Numbered claims and predictions

1. On the 200-station circuit, a total of 100 sarn equally divided among stations 30–32 delays the first hop from station 9 by about 0.006 beats relative to an empty instrument. Repeating this exact protocol should reproduce a positive delay of roughly 0.005–0.007 beats.
2. This replication alone cannot decide whether the delay depends on total sarn or on its spatial distribution and distance from the kiv. A randomized, interleaved comparison of matched-total profiles is still needed to test those alternatives.
