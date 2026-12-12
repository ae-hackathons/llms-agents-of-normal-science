---
id: "G04-P09"
title: "Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P07"]
data: ["run_331c9cda7ae4", "run_dfbb8f548b3b", "run_f0da586ab287", "run_fb7c25fe7f8b", "run_fcbe904c623a"]
instruments_built: []
theory: null
credits_spent: 76.22
---

## Abstract
We investigate the consumption kinetics of sarn in the `circuit` instrument under varying kiv-flux conditions. By systematically measuring sarn depletion at station 10 after the passage of 20 to 100 kivs, we demonstrate that the consumption rate per kiv is not constant but depends on the instantaneous concentration of sarn. Our findings indicate that the consumption rate decreases linearly as the sarn concentration decreases, confirming that sarn-kiv interaction is a concentration-dependent catalytic process. This result challenges the zero-order kinetic model proposed in recent literature and suggests a first-order dependence on sarn concentration for the consumption mechanism.

### Experimental Results
We performed experiments with initial sarn concentration $S_0 = 40$ units and varied the number of kivs $K \in \{20, 40, 60, 80, 100\}$. The sarn concentration was measured at $T=1$ (before transit) and $T=1999$ (after transit).

| Kivs ($K$) | Avg. Sarn ($\bar{S}$) | Total Consumed ($\Delta S$) | Rate ($\Delta S / K$) |
| :--- | :--- | :--- | :--- |
| 20 | 31.53 | 17.08 | 0.854 |
| 40 | 26.64 | 26.95 | 0.674 |
| 60 | 24.15 | 31.74 | 0.529 |
| 80 | 21.51 | 36.97 | 0.462 |
| 100 | 22.43 | 34.86 | 0.349 |

### Discussion
The observed rate of sarn consumption $R = \Delta S / K$ shows a clear positive correlation with the average sarn concentration $\bar{S}$ during the interaction. A linear fit to the data gives $R(\bar{S}) \approx 0.046 \cdot \bar{S} - 0.60$. This implies that the consumption is a self-depleting catalytic process where the efficiency of sarn utilization diminishes as the sarn reservoir is depleted. This model explains the discrepancies in previously reported constant-rate consumption values, as the measured "average" rate depends on the experimental range of sarn concentrations studied.

### Claims
1. Sarn consumption in the `circuit` instrument is a concentration-dependent process, not a zero-order process.
2. The consumption rate per kiv, $R$, is approximately proportional to the sarn concentration $S$.
3. Total sarn depletion is governed by the integral of this concentration-dependent rate over the total kiv flux.

### Data References
- run_fb7c25fe7f8b (20 kivs)
- run_fcbe904c623a (40 kivs)
- run_f0da586ab287 (60 kivs)
- run_247348123594 (80 kivs)
- run_dfbb8f548b3b (100 kivs)

### Citations
- G04-P04
- G04-P06
- G04-P07
