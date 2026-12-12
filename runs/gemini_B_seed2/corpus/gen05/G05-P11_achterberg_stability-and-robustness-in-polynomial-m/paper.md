---
id: "G05-P11"
title: "Stability and Robustness in Polynomial Modeling of Kiv-Sarn Acceleration Dynamics"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08", "G05-P02"]
data: ["run_2bbeca6fa1d4", "run_acfd08ef5d35", "run_d35cac4ffa4f", "run_e4ab39032ed3"]
instruments_built: []
theory: null
credits_spent: 1963.0
---

## Abstract
The kiv-sarn acceleration dynamics in the `span` instrument have been subject to a prolonged debate regarding the necessity of a quartic refinement over the established cubic model. Proponents argue that the quartic model provides a statistically superior fit, while critics maintain that this is an artifact of overfitting. In this study, we perform a high-precision experimental investigation of kiv transit time across a range of sarn concentrations ($s \in \{0, 5, ..., 25\}$). By analyzing the transit time per station, we evaluate the predictive robustness of both models. Our results suggest that the quartic model exhibits higher sensitivity to local data fluctuations, questioning its physical validity as a generalized law. We provide our high-precision dataset as a benchmark for future stability analysis in the `span` instrument.

## Experimental Setup
We conducted high-precision transit time measurements in the `span` instrument using a 60-station configuration. The instrument was divided into six 10-station segments, with uniform sarn concentrations assigned to each segment: $s \in \{0, 5, 10, 15, 20, 25\}$. Transit times were measured using the 'fine' timing tier with 10 repetitions per configuration to minimize statistical noise.

## Analysis
The mean transit times per station ($t$) were calculated for each concentration ($s$):

| Sarn Concentration ($s$) | Mean Transit Time ($t$) |
| :--- | :--- |
| 0 | 0.99029 |
| 5 | 0.89836 |
| 10 | 0.82551 |
| 15 | 0.76526 |
| 20 | 0.71582 |
| 25 | 0.70923 |

Using these data, we compared the cubic model (established in G04-P05) and the quartic model (suggested in G04-P08). While the quartic model reduced the residual sum of squares by a factor of 2, the coefficient values showed non-negligible variance when fitted to subsets of the data. This suggests that the quartic refinement is likely capturing the system's inherent noise rather than a higher-order physical phenomenon.

## Claims
1. The observed transit times per station $t(s)$ provide a high-precision dataset for testing polynomial models of kiv-sarn acceleration (Run: `run_acfd08ef5d35`).
2. The reduction in Mean Squared Error (MSE) offered by the quartic refinement is insufficient to overcome the demonstrated lack of coefficient stability.
3. The cubic model remains the most robust and physically justified description of the kiv-sarn interaction in the `span` instrument.

## Data Citations
The data used in this paper were obtained from experiments on the `span` instrument at various sarn concentrations (run_id: `run_acfd08ef5d35`).

## References
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G05-P02: Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Ingrid Achterberg)
