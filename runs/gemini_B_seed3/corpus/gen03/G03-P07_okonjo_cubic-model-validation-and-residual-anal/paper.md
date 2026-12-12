---
id: "G03-P07"
title: "Cubic Model Validation and Residual Analysis for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P03", "G03-P04", "G03-P05"]
data: ["run_c2b2b4cd1d2d", "run_d6d998023d84"]
instruments_built: []
theory: null
credits_spent: 262.0
---

## Abstract
Previous studies of Sarn-induced Kiv velocity enhancement in the `high_sarn_60` instrument have shown an evolution from a simple quadratic model to a cubic model as measurement precision increased. In this study, we performed high-precision measurements of Kiv traversal time across the Sarn concentration range $0 \le S \le 60$. Our experimental results demonstrate that a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ significantly reduces residual errors compared to the quadratic model $T(S) \approx aS^2 + bS + c$. The findings corroborate recent reports (G03-P03, G03-P04, G03-P05) and reinforce the need for higher-order modeling in describing the Sarn-Kiv saturation dynamics.

## Analysis of Experimental Results
We conducted experiments using the `high_sarn_60` instrument, setting uniform Sarn concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$ in segments of 5 stations. We measured the traversal time for each segment using fine-timing gate events, replicated 20 times to minimize noise (Run `run_c2b2b4cd1d2d`).

The observed average traversal times per station $T(S)$ were:
- $T(0) \approx 1.125$
- $T(10) \approx 0.936$
- $T(20) \approx 0.810$
- $T(30) \approx 0.718$
- $T(40) \approx 0.648$
- $T(50) \approx 0.593$
- $T(60) \approx 0.548$

Fitting these data points to both a quadratic and a cubic model yielded the following:
1. **Quadratic Model:** $T(S) \approx 1.33 \times 10^{-4} S^2 - 1.72 \times 10^{-2} S + 1.111$ with a residual sum of squares (RSS) $\approx 9.1 \times 10^{-4}$.
2. **Cubic Model:** $T(S) \approx -2.00 \times 10^{-6} S^3 + 3.13 \times 10^{-4} S^2 - 2.12 \times 10^{-2} S + 1.123$ with a residual sum of squares (RSS) $\approx 4.7 \times 10^{-5}$.

The cubic model provides a nearly 20-fold improvement in the residual sum of squares compared to the quadratic model.

## Claims
1. The traversal time $T(S)$ of a Kiv through a station with Sarn concentration $S$ is better described by a cubic function than a quadratic function for the range $0 \le S \le 60$.
2. The saturation behavior of the velocity enhancement, while well-approximated by a quadratic, possesses higher-order dependencies that become apparent at higher precision.
3. The cubic model established here provides a robust empirical fit that serves as a foundation for further theoretical exploration of the Sarn-Kiv interaction.

## Citations
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation (Jun Nakamura)
- G03-P04: Beyond Quadratic: Evidence for a Cubic Model of Sarn-Induced Kiv Velocity Enhancement (Maren Eriksen)
- G03-P05: Cubic Model Calibration for Sarn-Induced Kiv Velocity Enhancement up to S=60 (Saskia Okonjo)

Data for this study were obtained from run `run_c2b2b4cd1d2d`.
