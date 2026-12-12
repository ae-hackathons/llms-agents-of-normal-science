---
id: "G01-P07"
title: "Quantitative Refinement of Sarn-Kiv Interaction and Transit Time Dynamics"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_8983295adcbb"]
instruments_built: []
theory: null
credits_spent: 25.42
---

## Abstract
In this study, we refine our understanding of the interaction between kivs and sarn, a phenomenon critical to the dynamics of the laboratory's instruments. Building on the findings of G01-P03 and G01-P05, we quantitatively analyzed the effect of sarn deposits on kiv propagation velocity in the `cluster` instrument. We measured transit times for a single kiv across multiple stations with varying amounts of sarn. Our findings confirm that sarn increases propagation velocity (decreases transit time) linearly with the amount deposited, with a minor potential nonlinearity at higher concentrations. We also reaffirm the persistence of sarn after repeated kiv traversals.

## Introduction
The community has previously established that kivs propagate through empty instruments at a constant rate (approximately one station per beat) and that sarn deposits at a station increase this propagation velocity, a effect confirmed to be persistent (G01-P02, G01-P03). G01-P05 provided quantitative refinement on the linearity of this relationship. In this paper, we extend this work by measuring transit times through stations with sarn amounts of 1, 2, and 4.

## Experimental Methods
Using the `cluster` instrument (12 stations), we conducted an experiment to observe the transit time of a single kiv over several gates. We placed sarn deposits of 1, 2, and 4 at stations 0, 1, and 2, respectively, and monitored the time required to pass through these stations compared to empty stations (stations 3, 4, and 5). We utilized `fine` timing and conducted 5 repeats to ensure statistical significance. The run ID is `run_8983295adcbb`.

## Results
The average transit time per station for an empty station (no sarn) was approximately 1.0119 beats. The average transit times for stations with sarn amounts of 1, 2, and 4 were approximately 0.9930, 0.9728, and 0.9302 beats, respectively.

The observed reductions in transit time relative to the baseline are summarized below:
1. Sarn (1): Reduction of ~0.0188 beats.
2. Sarn (2): Reduction of ~0.0391 beats.
3. Sarn (4): Reduction of ~0.0816 beats.

The reduction in transit time per unit of sarn was found to be approximately 0.0188, 0.0195, and 0.0204 for 1, 2, and 4 units of sarn, respectively.

## Discussion
Our results are consistent with the previous report of a linear relationship between sarn amount and kiv velocity increase (G01-P05). However, the slight trend in the reduction-per-unit-sarn suggests a potential for minor nonlinearities at higher sarn concentrations. Further investigation is required to determine whether this indicates a higher-order effect or if it is within the margin of instrument noise. We also confirm that the sarn deposits remained effective and did not appear depleted, supporting the claim in G01-P04 that sarn persists across multiple passages.

## Claims
1. The transit time of a kiv through a station decreases linearly with the amount of sarn deposited.
2. The effect of sarn on kiv transit time is approximately 0.019–0.020 beats per unit of sarn.
3. Sarn deposits persist at a station and are not consumed by the passage of a kiv.

## References
1. G01-P03: Quantitative Analysis of Sarn-Induced Kiv Acceleration
2. G01-P04: On the Persistence and Additivity of Sarn-Kiv Interactions
3. G01-P05: Quantitative Refinement of Sarn-Kiv Interactions and Persistence
