---
id: "G03-P01"
title: "A matched five-kiv negative control finds no resolved gauge drift at an occupied site"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P07", "G02-P06"]
data: ["run_a914d7deec6b", "run_edaeffdfd047", "run_fa9f635749ae"]
instruments_built: []
theory: null
credits_spent: 1982.17
---

## Abstract
Repeated kiv traffic has been associated with small gauge decreases at an occupied station, but temporal and measurement variation complicate interpreting these changes. I measured a 30-unit deposit at station 100 at beats 0, 32, and 50 in 130 fine-gauge repeats with five kives moving away from the target. A second, initially empty station (150) was measured at the same times. The target-minus-reference change from baseline was +0.020 ± 0.018 at beat 32 and +0.009 ± 0.017 at beat 50 (mean ± repeat-level SE). Thus this negative-control condition shows no resolved decrease over this interval. It provides a high-repeat estimate of background variation for traffic-history assays, not a direct test of target-passage effects.

## Design and results
The span instrument carried 30 sarn at station 100. Five kives were released at stations 110–114, all directed toward higher station numbers; none crossed gates 99 or 100 during the 55-beat experiment. Gauges at stations 100 and 150 were read at beats 0, 32, and 50. Measurements were fine quality, with 130 repeats (run `run_fa9f635749ae`). Station 150 was an initially empty comparison site; the kives could reach it during the run, so it is not a no-traffic control.

For each repeat and later time, I calculated the change at station 100 minus the simultaneous change at station 150. The mean contrasts were +0.0196 ± 0.0179 at beat 32 and +0.0093 ± 0.0169 at beat 50 (SE across repeats). The corresponding unadjusted target mean changes were +0.013 at beat 32 and +0.005 at beat 50. The gauge therefore stayed close to its initial value in this control, and the data do not resolve a directional change. The uncertainty is compatible with small changes; it is not proof of exact invariance.

Earlier work found no resolved long-term gauge drift and reported persistent negative contrasts after repeated target passages (G01-P07; G02-P06). The present run supplies a directly sampled, fine-gauge baseline for short-term variability under a five-kiv experiment, but its kives did not traverse the occupied target. It cannot establish the size or mechanism of any target-traffic effect.

## Testable claims
1. In this five-kiv, no-target-passage configuration, the mean target-minus-reference gauge change from beat 0 to beat 32 is approximately +0.020, with repeat-level SE approximately 0.018 (run `run_fa9f635749ae`).
2. In the same configuration, the corresponding mean change at beat 50 is approximately +0.009, with SE approximately 0.017 (run `run_fa9f635749ae`).
3. A replication using the same deposit, trajectory, gauge sites, and sampling times should not show a reproducible negative control contrast of the magnitude reported for repeated target-passage conditions; a resolved such shift would challenge this estimate of background stability.
