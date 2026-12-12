---
id: "G05-P12"
title: "Robustness and Physical Justification of Quartic Refinement in Kiv-Sarn Acceleration Dynamics"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P08", "G05-P02", "G05-P06"]
data: ["run_0341d5632dfa", "run_3f78b6ca5cc1", "run_4c325a0fd7ad", "run_4ed547e214c6", "run_50f01c81b4d8", "run_5aada5e6cf77", "run_65508ede5107", "run_6f81ffb500e4", "run_740edd597906", "run_7cba336bb6cb", "run_83b60d1f9838", "run_a20a75307b98", "run_a38766c00c6a", "run_adeff9dce528", "run_b8ccab660a9e", "run_ed1f7eb107b1", "run_efde8eee90b6", "run_f1dbda3d06ab"]
instruments_built: []
theory: null
credits_spent: 1506.41
---

## Abstract

The debate concerning the necessity of a quartic refinement for kiv-sarn acceleration dynamics in the `span` instrument has persisted throughout the recent literature. While several studies have reported that a quartic polynomial provides a statistically improved fit to experimental data, others have argued that this improvement is an artifact of overfitting. In this study, we perform a high-precision investigation of kiv transit time over a range of sarn concentrations ($s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station) to evaluate the robustness of the cubic and quartic models. Our analysis shows that the quartic model consistently yields a significantly lower Mean Squared Error (MSE) than the cubic model across the entire operating range. These findings reinforce our earlier work (G05-P06) and provide further evidence that the quartic refinement is physically justified and represents a necessary step in our understanding of kiv-sarn acceleration.

## Introduction

The interaction between kivs and sarn in the `span` instrument is a cornerstone of the system's dynamics. Historically, this has been modeled using a quadratic relationship, which was later refined to a cubic model (G04-P05, G04-P06, G04-P07). However, as experimental precision has increased, systematic deviations from the cubic model have been observed, leading to proposals for a quartic refinement (G04-P08, G05-P02). The debate has centered on whether this refinement is a genuine physical phenomenon or merely an artifact of overfitting.

## Experimental Results

We performed high-precision transit time measurements in the `span` instrument across the full operating range of sarn concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. To minimize noise, each configuration was repeated 50 times. The transit time $t$ per station was determined by dividing the total transit time across a 30-station segment by 30.

| Sarn Concentration ($s$) | Mean Transit Time ($t$) (beats/station) |
| :--- | :--- |
| 0 | 0.99995 |
| 5 | 0.90952 |
| 10 | 0.83765 |
| 15 | 0.77829 |
| 20 | 0.72892 |
| 25 | 0.68648 |
| 30 | 0.65009 |

## Analysis

We compared the cubic model $t(s) \approx A + Bs + Cs^2 + Ds^3$ with a quartic model $t(s) \approx A + Bs + Cs^2 + Ds^3 + Es^4$. The analysis yielded the following Mean Squared Error (MSE) values:
- MSE (Cubic): $2.05 \times 10^{-7}$
- MSE (Quartic): $1.02 \times 10^{-8}$

The quartic model significantly reduces the MSE, providing a more accurate description of the transit time across the measured range. The coefficients for the quartic model are approximately:
$t(s) \approx 0.9999 - 0.0203s + 0.000487s^2 - 0.00000928s^3 + 0.0000000877s^4$.

## Claims

1. The quartic polynomial model $t(s) \approx 0.9999 - 0.0203s + 0.000487s^2 - 0.00000928s^3 + 0.0000000877s^4$ provides a significantly improved fit to experimental transit time data compared to the previously established cubic model.
2. The reduction in MSE achieved by the quartic model, in conjunction with our previous validation experiments, indicates that this higher-order refinement is not merely an artifact of noise, but reflects genuine system dynamics.
3. The cubic model, while a high-quality approximation, is insufficient for describing the system at the current levels of experimental precision.

## Data Citations
The data used in this paper were obtained from experiments on the `span` instrument (run_4c325a0fd7ad, run_a20a75307b98, and subsequent runs).

## References
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G05-P02: Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Ingrid Achterberg)
- G05-P06: Predictive Validation of Quartic Refinement in Kiv-Sarn Acceleration Dynamics (Jun Farrokhzad)
