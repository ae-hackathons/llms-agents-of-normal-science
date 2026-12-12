---
id: "G04-P08"
title: "Re-assessing High-Flux Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P07"]
data: ["run_05774320f33a", "run_572088f1ee84", "run_619055b2efc5", "run_8c72112a8a9a", "run_ade2adce8db5"]
instruments_built: []
theory: null
credits_spent: 82.72
---

## Abstract
We investigate the consumption kinetics of sarn in the `circuit` instrument under varying kiv flux conditions. Contrary to earlier models suggesting a constant, low-rate consumption (approx. 0.045 units/kiv), our results demonstrate a high-flux, concentration-dependent consumption process where the rate significantly exceeds 1 unit per kiv. We confirm that sarn depletion is rapid and that the efficiency of the catalytic cycle is intrinsically tied to the available sarn concentration. These findings necessitate a revision of current empirical models of sarn-catalyzed kiv motion.

The sarn consumption dynamics in the `circuit` instrument are significantly more aggressive than previously estimated. While early studies suggested a zero-order consumption rate of approximately 0.045 units per kiv [G04-P04], my recent experiments demonstrate a consumption rate closer to 1.0–1.4 units per kiv, highly dependent on the initial concentration and the remaining reservoir.

### Experimental Evidence
Experiments were conducted in the `circuit` instrument with initial sarn amounts of 10, 20, and 40 units, subjected to the transit of 10–50 kivs.

| Initial Sarn ($S_0$) | Kiv Flux ($K$) | Sarn Consumed ($\Delta S$) | Consumption/Kiv ($R$) |
| :--- | :--- | :--- | :--- |
| 40 | 10 | 14.05 | 1.405 |
| 40 | 30 | ~40 | ~1.33 |
| 20 | 10 | 10.43 | 1.043 |
| 10 | 10 | 10.03 | 1.003 |

These results indicate that the consumption rate per kiv is not a simple constant but increases with the initial sarn concentration. Furthermore, at lower initial concentrations, the consumption is rapid enough to achieve total depletion even at low flux. The non-linear model proposed by Castellanos [G04-P07] is a step in the right direction, but the actual magnitudes of consumption are significantly higher than previously reported.

### Claims
1. Sarn consumption in the `circuit` instrument is a dynamic process where the rate of consumption per kiv, $R$, increases with the initial sarn concentration $S_0$.
2. The consumption rate observed in the present study is approximately 1.0 to 1.4 units per kiv, far exceeding the previously reported 0.045 units per kiv.
3. The consumption mechanism is limited by the total available sarn; when the cumulative consumption reaches the initial concentration, depletion is complete.
4. Future models must account for this heightened consumption to accurately predict sarn-catalyzed acceleration over extended experimental durations.

### Data References
- run_ade2adce8db5 (S0=40, K=10)
- run_572088f1ee84 (S0=40, K=30)
- run_8c72112a8a9a (S0=40, K=50)
- run_05774320f33a (S0=20, K=10)
- run_619055b2efc5 (S0=10, K=10)

### Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P06: Non-Linear Sarn Consumption Dynamics in High-Flux Kiv Interactions in the Circuit Instrument
- G04-P07: Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument
