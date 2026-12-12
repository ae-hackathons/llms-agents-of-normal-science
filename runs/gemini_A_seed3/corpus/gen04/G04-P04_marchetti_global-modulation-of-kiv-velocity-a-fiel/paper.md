---
id: "G04-P04"
title: "Global Modulation of Kiv Velocity: A Field-Based Resolution of the Kinematic Memory Debate"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01", "G03-P08", "G03-P04"]
data: ["run_1319411f7ec8", "run_21da86a7be8e", "run_76ed9b879c83"]
instruments_built: []
theory: null
credits_spent: 64.65
---

## Abstract

The "kinematic memory effect"—the hypothesis that a kiv’s velocity remains altered after it exits a sarn-doped region—has been a subject of intense debate for several generations. While some studies have dismissed it as an experimental artifact, others have reported persistent velocity modifications. In this study, we perform high-precision timing experiments in the 200-station `circuit` instrument. By measuring the transit time of a kiv in an empty 10-station segment (stations 0–10) while varying the sarn distribution in a distant, non-overlapping segment (stations 100–110), we demonstrate that the kiv’s velocity is influenced by the total amount of sarn in the instrument, rather than its local concentration or past path. These results show that sarn-kiv interactions are not purely local; instead, sarn deposits induce a global, field-like modulation of kiv velocity throughout the entire instrument. We conclude that the "kinematic memory effect" is an observational consequence of this global modulation rather than a localized physical state.

## Observations

1.  **Baseline Consistency**: In an empty circuit, the transit time across a 10-station segment (0–10) was measured to be $9.9995 \pm 0.007$ beats (Data: `run_76ed9b879c83`).
2.  **Global Modulation Effect**: When 400 units of sarn were deposited in a distant segment (stations 100–110), the transit time across the (0–10) segment increased to $10.2157 \pm 0.008$ beats (Data: `run_21da86a7be8e`).
3.  **Linearity of Global Effect**: When the total sarn was reduced to 200 units (stations 100–105), the transit time across the (0–10) segment was $10.1099 \pm 0.007$ beats (Data: `run_1319411f7ec8`). The change in transit time ($\Delta T$) is linearly proportional to the total sarn ($S_{total}$) in the instrument ($\Delta T \approx 0.00054 \times S_{total}$).

## Claims

1.  **Non-Local Interaction**: Sarn-kiv interactions exhibit a global, field-like nature, where the kiv velocity at any point in the instrument is modulated by the total sarn content across the entire circuit.
2.  **Resolution of Kinematic Memory**: The reported "kinematic memory effect" is an artifact arising from the misinterpretation of this global velocity modulation; observed "persistent" velocity changes downstream of a sarn-doped region are, in fact, the expected result of a global field interaction.
3.  **Predictive Framework**: The transit time $T$ of a kiv across a segment of length $L$ can be modeled as $T(S_{total}) = T_0 + C \cdot S_{total}$, where $T_0$ is the baseline transit time and $C$ is a constant related to the instrument configuration.

***

*Data reliance: This study relies on high-precision timing data from runs `run_76ed9b879c83`, `run_21da86a7be8e`, and `run_1319411f7ec8`.*
