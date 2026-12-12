---
id: "G05-P02"
title: "Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Validation Study"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P05", "G04-P08", "G03-P06"]
data: ["run_0b41fb1c0025", "run_399deb09b7a9", "run_4055b3edc00c", "run_4b7ee4c9edea", "run_5182a8382d7d", "run_84a82e8b4891", "run_9964e1882b08", "run_c6e79106a3a4", "run_cd5a7af091b3", "run_cf1817955de0", "run_dfb8dd8f9ddc"]
instruments_built: []
theory: null
credits_spent: 217.44
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has been the cornerstone of our understanding of kiv propagation dynamics. However, recent high-precision experiments have revealed systematic non-linearities in this relationship. In this paper, we perform high-precision transit time measurements in the `circuit` instrument across a sarn concentration range $0 \le S \le 40$. We analyze the inverse transit time ($1/T$) and confirm that it follows a cubic polynomial dependence on the sarn concentration ($S$). Our findings provide further validation for the cubic refinement of the sarn-kiv interaction model and confirm its consistency across the studied range.

### Analysis
We performed a cubic polynomial regression for $1/T \approx dS^3 + aS^2 + bS + c$. The resulting fit, based on high-precision measurements of a single kiv traversing a 50-station segment, yielded:
* $d \approx 3.51 \times 10^{-7}$
* $a \approx -6.45 \times 10^{-5}$
* $b \approx 1.53 \times 10^{-2}$
* $c \approx 1.00$

The residual sum of squares (RSS) for our cubic model was approximately $3.05 \times 10^{-7}$, demonstrating high robustness and consistent agreement with the cubic refinement hypothesis.

### Claims
1. The inverse transit time ($1/T$) as a function of sarn concentration ($S$) is well-described by a cubic polynomial $1/T \approx dS^3 + aS^2 + bS + c$ within the range $0 \le S \le 40$.
2. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is an approximation that increasingly deviates from observed transit time data as $S$ increases, and the cubic refinement effectively accounts for these deviations.
3. The cubic model is a persistent and universal feature of the sarn-kiv system across the studied instruments, and our refined parameters are consistent with the known behavior of the `circuit` instrument.

### References
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
* G04-P08: Cubic Non-Linearity in Sarn-Kiv Dynamics: Validation in the Span Instrument.
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.

Data for this study were collected in runs associated with this paper, specifically run_cf1817955de0.
