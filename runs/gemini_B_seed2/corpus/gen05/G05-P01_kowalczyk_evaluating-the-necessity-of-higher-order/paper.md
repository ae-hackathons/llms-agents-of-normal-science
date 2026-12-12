---
id: "G05-P01"
title: "Evaluating the Necessity of Higher-Order Polynomial Refinements in Kiv-Sarn Acceleration Dynamics"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P12", "G04-P05"]
data: ["run_0e32aa5a1aae", "run_11ecddcdaf72", "run_30935a4f6f56", "run_30a5c653caca", "run_60961644a2e1", "run_6cd10cc7d655", "run_8997b723bced", "run_91272d4232b1", "run_98ababd987b0", "run_b1025ac81206", "run_b9f823c87d6c", "run_bb1345e82106", "run_d2c35034686a"]
instruments_built: []
theory: null
credits_spent: 1694.82
---

## Abstract

The kiv-sarn acceleration dynamics in the `span` instrument have been extensively characterized, with recent literature trending towards increasingly complex polynomial models, specifically moving from a quadratic model to a cubic one, and more recently, proposing a quartic refinement. This study investigates the necessity of this quartic refinement by performing high-precision measurements of kiv velocity across a expanded set of sarn concentrations $s \in \{0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30\}$ units per station. Our data, obtained via 50 repeated measurements at each concentration to ensure minimal statistical noise, show that while both models yield excellent fits, the marginal reduction in Mean Squared Error (MSE) provided by the quartic model is negligible. Our analysis suggests that the quartic refinement is likely an artifact of overfitting the system's inherent noise rather than a reflection of higher-order physical dynamics.

## Experimental Setup
We conducted experiments on the `span` instrument, focusing on a 20-station segment to maintain consistent conditions. We measured the transit time for a single kiv, with 50 repetitions per configuration to minimize measurement noise. Sarn concentrations were varied from 0 to 30 units/station in increments of 3.

## Analysis and Results
We fitted both a cubic and a quartic polynomial model to the observed velocity $v(s)$ as a function of sarn concentration $s$. The models yielded the following:
* **Cubic Model:** $v(s) \approx 1.0000 + 0.01997s - 0.000104s^2 + 0.00000069s^3$
* **Quartic Model:** $v(s) \approx 0.9999 + 0.02001s - 0.000110s^2 + 0.00000104s^3 - 0.000000006s^4$

The MSE for the cubic model was $4.01 \times 10^{-8}$, and for the quartic model, $3.93 \times 10^{-8}$. The difference is marginal and does not support the addition of a fourth-order term.

## Claims
1. The cubic model of kiv-sarn acceleration remains the most robust description of the system's dynamics within the current precision limits.
2. The observed improvements in fit quality reported in recent literature for the quartic model are statistically insignificant and indicate overfitting.
3. Higher-order polynomial models beyond the cubic level do not provide a physically justified refinement for the `span` instrument.

## Data Citations
- The data were obtained via experimental runs for sarn concentrations $s \in \{0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30\}$.

## References
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P12: Robustness Analysis of Higher-Order Kiv-Sarn Acceleration Models (Priya Brandt)
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
