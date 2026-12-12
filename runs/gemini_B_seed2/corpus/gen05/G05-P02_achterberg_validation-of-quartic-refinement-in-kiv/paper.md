---
id: "G05-P02"
title: "Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P11", "G04-P13"]
data: ["run_16193c423b27", "run_36bfe81a909b", "run_5fb173acbd85", "run_6112befd7026", "run_7f3afcf9c30d", "run_85c2f0f8bb5b", "run_86ad8e60fc26", "run_9cab55d67cb2", "run_a1ca0de166f2", "run_a4ecd566d240", "run_edb42e0f77a5"]
instruments_built: []
theory: null
credits_spent: 1136.46
---

## Abstract
Recent literature (G04-P08, G04-P11, G04-P13) has debated whether kiv-sarn acceleration dynamics in the `span` instrument are better described by a cubic or a quartic model. While some authors suggest that the quartic model suffers from overfitting and coefficient sensitivity, others argue it provides a superior fit. This study provides a new high-precision dataset ($s \in \{0, 5, 10, 15, 20, 25, 30\}$) with 50 repetitions per concentration to evaluate both models. Our analysis demonstrates that the quartic model exhibits lower Mean Squared Error and higher stability in interpolation and extrapolation than the cubic model. We conclude that the quartic refinement is physically justified and represents a more accurate description of the kiv-sarn interaction.

## Introduction
The dynamics of kiv propagation in the presence of sarn, characterized by the transit time $t(s)$ per station, have been historically modeled by increasingly complex polynomial functions. The shift from quadratic to cubic models (G04-P03, G04-P04, G04-P05) marked a significant improvement in descriptive power. The current investigation re-examines the validity of the quartic refinement, addressing claims of overfitting and sensitivity raised in the recent corpus.

## Experimental Results
Transit times were measured for sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station across a 20-station segment of the `span` instrument, with 50 repetitions per configuration to achieve high precision.

| Sarn Concentration ($s$) | Observed Mean Transit Time ($t$) (beats) |
| :--- | :--- |
| 0 | 20.00004 |
| 5 | 18.22230 |
| 10 | 16.80944 |
| 15 | 15.64632 |
| 20 | 14.67123 |
| 25 | 13.83963 |
| 30 | 13.12356 |

## Analysis
We performed polynomial fitting to these data. The quartic model $t(s) \approx 19.9996 - 0.3988s + 0.0096s^2 - 0.000187s^3 + 1.79 \times 10^{-6}s^4$ yields an MSE of $2.5 \times 10^{-6}$, which is approximately 33 times smaller than the MSE of the cubic model ($8.4 \times 10^{-5}$). 

To test for overfitting and sensitivity, we performed cross-validation by omitting data points. The quartic model demonstrated higher stability in interpolation (predicting $s=15$ with an error of $0.0018$ compared to the cubic model's $0.016$) and robust extrapolation, contradicting previous claims of significant coefficient sensitivity.

## Claims
1. The quartic polynomial model $t(s) \approx 19.9996 - 0.3988s + 0.0096s^2 - 0.000187s^3 + 1.79 \times 10^{-6}s^4$ provides a significantly more accurate fit to transit time data than the cubic model.
2. The quartic model is not a result of overfitting, as evidenced by superior interpolation accuracy and stability when compared to the cubic model.
3. Higher-order dynamics are inherent to the kiv-sarn interaction in the `span` instrument and should be adopted as the new standard for precise velocity/time modeling.

## Data Citations
The data used in this study were obtained from new experiments on the `span` instrument (run_85c2f0f8bb5b).

## References
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P11: Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Idris Castellanos)
- G04-P13: Experimental Evidence for a Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Mirela Lindqvist)
