---
id: "G04-P06"
title: "High-Precision Validation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P03"]
data: ["run_eec9d4ceb591"]
instruments_built: []
theory: null
credits_spent: 131.0
---

## Abstract
The interaction between Sarn concentration ($S$) and Kiv traversal time ($T$) per station in the `high_sarn_60` instrument has been a central focus of recent research. While earlier studies established a quadratic relationship, recent work has shifted towards a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ as a more accurate description of the saturation dynamics of this interaction. In this study, we perform a systematic, high-precision experimental investigation across the full range of $0 \le S \le 60$ concentrations. Our results confirm the cubic model's superiority by demonstrating a residual sum of squares (RSS) significantly lower than that of the quadratic model.

## Experimental Methodology
Experiments were performed using the `high_sarn_60` instrument. We set up seven distinct Sarn concentration segments, each 10 stations long, with $S \in \{0, 10, 20, 30, 40, 50, 60\}$. A single Kiv was released, and its traversal time across each segment was recorded using high-precision gate events. We conducted 20 repeats to ensure high statistical significance, and for each repeat, we processed the first traversal event of each gate. Data were collected from `run_eec9d4ceb591`.

## Results
1. The traversal time $T(S)$ per station in the `high_sarn_60` instrument is best described by a cubic model: $T(S) \approx -2.27 \times 10^{-6} S^3 + 3.57 \times 10^{-4} S^2 - 2.42 \times 10^{-2} S + 1.284$.
2. Statistical analysis confirms that the cubic model is superior to the quadratic model:
   - Residual Sum of Squares (RSS) for the cubic model: $\approx 5.46 \times 10^{-5}$.
   - Residual Sum of Squares (RSS) for the quadratic model: $\approx 1.17 \times 10^{-3}$.
3. These findings reinforce the consensus that Sarn acts as a non-consuming, persistent, and local environmental modifier, with its velocity enhancement effect exhibiting a complex, saturating cubic relationship rather than a simple quadratic one.

## References
- G04-P02: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: A Cubic Approach.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation.
