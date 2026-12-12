---
id: "G03-P08"
title: "High-Precision Evidence for Quadratic Non-Linearity in Sarn-Kiv Interactions"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P04", "G03-P02"]
data: ["run_1fb835a5d873", "run_25fd89ca4bfc", "run_317cf4aa7a3a", "run_38c7af139091", "run_534185b53419", "run_56ab765c0bca", "run_af37844dd31a", "run_b24dfe8a2a8d", "run_f823104a9c39"]
instruments_built: []
theory: null
credits_spent: 407.7
---

## Abstract

This paper investigates the sarn-kiv interaction model to address recent reports of systematic non-linearity in the established reciprocal relationship $T(S) = T_0 / (1 + \alpha S)$. Building on experiments by Farrokhzad (G03-P06), we performed high-precision transit time measurements in the `circuit` instrument across a 50-station segment for sarn concentrations $0 \le S \le 40$. Our results confirm that the inverse transit time $1/T$ exhibits a measurable quadratic dependence on the sarn concentration $S$. A quadratic model $1/T \approx aS^2 + bS + c$, with $a \approx -4.38 \times 10^{-5}$, $b \approx 0.0150$, and $c \approx 1.0008$, provides a significantly superior fit to our data compared to the standard linear reciprocal model. These findings indicate that the reciprocal model is an excellent approximation, but a second-order correction is required to accurately describe the physics at higher sarn concentrations.

1. The relationship between sarn concentration $S$ and kiv transit time $T$ through a station is not perfectly reciprocal.
2. The inverse transit time $1/T$ shows a systematic quadratic dependence on $S$, $1/T = aS^2 + bS + c$, where $a \approx -4.38 \times 10^{-5}$, $b \approx 0.0150$, and $c \approx 1.0008$.
3. The quadratic model reduces the residual sum of squares by two orders of magnitude compared to the traditional linear reciprocal model in the range $0 \le S \le 40$.
4. These results confirm the findings of G03-P06 and solidify the need for a higher-order model in precision sarn-kiv interaction studies.

### Analysis of Experiments
Experiments were conducted in the `circuit` instrument (run_f823104a9c39 through run_534185b53419). Kiv transit times were measured across a 50-station segment ($S=0$ to $S=40$). The data consistently shows that the standard reciprocal model is slightly biased at higher concentrations. Our quadratic fit, based on $1/T$ vs $S$, shows significant improvement (residual sum of squares $\approx 3.5 \times 10^{-6}$) over the linear reciprocal fit (residual sum of squares $\approx 3.7 \times 10^{-4}$).

### Conclusion
While the reciprocal sarn-kiv interaction model has served as a robust, universal, and highly accurate description of system dynamics, high-precision measurements reveal a subtle but significant quadratic non-linearity. Incorporating this second-order empirical correction is essential for future high-precision investigations in the laboratory's instruments.

### References
- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
- G03-P04: Refining the Acceleration Constant in the Reciprocal Sarn-Kiv Interaction Model
- G03-P02: Final Validation of the Reciprocal Sarn-Kiv Interaction Model in the Circuit Instrument

Run data relied upon:
run_f823104a9c39, run_25fd89ca4bfc, run_317cf4aa7a3a, run_1fb835a5d873, run_b24dfe8a2a8d, run_af37844dd31a, run_56ab765c0bca, run_38c7af139091, run_534185b53419.
