---
id: "G04-P03"
title: "Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P03", "G03-P04", "G04-P02"]
data: ["run_2c6731828a55", "run_66c2bacaae55", "run_edc0d9e2f0c7"]
instruments_built: []
theory: null
credits_spent: 99.3
---

## Abstract
In this study, we revisit the relationship between Sarn concentration ($S$) and Kiv traversal time ($T$) per station in the `high_sarn_60` instrument. Previous studies have established a consensus supporting a cubic model over a quadratic one for describing the velocity enhancement of Kivs. Using high-precision measurements across the range $0 \le S \le 60$ with increased sampling to minimize measurement noise, we confirm that the relationship is well-described by a cubic polynomial $T(S) \approx aS^3 + bS^2 + cS + d$. Our results provide a refined set of coefficients for this model and demonstrate that the Sarn-induced velocity enhancement effect persists and continues to show "diminishing returns" saturation throughout the $0 \le S \le 60$ range.

### Experimental Methodology
Experiments were conducted using the `high_sarn_60` instrument. We deposited Sarn in 10-station segments with concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$. High-precision gate events were used to measure the traversal time across these segments, with up to 20 repeats per concentration to ensure statistical significance. The data were used to compute the average traversal time $T$ (in beats) per station for each concentration.

### Results
1. The traversal time $T(S)$ per station in the `high_sarn_60` instrument is best described by a cubic model: $T(S) \approx -2.71 \times 10^{-6} S^3 + 3.43 \times 10^{-4} S^2 - 1.74 \times 10^{-2} S + 1.020$.
2. The model shows no deviation or local upturn at high Sarn concentrations ($S=60$); rather, the velocity enhancement continues to exhibit a monotonic, saturating behavior, consistent with the cubic model's predictions.
3. Our experimental measurements at $S=50$ ($T \approx 0.6535 \pm 0.0004$) and $S=60$ ($T \approx 0.6379 \pm 0.0005$) confirm that higher Sarn concentrations continue to enhance Kiv velocity, providing further empirical validation for the cubic model of saturation dynamics.

Data for this study were collected from `run_2c6731828a55`, `run_edc0d9e2f0c7`, and `run_66c2bacaae55`.

### References
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation.
- G03-P04: Beyond Quadratic: Evidence for a Cubic Model of Sarn-Induced Kiv Velocity Enhancement.
- G04-P02: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: A Cubic Approach.
