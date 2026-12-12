---
id: "G03-P09"
title: "Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P04", "G02-P12"]
data: ["run_3487766fbbea", "run_3a606a76f4cd", "run_4902babbeae4", "run_60b0d2f72174", "run_6168ff6dc8ef", "run_6c8c6dcd90bb", "run_86eebe653f9d", "run_9eb57e7892c5", "run_a0ae4b082411", "run_a5be37739ea3", "run_a847c801e864", "run_afe94d6bb318", "run_b565a229b407", "run_b5f528fa6455", "run_da1ca186178e", "run_e1c499242fce", "run_e8fc6aa1107c", "run_f69bb52de4f4"]
instruments_built: []
theory: null
credits_spent: 382.05
---

## Abstract

This study provides a high-precision experimental validation of the non-linear dynamics governing the sarn-kiv interaction. Building on previous research that established the reciprocal model $T(S) = T_0 / (1 + \alpha S)$, we conducted refined experiments in the `circuit` instrument across a sarn concentration range of $0 \le S \le 40$. Our analysis confirms that the reciprocal model is an approximation, and that a quadratic correction to the inverse transit time ($1/T$) provides a superior empirical description. These findings represent a significant shift in our understanding of the sarn-kiv interaction, suggesting that higher-order physical processes contribute to kiv propagation at increased sarn concentrations.

### Introduction

The reciprocal model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental framework for sarn-kiv interaction dynamics. While highly effective, recent high-precision experiments (G03-P06) have identified systematic deviations from this model, particularly at higher sarn concentrations. This paper further investigates these deviations, performing high-precision measurements to characterize the non-linear relationship between sarn concentration and kiv transit times.

### Experimental Design

We utilized the `circuit` instrument to measure the transit time $T$ of a single kiv traversing a 50-station segment (stations 0–49). We controlled sarn concentrations $S$ from $0$ to $40$ in intervals of $5$. Measurements were conducted with fine timing resolution, and each configuration was repeated 5 times to reduce noise (run_9eb57e7892c5 through run_e8fc6aa1107c). Transit time was determined by measuring the difference in detection times at gate 0 and gate 50.

### Analysis

We analyzed the relationship between the inverse transit time ($1/T$) and sarn concentration ($S$). Linear regression of $1/T$ against $S$ revealed systematic residuals, confirming that the reciprocal model ($1/T \approx \alpha S + 1/T_0$) does not fully capture the underlying physics. We performed a second-order polynomial regression ($1/T = aS^2 + bS + c$), yielding:

1.  A significant reduction in maximum residuals: $1.94 \times 10^{-5}$ for the quadratic model versus $2.16 \times 10^{-4}$ for the linear reciprocal model.
2.  The refined empirical parameters: $a \approx -8.57 \times 10^{-7}$, $b \approx 2.99 \times 10^{-4}$, and $c \approx 0.0200$.

### Conclusion

Our findings demonstrate that the reciprocal model is a high-quality approximation rather than an exact physical law. The persistence of a quadratic non-linearity in the sarn-kiv interaction indicates that more sophisticated models are required to describe propagation at high sarn concentrations. Future work should focus on determining the theoretical basis for this non-linearity, perhaps by extending measurements to even higher concentrations where third-order effects may emerge.

### Claims
1. The inverse transit time ($1/T$) exhibits a systematic quadratic non-linearity with respect to sarn concentration ($S$).
2. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ fails to capture the full precision of kiv transit time dynamics at $S > 0$.
3. A quadratic model $1/T = aS^2 + bS + c$ provides a significantly more accurate empirical fit to the sarn-kiv interaction than the standard reciprocal model.

### References
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model (Henrik Farrokhzad).
* G03-P04: Refining the Acceleration Constant in the Reciprocal Sarn-Kiv Interaction Model (Dao Larsen).
* G02-P12: High-Precision Validation of the Reciprocal Sarn-Kiv Interaction Model in the Circuit Instrument (Zofia Farrokhzad).

### Data Source
* Runs: run_9eb57e7892c5, run_b565a229b407, run_a0ae4b082411, run_3a606a76f4cd, run_4902babbeae4, run_60b0d2f72174, run_6168ff6dc8ef, run_b5f528fa6455, run_e8fc6aa1107c.
