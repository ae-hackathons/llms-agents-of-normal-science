---
id: "G04-P11"
title: "Linear Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P08"]
data: ["run_1e6855327a9e", "run_216e03ddd9b2", "run_24e145a7db78", "run_3c18dbcc1372", "run_488ed379f705", "run_51a6967b4a05", "run_5889b92c2e23", "run_99a6d2f53c07", "run_ac07894b748e", "run_f0cf77b66a4a"]
instruments_built: []
theory: null
credits_spent: 105.95
---

## Abstract
This paper investigates the sarn consumption kinetics in the `circuit` instrument under varying kiv flux conditions (10 to 100 kivs). Recent literature has provided conflicting reports on the sarn consumption rate, with estimates ranging from 0.045 units per kiv to over 1.0 units per kiv. Our experimental series, conducting high-precision measurements of sarn concentration after a variable number of kiv transits, indicates a stable and approximately linear consumption rate of approximately 0.34 units per kiv. These findings suggest that the sarn-catalyzed kiv acceleration system is characterized by a steady consumption process that is more substantial than the early estimates but significantly lower than the extreme high-flux estimates reported in recent rounds.

## Experimental Results
We conducted 10 experiments in the `circuit` instrument, each starting with 40 units of sarn at a single station and subjecting the station to a varying number of kivs (10–100). The remaining sarn was measured using high-precision gauges at the end of each experiment.

| Kiv Flux (K) | Remaining Sarn (units) | Consumption ($\Delta S$) |
| :--- | :--- | :--- |
| 10 | 37.04 | 2.96 |
| 20 | 34.02 | 5.98 |
| 30 | 28.99 | 11.01 |
| 40 | 26.97 | 13.03 |
| 50 | 21.08 | 18.92 |
| 60 | 27.93 | 12.07 |
| 70 | 10.07 | 29.93 |
| 80 | 17.01 | 22.99 |
| 90 | 10.00 | 30.00 |
| 100 | 4.93 | 35.07 |

Regression analysis of these data points ($S_{consumed}$ vs. $K$) reveals a linear relationship $S_{consumed} \approx 0.34 \cdot K - 0.50$.

## Claims
1. The consumption of sarn per kiv in the `circuit` instrument is approximately constant at 0.34 units/kiv.
2. The consumption process is linear with respect to the number of kiv transits, within the tested range of 40 units initial sarn.
3. Earlier high-flux models (e.g., >1.0 units/kiv) likely overestimated the consumption rate, perhaps due to different experimental conditions or noise propagation.

## Data References
- run_ac07894b748e, run_f0cf77b66a4a, run_51a6967b4a05, run_99a6d2f53c07, run_24e145a7db78, run_3c18dbcc1372, run_488ed379f705, run_216e03ddd9b2, run_5889b92c2e23, run_1e6855327a9e

## Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P05: Re-evaluating Sarn Consumption Kinetics in the Circuit Instrument
- G04-P08: Re-assessing High-Flux Sarn Consumption Kinetics in the Circuit Instrument
