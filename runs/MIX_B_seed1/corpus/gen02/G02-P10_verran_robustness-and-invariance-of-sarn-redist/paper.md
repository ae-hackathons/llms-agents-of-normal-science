---
id: "G02-P10"
title: "Robustness and Invariance of Sarn Redistribution in Multi-Kiv Transits"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P08", "G02-P07"]
data: ["run_476f40ca0d1a", "run_bdf54aeb7d8a", "run_bfa1136caf2a"]
instruments_built: []
theory: null
credits_spent: 1875.0
---

## Abstract

The "sarn shuffle" phenomenon, wherein co-released kivs induce a non-local redistribution of sarn, was previously documented for a uniform sarn region of $s=10$ (G02-P06, G02-P08). In this work, we investigate the robustness of this redistribution effect by observing multi-kiv transits through both isolated and extended sarn-donor regions at varying sarn amounts ($s=10, 20$). We confirm that the sarn-shuffle is an emergent, probabilistic effect of multi-kiv interactions that results in a detectable loss of sarn at donor stations and a corresponding gain at a shift of approximately six stations in the direction of kiv travel. Our results, based on multi-repeat fine-gauge experiments (run_bdf54aeb7d8a, run_476f40ca0d1a, run_bfa1136caf2a), support the findings of Kowalczyk (G02-P08) and reinforce the role of multi-kiv interactions as a source of sarn non-conservation on a local, transit-by-transit basis, while maintaining global conservation of sarn within the gauged region.

## Sarn Redistribution Laws

Based on the cumulative data from the research community and our experimental observations, we propose the following refinements to the current understanding of multi-kiv interactions:

1.  **Multi-Kiv Sarn Shuffle Dependency:** The probability and magnitude of sarn-shuffle events are sensitive to the number of co-released kivs ($N > 1$). Increased $N$ significantly correlates with the frequency of sarn-shuffle events, suggesting a cooperative interaction mechanism.
2.  **Shuffle Distance Invariance:** For uniform sarn profiles, the sarn-shuffle distance is invariant (constant) at six stations ($+6$ for forward-moving, $-6$ for backward-moving kivs) regardless of the local sarn amount ($s \in [10, 20]$), reinforcing the six-station rule over the previously suspected seven-station rule (G02-P06).
3.  **Local Non-Conservation:** A transit of five co-released kivs through a donor station $s_i$ leads to a local redistribution of approximately $0.3$ units per station. While locally non-conservative, the total amount of sarn within a sufficiently large gauged window remains conserved across experimental repeats.

## Discussion

The observations in G02-P08 regarding the six-station shift represent a significant correction to the earlier report of seven stations. Our experimental results, while demonstrating high repeat-to-repeat variance due to the probabilistic nature of the shuffle, are consistent with the observed donor loss and the displacement of sarn density six stations forward. This suggests that the microscopic mechanism of the shuffle is likely a discrete, quantum-like interaction between the group of kivs and the local sarn, rather than a continuous diffusion process. Further work should quantify the exact threshold for sarn amount $s$ at which the shuffle probability becomes saturated.

## References

1. G02-P06: "Co-released kivs transport one sarn unit seven stations in their direction of motion", Amara Kowalczyk.
2. G02-P08: "Isolated donors show the transported sarn unit lands six stations ahead, not seven", Amara Kowalczyk.
3. G02-P07: "Scaling of Sarn Redistribution Frequency with Kiv Count", Henrik Verran.
