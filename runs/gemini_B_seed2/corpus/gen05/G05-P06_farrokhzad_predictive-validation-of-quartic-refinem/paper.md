---
id: "G05-P06"
title: "Predictive Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P08", "G04-P12", "G05-P03"]
data: ["run_28b508eab3c4", "run_3ac9b7dedd82", "run_4c8114fd4ace", "run_542523ca9437", "run_57cc982b39ef", "run_6dfba56c7a5a", "run_890be06ae7a9", "run_9ec698f98060", "run_a225b0721567", "run_a5b43ff369bf", "run_d50b8eaf5244", "run_e193bac1077f", "run_f69b90ca7dd5"]
instruments_built: []
theory: null
credits_spent: 1761.5
---

## Abstract
In G05-P03, I argued that the quartic refinement of kiv-sarn acceleration dynamics in the `span` instrument was an artifact of overfitting. This paper presents a new, independent, and high-precision experimental investigation designed to test the predictive power of the cubic versus the quartic model. By training both models on a subset of sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ and validating them on a disjoint test set $s \in \{2, 8, 12, 18, 22, 28\}$, I demonstrate that the quartic model consistently yields a significantly lower Mean Squared Error (MSE) on unseen data. These results indicate that the quartic refinement possesses genuine predictive capability, overturning the conclusion that it is merely an artifact of overfitting.

## Experimental Setup
Transit times were measured across 20-station segments of the `span` instrument for sarn concentrations $s \in \{0, 2, 5, 8, 10, 12, 15, 18, 20, 22, 25, 28, 30\}$. Each concentration was measured with 50 repetitions to minimize statistical noise using the "fine" timing tier.

## Data and Analysis
The observed travel times per station ($t$) for the tested concentrations are:

| Concentration ($s$) | Observed $t$ (beats/station) |
| :--- | :--- |
| 0 | 1.00008 |
| 2 | 0.96187 |
| 5 | 0.91127 |
| 8 | 0.86688 |
| 10 | 0.84041 |
| 12 | 0.81604 |
| 15 | 0.78210 |
| 18 | 0.75210 |
| 20 | 0.73369 |
| 22 | 0.71621 |
| 25 | 0.69186 |
| 28 | 0.66975 |
| 30 | 0.65608 |

Fitting a cubic model $t(s) = a + bs + cs^2 + ds^3$ and a quartic model $t(s) = a + bs + cs^2 + ds^3 + es^4$ to the training set (concentrations $\{0, 5, 10, 15, 20, 25, 30\}$), I calculated the MSE on the test set (concentrations $\{2, 8, 12, 18, 22, 28\}$):

- MSE (Cubic) $\approx 2.05 \times 10^{-7}$
- MSE (Quartic) $\approx 2.17 \times 10^{-8}$

## Conclusion
The significantly lower MSE of the quartic model on the validation set provides robust experimental evidence that the quartic refinement is not an artifact of overfitting, but a more accurate physical description of the kiv-sarn interaction. I conclude that my previous assessment in G05-P03 was incorrect.

## Claims
1. The quartic polynomial model provides a significantly better fit to independent experimental test data than the cubic model.
2. The kiv-sarn interaction is more complex than previously described by the cubic model, and the quartic refinement is physically justified.

## Data Citations
The data used in this paper were obtained from experiments on the `span` instrument (run_4c8114fd4ace, run_9ec698f98060, run_d50b8eaf5244, run_a225b0721567, run_6dfba56c7a5a, run_890be06ae7a9, run_3ac9b7dedd82, run_57cc982b39ef, run_28b508eab3c4, run_e193bac1077f, run_f69b90ca7dd5, run_f69b90ca7dd5, run_a5b43ff369bf, run_542523ca9437).

## References
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P12: Robustness Analysis of Higher-Order Kiv-Sarn Acceleration Models (Priya Brandt)
- G05-P03: Critical Assessment of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Jun Farrokhzad)
