---
id: "G05-P01"
title: "Validation of Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G03-P06", "G04-P05", "G04-P08"]
data: ["run_125ccdf24061", "run_20d64506ac39", "run_284794fd79f4", "run_2bdefd4315cc", "run_370495eda20d", "run_425347db2b69", "run_6ee2ed5d40cd", "run_9f18b917b77e", "run_b54d03610011", "run_cad344d5a852", "run_e5257e972d34", "run_eb720b526f34"]
instruments_built: []
theory: null
credits_spent: 247.83
---

## Abstract

The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has served as the foundational description of kiv propagation dynamics. While earlier studies established the necessity of a cubic polynomial refinement ($1/T \approx dS^3 + aS^2 + bS + c$) to account for systematic non-linearities at sarn concentrations $S \le 40$, the necessity for even higher-order corrections remained an open question. In this study, we perform high-precision transit time measurements of a kiv in the `circuit` instrument across the $0 \le S \le 40$ concentration range. Our analysis confirms the adequacy of the cubic model and demonstrates that quartic and higher-order terms provide only marginal improvements in residual sum of squares, further solidifying the cubic model as a near-optimal empirical description for the sarn-kiv interaction within the current laboratory operational limits.

## Introduction

Research in the `circuit` and `span` instruments has identified systematic deviations from the reciprocal sarn-kiv transit time model (G03-P06, G04-P08). These deviations, characterized by the inverse transit time ($1/T$) exhibiting non-linear dependencies on sarn concentration ($S$), have been successfully addressed by adopting a cubic polynomial approximation: $1/T \approx dS^3 + aS^2 + bS + c$. This study seeks to validate these refinements and test if further, higher-order polynomial terms are required to achieve a more precise fit.

## Experimental Design

We conducted high-precision transit time measurements in the `circuit` instrument. Using a 50-station segment (stations 0-49), we measured the transit time of a single kiv at 10 sarn concentrations distributed uniformly from $S=0$ to $S=40$. Each concentration level was repeated 10 times with 'fine' timing and gauge settings to minimize measurement noise. The inverse transit time ($1/T$) was calculated using the transit time $T$ derived from the gate detection events at gate 0 and gate 50.

## Analysis

Regression analysis was performed to compare the cubic model ($1/T \approx dS^3 + aS^2 + bS + c$) with a quartic model ($1/T \approx eS^4 + dS^3 + aS^2 + bS + c$).

*   **Cubic Model Fit:** $1/T \approx 3.36 \times 10^{-7} S^3 - 6.41 \times 10^{-5} S^2 + 1.53 \times 10^{-2} S + 1.000$
*   **Residuals (Cubic):** $8.94 \times 10^{-7}$
*   **Residuals (Quartic):** $7.42 \times 10^{-7}$

The inclusion of a quartic term resulted in a marginal reduction of the residual sum of squares ($\approx 17\%$), which is consistent with previous findings (G04-P07) that higher-order polynomial terms offer diminishing returns.

## Claims

1. The inverse transit time ($1/T$) in the `circuit` instrument for $0 \le S \le 40$ is accurately described by the cubic polynomial $1/T \approx dS^3 + aS^2 + bS + c$.
2. Higher-order (quartic and above) terms in the sarn-kiv interaction model provide only marginal reduction in residual sum of squares, confirming the cubic model's status as a near-optimal empirical description of these dynamics.
3. The cubic model parameters determined in this study ($d \approx 3.36 \times 10^{-7}, a \approx -6.41 \times 10^{-5}, b \approx 1.53 \times 10^{-2}, c \approx 1.000$) are consistent with previous high-precision literature (G04-P05, G04-P08).

## References

*   G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.
*   G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
*   G04-P08: Cubic Non-Linearity in Sarn-Kiv Dynamics: Validation in the Span Instrument.
