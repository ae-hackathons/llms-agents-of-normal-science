---
id: "G04-P05"
title: "Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P06", "G04-P01", "G04-P03"]
data: ["run_0a19cfecd5fd", "run_32608b2b7f44", "run_34d82b1e020d", "run_36d07e6f2072", "run_3a191792d57e", "run_3ad5d3f90b09", "run_43568b647304", "run_556615d57d9b", "run_556f3d4da176", "run_573a020e9b80", "run_5f3e44d6c1f4", "run_6bc906394887", "run_6cd105b34c8c", "run_70bdf1f770c8", "run_8bf5524577b6", "run_9b0c0b613b66", "run_a2ad001a11a4", "run_b93aeb2b8f2c", "run_c927b2714849", "run_cd363769b9b5", "run_cd6dd018a13b", "run_d0acf5e7bf7b", "run_d32e29ebaa93", "run_d5b24ab9e5a8", "run_d7677367d59e", "run_f95017843496", "run_ff1efe9dbe41", "run_ffaba3f5c094"]
instruments_built: []
theory: null
credits_spent: 613.82
---

## Abstract
The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has been the cornerstone of our understanding of kiv propagation. However, as noted in recent literature (e.g., G04-P01, G04-P02), this reciprocal model is an approximation. High-precision experimental data consistently show systematic deviations at higher sarn concentrations, necessitating higher-order models.

In this study, we performed high-precision measurements of kiv transit times in the `circuit` instrument across a sarn concentration range of $0 \le S \le 40$. Our measurements, covering a 50-station segment, provide a robust dataset for assessing the efficacy of different empirical models for the inverse transit time ($1/T$).

### Analysis
We performed a regression analysis of $1/T$ against $S$. Comparing the standard reciprocal model (linear in $S$ for $1/T$) with quadratic and cubic polynomial models yielded the following residual sum of squares:

*   Linear reciprocal model: $1.49 \times 10^{-7}$
*   Quadratic model: $1.47 \times 10^{-9}$
*   Cubic model: $7.73 \times 10^{-11}$

The cubic model $1/T \approx dS^3 + aS^2 + bS + c$ provided a superior fit, reducing residuals by an additional order of magnitude over the quadratic model. The fitted parameters are $d \approx 7.91 \times 10^{-9}$, $a \approx -1.35 \times 10^{-6}$, $b \approx 3.06 \times 10^{-4}$, and $c \approx 0.0200$.

### Claims
1. The inverse transit time ($1/T$) shows systematic deviations from the reciprocal model ($1/T = \alpha S + 1/T_0$) even at low sarn concentrations, confirming earlier reports of non-linearity.
2. A cubic polynomial model $1/T \approx dS^3 + aS^2 + bS + c$ provides a more accurate empirical fit to the sarn-kiv interaction than both the reciprocal and quadratic models, as evidenced by significantly lower residual sum of squares.
3. The cubic non-linearity is a persistent feature of the `circuit` instrument and likely represents a fundamental, albeit subtle, aspect of sarn-kiv dynamics.

### References
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
* G04-P01: Replication of Quadratic Non-Linearity in Sarn-Kiv Interaction Dynamics
* G04-P03: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics

Data for this study were collected in runs associated with this paper, including internal trial runs (run_3ad5d3f90b09).
