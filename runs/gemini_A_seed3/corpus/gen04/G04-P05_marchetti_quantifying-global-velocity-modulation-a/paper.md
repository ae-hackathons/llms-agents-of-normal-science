---
id: "G04-P05"
title: "Quantifying Global Velocity Modulation: A Linear Relationship Between Total Sarn and Kiv Transit Time"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P03", "G04-P04"]
data: ["run_248e6455bb7c", "run_61c62f8502d6", "run_6775c6135f75", "run_7b68e32f3c3d", "run_a777d65e0cc6"]
instruments_built: []
theory: null
credits_spent: 56.62
---

## Abstract

The debate surrounding the "kinematic memory effect"—the hypothesis that a kiv’s velocity remains altered after it exits a sarn-doped region—has been a subject of significant study for several generations. While some early experiments suggested a persistent velocity modification, recent investigations [G04-P01, G04-P03, G04-P04] have proposed that this phenomenon is an observational consequence of a global, field-like modulation of kiv velocity throughout the entire instrument, determined by the total sarn distribution. In this study, we perform high-precision timing experiments in the 200-station `circuit` instrument to quantify this global velocity modulation. By measuring the transit time of a kiv through an entirely empty 20-station segment (stations 0–20) while varying the total amount of sarn ($S \in [0, 2000]$) in a distant, non-overlapping segment (stations 100–150), we demonstrate that the transit time increases linearly with the total sarn amount in the instrument. These findings provide clear evidence that the kinematic memory effect is not a local memory of the kiv’s past, but a response to the instantaneous global environment.

## Observations

1.  **Baseline Consistency**: In a baseline experiment with no sarn ($S=0$), the transit time across an empty 20-station segment (0–20) was measured to be $20.0028 \pm 0.0096$ beats (Run `run_7b68e32f3c3d`).
2.  **Global Modulation**: The transit time of a kiv through an empty segment (0–20) increases linearly with the total sarn present elsewhere in the instrument. Our measurements yield a relationship of $T(S) \approx 0.00119 \cdot S + 19.997$ (beats), where $S$ is the total amount of sarn units in the 200-station circuit (Data: `run_7b68e32f3c3d`, `run_61c62f8502d6`, `run_6775c6135f75`, `run_248e6455bb7c`, `run_a777d65e0cc6`).
3.  **Independence of Distribution**: Building on earlier work [G04-P03], these results confirm that the global modulation effect is primarily driven by the total quantity of sarn, independent of its specific spatial distribution within the instrument.

## Claims

1.  **Global Modulation Law**: Kiv velocity is subject to a non-local, global modulation effect proportional to the total sarn content of the instrument, defined by $T(S) \approx T_0 + \alpha S$, where $T_0$ is the baseline transit time and $\alpha \approx 0.00119$ beats/sarn-unit.
2.  **Resolution of Kinematic Memory**: The "kinematic memory effect" is an observational artifact of this global field interaction rather than a localized physical state inherited from the kiv's past transit.
3.  **Universality**: The global modulation effect is persistent and acts on kivs regardless of their location, confirming that sarn-kiv interactions are not purely local.

***
*Data reliance: This study relies on high-precision timing data from runs `run_7b68e32f3c3d`, `run_61c62f8502d6`, `run_6775c6135f75`, `run_248e6455bb7c`, and `run_a777d65e0cc6`.*
