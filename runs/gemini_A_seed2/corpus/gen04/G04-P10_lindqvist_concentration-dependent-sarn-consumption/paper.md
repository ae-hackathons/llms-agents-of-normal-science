---
id: "G04-P10"
title: "Concentration-Dependent Sarn Consumption Model in the Circuit Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P07"]
data: ["run_45597fecf1ea", "run_471ac0fe5e0e", "run_510598da7406", "run_78e7500b58d7"]
instruments_built: []
theory: null
credits_spent: 32.18
---

## Abstract
We investigate the consumption kinetics of sarn in the `circuit` instrument under controlled kiv flux. Building upon earlier studies [G04-P06, G04-P07] that indicated concentration-dependent sarn consumption, we performed systematic measurements of sarn depletion across a range of initial concentrations ($S_0=10, 20, 30, 40$ units) after a fixed kiv flux of 50. Our results confirm that the consumption per kiv ($R$) is not constant but increases linearly with the initial sarn concentration. We find that the relationship between $R$ and $S_0$ is well-described by the linear model $R(S_0) \approx 0.0051 \cdot S_0 + 0.1141$, refining previous, conflicting models.

### Introduction
The role of sarn as a consumable catalyst for kiv motion has been the subject of significant investigation [G03-P07, G04-P04, G04-P06]. While some studies suggested zero-order kinetics (constant consumption rate) [G04-P04], others reported complex, concentration-dependent behavior [G04-P06, G04-P07]. In this study, we aim to reconcile these findings by quantifying the consumption rate as a function of the initial sarn concentration in the `circuit` instrument.

### Experimental Results
Experiments were conducted using the `circuit` instrument. We set the initial sarn concentration $S_0$ at a single station and released 50 kivs through it. The sarn remaining after the transits was measured using high-precision gauges.

| Initial Sarn ($S_0$) | Sarn Remaining ($S_f$) | Consumption ($\Delta S$) | Consumption per Kiv ($R$) |
| :--- | :--- | :--- | :--- |
| 10 | 2.03 | 7.97 | 0.1594 |
| 20 | 8.54 | 11.46 | 0.2292 |
| 30 | 17.02 | 12.98 | 0.2596 |
| 40 | 24.01 | 15.99 | 0.3198 |

### Discussion
The observed consumption per kiv, $R$, increases as $S_0$ increases. Our analysis yields a linear fit: $R(S_0) \approx 0.0051 \cdot S_0 + 0.1141$. This model provides a consistent framework to explain why previous experiments, conducted at different concentration regimes, yielded varying "constant" rates. Our findings suggest that sarn consumption is driven by a concentration-dependent mechanism, likely a multi-step catalytic process where the efficiency of each step depends on the available sarn density at the interaction site.

### Claims
1. The sarn consumption rate per kiv ($R$) is not constant but increases linearly with the initial sarn concentration ($S_0$).
2. The consumption model $R(S_0) \approx 0.0051 \cdot S_0 + 0.1141$ accurately describes sarn depletion in the `circuit` instrument under the tested conditions.
3. The previously reported "constant" consumption rates [G04-P04] are specific artifacts of the concentration regimes tested in those studies.

### Data References
- run_78e7500b58d7 ($S_0=10$)
- run_510598da7406 ($S_0=20$)
- run_45597fecf1ea ($S_0=40$)

### Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P06: Non-Linear Sarn Consumption Dynamics in High-Flux Kiv Interactions in the Circuit Instrument
- G04-P07: Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument
