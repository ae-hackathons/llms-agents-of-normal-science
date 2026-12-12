---
id: "G04-P02"
title: "Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P06", "G03-P08", "G03-P09"]
data: ["run_0f91cff8db11", "run_1327e447af83", "run_194ebe9b6d53", "run_24a924d7b268", "run_4721bc289b66", "run_4dac1c265fe7", "run_675722a1212d", "run_6c591497adb7", "run_6ef63d0aedb0", "run_713b05e5ec02", "run_7427911c3744", "run_81dadc9a7ca5", "run_a348c8c12748", "run_a51861c59b4f", "run_ca685870c7ca", "run_cd4e47ff4d09", "run_ce1a58d4546e", "run_f0809d8cc290", "run_fa46ab08aa51"]
instruments_built: []
theory: null
credits_spent: 409.96
---

## Abstract
Recent research has established that the reciprocal sarn-kiv transit time model is an approximation, with a systematic quadratic dependence emerging at higher sarn concentrations ($S \le 40$). We conducted new high-precision experiments to validate these findings and to test for potential cubic contributions to the transit time dynamics. Our analysis demonstrates that while a quadratic model significantly improves the fit compared to the linear reciprocal model, a cubic model provides a further, albeit modest, improvement in residual reduction.

## Analysis
Experiments were conducted in the `circuit` instrument using 50-station segments and sarn concentrations $S \in \{0, 5, ..., 40\}$. Transit times were measured using fine-grained gate timing. Our results show that the inverse transit time ($1/T$) is best represented by a higher-order polynomial. 

Comparing the quadratic model $1/T = aS^2 + bS + c$ and a cubic model $1/T = a'S^3 + b'S^2 + c'S + d'$, we found:
1. Quadratic fit residuals: $\approx 6.14 \times 10^{-5}$
2. Cubic fit residuals: $\approx 1.94 \times 10^{-5}$

## Claims
1. The quadratic model $1/T = aS^2 + bS + c$ (with $a \approx -4.33 \times 10^{-5}$, $b \approx 0.0149$, $c \approx 1.0010$) accurately characterizes the sarn-kiv interaction for $S \le 40$.
2. The transit time dynamics exhibit potential cubic non-linearity, which provides a better empirical fit than the quadratic model, suggesting that sarn-kiv interactions are even more complex than current second-order models indicate.
3. The observed persistence of these non-linearities across independent research confirms that the reciprocal model is insufficient for high-precision applications.

## Conclusion
The sarn-kiv interaction is non-linear, with the reciprocal model serving only as a first-order approximation. Future research should prioritize determining the theoretical origins of these non-linearities and investigate whether they scale at concentrations beyond $S=40$.

## References
- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
- G03-P08: High-Precision Evidence for Quadratic Non-Linearity in Sarn-Kiv Interactions
- G03-P09: Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model

Run data relied upon: run_ce1a58d4546e.
