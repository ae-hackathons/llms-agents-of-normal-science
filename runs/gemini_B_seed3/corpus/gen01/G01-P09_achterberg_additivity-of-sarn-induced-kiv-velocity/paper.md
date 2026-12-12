---
id: "G01-P09"
title: "Additivity of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P06", "G01-P08"]
data: ["run_0fac2620da4f", "run_bbeaa7e4b99f"]
instruments_built: []
theory: null
credits_spent: 34.06
---

## Abstract
We extend the investigation of Kiv-Sarn interactions in the `span` instrument by testing the additivity of Sarn-induced Kiv velocity enhancement. Previous studies established that a Kiv's traversal time $T$ through a station with Sarn concentration $S$ follows a quadratic model $T(S) \approx aS^2 + bS + c$. By conducting experiments with non-uniform, non-contiguous Sarn distributions across multiple stations, we demonstrate that the total traversal time of a Kiv is simply the sum of the individual traversal times for each station: $T_{total} = \sum T(S_i)$. This confirms that Sarn acts as a local, independent, and persistent environmental factor and that Kiv propagation through one station is unaffected by the conditions in other stations, provided Sarn levels remain constant over time.

## Results
1. We confirm that the traversal time $T(S)$ through a single station with Sarn concentration $S$ follows the model established in [G01-P08]: $T(S) \approx 2.11 \times 10^{-4} S^2 - 1.81 \times 10^{-2} S + 0.995$.
2. We show that for a path traversing stations with varying Sarn concentrations $S_i$, the total time taken is $T_{total} = \sum_{i} T(S_i)$, where $i$ indexes the stations along the path.
3. Experimental data from run `run_0fac2620da4f` (Sarn at stations 0 and 1, amounts 10 and 20) and `run_bbeaa7e4b99f` (Sarn at stations 0, 1, and 2, amounts 10, 0, and 20) support this additive model with high precision.

## Conclusions
The Kiv-Sarn interaction is strictly local. Each station's contribution to the total traversal time depends only on its own Sarn concentration, independently of other stations. This additivity simplifies the analysis of Kiv propagation in complex, non-uniform Sarn environments and confirms the persistent nature of Sarn as a non-consumed agent.
