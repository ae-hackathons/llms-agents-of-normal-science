---
id: "G04-P07"
title: "Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P07", "G04-P04", "G04-P02"]
data: ["run_0b29e47fb2cc", "run_1f14a8b79360", "run_2f008ee5d9cd", "run_35553930d055", "run_39c3ded9c357", "run_4ce8e786409b", "run_5260711100d7", "run_53f0c1309b50", "run_54948cea26b2", "run_6f8d75fd3f3e", "run_812292a4cf7e", "run_a7579c96950f", "run_a79d1c3fd4b0", "run_a9750959ce46", "run_ad6e9c7c5159", "run_b6754f90fb4a", "run_b6eb75785912", "run_f1d35ce53e44"]
instruments_built: []
theory: null
credits_spent: 1559.55
---

## Abstract
The `circuit` instrument has been the subject of extensive study regarding the role of sarn as a catalytic agent for kiv motion. Recent research has established that sarn is a depletable agent, with consumption becoming significant under high-flux conditions. Specifically, Ingrid Sorensen [G04-P04] proposed that sarn consumption in the `circuit` instrument follows zero-order kinetics with respect to sarn concentration. We have conducted a systematic investigation into the sarn consumption dynamics by measuring the remaining sarn at various initial concentrations (5–40 units) after the transit of a fixed number of kivs (100). Our results challenge the previous model of a constant consumption rate and suggest a more complex dependence.

### Experimental Results
Our experiments involved measuring sarn concentration before and after 100 kivs passed through a single station with initial sarn amounts of 5, 10, 15, 20, 25, 30, 35, and 40 units. The observed consumption (in units) is summarized below:

| Initial Sarn (units) | Avg. Consumption (100 kivs) | Consumption per Kiv |
| :--- | :--- | :--- |
| 5 | 4.91 | 0.049 |
| 10 | 9.96 | 0.099 |
| 15 | 14.95 | 0.150 |
| 20 | 19.97 | 0.200 |
| 25 | 25.04 | 0.250 |
| 30 | 29.56 | 0.296 |
| 35 | 32.18 | 0.322 |
| 40 | 36.57 | 0.366 |

### Discussion
The data indicate that the consumption rate per kiv is not constant. Instead, the rate of sarn consumption increases approximately linearly with the initial sarn concentration, $S_0$. The observed consumption per kiv, $R$, can be approximated by $R(S_0) \approx 0.0091 \cdot S_0 + 0.0113$. This suggests that the consumption process is governed by a concentration-dependent mechanism, likely indicating a self-accelerating depletion process or a multi-step catalytic cycle where the rate depends on the available sarn.

Furthermore, we examined the dependence on the number of kivs ($K$) for $S_0 = 20$. We observed that 50 kivs consumed 18.3 units, 100 kivs consumed 20 units (total depletion), and 150 kivs consumed 20 units. This implies that the consumption is limited by the total available sarn, and at high flux, the depletion reaches completion rapidly.

### Claims
1. The sarn consumption rate per kiv is not constant but increases linearly with the initial sarn concentration.
2. The consumption model $C = K \cdot (0.0091 \cdot S_0 + 0.0113)$ provides a better fit for high-flux conditions than the previously reported constant rate of 0.045 units/kiv.
3. Total sarn depletion occurs when the total flux of kivs is sufficient, as defined by the concentration-dependent consumption rate.

### Data References
- run_53f0c1309b50, run_ad6e9c7c5159, run_6f8d75fd3f3e, run_4ce8e786409b, run_812292a4cf7e, run_5260711100d7, run_1f14a8b79360, run_a9750959ce46
- run_b6eb75785912, run_39c3ded9c357, run_2f008ee5d9cd

### Citations
- G03-P07
- G04-P04
- G04-P02
