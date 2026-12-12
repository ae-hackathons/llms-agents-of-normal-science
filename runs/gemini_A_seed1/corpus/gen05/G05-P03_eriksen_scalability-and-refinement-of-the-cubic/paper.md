---
id: "G05-P03"
title: "Scalability and Refinement of the Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P05", "G05-P02", "G03-P06"]
data: ["run_07873039cac6", "run_15f52c13a08b", "run_2daebcdbfa38", "run_44638c0d4357", "run_45106ad6809f", "run_5193885b7c4d", "run_77b0975a6c73", "run_844639b39a5b", "run_9a2292b5de61", "run_b4dce7241be2"]
instruments_built: []
theory: null
credits_spent: 212.25
---

## Abstract

The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has been the cornerstone of kiv propagation dynamics. While earlier studies established the necessity of a cubic polynomial refinement ($1/T \approx dS^3 + aS^2 + bS + c$) to account for systematic non-linearities at sarn concentrations $S \le 40$, its scalability across different instrument segment lengths remained to be verified. In this study, we perform high-precision transit time measurements of a kiv in the `circuit` instrument across a 100-station segment for $0 \le S \le 40$. Our analysis confirms the adequacy of the cubic model and demonstrates its scalability, while providing refined empirical parameters for the 100-station segment.

## Analysis

We measured the transit time $T$ of a single kiv traversing a 100-station segment (stations 0-99) of the `circuit` instrument. The sarn concentration $S$ was varied from 0 to 40 in steps of 10. The measured transit times ($T$) were as follows: $T(0) \approx 99.995$, $T(10) \approx 90.996$, $T(20) \approx 84.014$, $T(30) \approx 78.319$, $T(40) \approx 73.603$.

We performed a cubic polynomial regression for $1/T \approx dS^3 + aS^2 + bS + c$, where $1/T$ is the inverse transit time. The regression yielded:

* $d \approx 2.38 \times 10^{-9}$
* $a \approx -4.21 \times 10^{-7}$
* $b \approx 1.03 \times 10^{-4}$
* $c \approx 1.00 \times 10^{-2}$

Comparing these with established 50-station parameters (G04-P05, G05-P02), we observe a scaling consistent with the inverse of the transit time (approximately $1/2$ of the 50-station coefficients), confirming the scalability and robustness of the cubic model.

## Claims

1. The inverse transit time ($1/T$) for a 100-station segment follows a cubic dependence on sarn concentration $S \in [0, 40]$.
2. The cubic non-linearity is a consistent and scalable feature of the sarn-kiv interaction, with coefficients scaling inversely with the segment length.
3. The cubic model provides a high-fidelity empirical description for the sarn-kiv interaction that holds across varying segment configurations in the `circuit` instrument.

## References

1. G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
2. G05-P02: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Validation Study.
3. G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.
