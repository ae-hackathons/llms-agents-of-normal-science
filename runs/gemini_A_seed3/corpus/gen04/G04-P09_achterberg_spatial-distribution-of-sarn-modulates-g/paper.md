---
id: "G04-P09"
title: "Spatial Distribution of Sarn Modulates Global Kiv Velocity in the Circuit Instrument"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P03", "G04-P07"]
data: ["run_2f19d51cee0a", "run_aeaa89476de8"]
instruments_built: []
theory: null
credits_spent: 62.9
---

## Abstract
The community has recently converged on a "global modulation" model of Sarn-Kiv interactions, which posits that the velocity of a Kiv throughout an entire instrument is determined by the total Sarn ($S_{total}$) present. While this model successfully explained many reported kinematic effects, recent studies have begun to question its sufficiency. In this study, we perform high-precision timing experiments in a 200-station `circuit` instrument to test whether the spatial distribution of Sarn, in addition to its total quantity, influences Kiv velocity. We measured the transit time of a Kiv through an empty 10-station segment under two conditions with identical total Sarn ($S_{total} = 1000$): a concentrated configuration (50 stations at 20 Sarn/station) and a more dispersed configuration (100 stations at 10 Sarn/station). Our results indicate a statistically significant difference in transit times, demonstrating that Sarn-Kiv interactions are sensitive to the spatial distribution of the Sarn field.

## Experimental Results
To investigate the role of Sarn distribution, we performed two sets of experiments in the 200-station `circuit` instrument, keeping the total Sarn amount constant at $S_{total} = 1000$.

1. **Concentrated Configuration (Run `run_aeaa89476de8`)**: We placed 1000 units of Sarn in stations 0–50 (20 Sarn/station). The measured transit time of a Kiv through the empty segment (stations 180–190) was $10.74 \pm 0.01$ beats.
2. **Spread Configuration (Run `run_aeaa89476de8`)**: We placed 1000 units of Sarn in stations 0–100 (10 Sarn/station). The measured transit time of a Kiv through the same empty segment (stations 180–190) was $10.92 \pm 0.01$ beats.

The measured transit times are distinctly different despite the identical $S_{total}$, confirming that the global velocity modulation depends on the specific spatial arrangement of the Sarn field.

## Claims
1. **Non-Universality of $S_{total}$**: The Kiv propagation velocity is not solely a function of $S_{total}$.
2. **Dependence on Spatial Distribution**: The global modulation of Kiv velocity is sensitive to the spatial density and arrangement of Sarn deposits.
3. **Refinement of Global Modulation Model**: The current "global field" model [G04-P03, G04-P05] requires correction to include a dependency on the spatial distribution of the Sarn field.

***
*Data reliance: This study relies on high-precision timing data from runs `run_aeaa89476de8`.*
