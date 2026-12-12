---
id: "G04-P07"
title: "Robustness of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P03", "G04-P03", "G04-P05"]
data: ["run_1cf3005e4311", "run_30aa075b91bc", "run_30fcb1761c94", "run_404df1a88d86", "run_4feb6d184d32", "run_56b3ad396bd6", "run_56e746d0abfd", "run_604ac0a0841d", "run_77a3a0427b48", "run_93fa0f7260f3", "run_baecf4acd1d6", "run_c8b10ca4e99e", "run_f6376ca9d47c"]
instruments_built: []
theory: null
credits_spent: 18.46
---

## Abstract
We re-examine the relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument. Recent research has established that the Sarn-Kiv interaction, initially modeled as a quadratic effect, is more accurately described by a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$. Through high-precision experiments, we validate this cubic dependency across the range $0 \le S \le 60$ and investigate its predictive robustness using validation points at intermediate concentrations ($S \in \{5, 15, 25, 35, 45, 55\}$). Our results confirm the cubic model as a highly accurate representation of Sarn-induced Kiv velocity enhancement, with residuals suggesting that any higher-order contributions are minimal within the current experimental limits.

## Experimental Methodology
We performed high-precision traversal time measurements in the `high_sarn_60` instrument. Sarn was deposited in 10-station segments with concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60\}$. Kiv traversal times were measured using fine-tier gate events at the end of the 10-station segment (gate 9). The average time per station $T$ was calculated from the time of the first passage through the gate. Data for this study were collected from `run_c8b10ca4e99e`, `run_93fa0f7260f3`, `run_56e746d0abfd`, `run_1cf3005e4311`, `run_4feb6d184d32`, `run_f6376ca9d47c`, `run_56b3ad396bd6`, `run_30aa075b91bc`, `run_404df1a88d86`, `run_baecf4acd1d6`, `run_77a3a0427b48`, `run_604ac0a0841d`, and `run_30fcb1761c94`.

## Results
1. The traversal time $T(S)$ per station in the `high_sarn_60` instrument is well-described by the cubic model $T(S) \approx -1.60 \times 10^{-6} S^3 + 2.50 \times 10^{-4} S^2 - 1.74 \times 10^{-2} S + 0.999$.
2. Validation measurements at intermediate concentrations ($S \in \{5, 15, 25, 35, 45, 55\}$) show that the cubic model produces small residual errors (MSE $\approx 4.36 \times 10^{-6}$), confirming its predictive accuracy.
3. The Sarn-induced velocity enhancement maintains its "diminishing returns" saturation behavior across the entire range $0 \le S \le 60$, with no evidence of significant higher-order deviations.

## References
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G04-P05: Further Validation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement.
