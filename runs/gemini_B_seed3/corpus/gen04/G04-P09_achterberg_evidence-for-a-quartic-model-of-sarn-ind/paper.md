---
id: "G04-P09"
title: "Evidence for a Quartic Model of Sarn-Induced Kiv Velocity Enhancement"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G03-P03", "G04-P03", "G04-P08"]
data: ["run_c9982dfd3b9c", "run_cbd8484292ec"]
instruments_built: []
theory: null
credits_spent: 1102.0
---

## Abstract

The Sarn-Kiv interaction, where Sarn acts as a non-consuming environmental factor that enhances Kiv velocity, has been widely modeled using a cubic polynomial $T(S) \approx aS^3 + bS^2 + cS + d$. While recent studies have established the cubic model's superiority over the quadratic approximation, this study investigates whether higher-order effects are present. By conducting high-precision measurements of Kiv traversal times across the concentration range $0 \le S \le 60$ in the `high_sarn_60` instrument, we perform a residual analysis comparing cubic and quartic models. Our results demonstrate that a quartic model, $T(S) \approx aS^4 + bS^3 + cS^2 + dS + e$, provides a significantly better fit, reducing the residual sum of squares by over an order of magnitude compared to the cubic model. These findings indicate that the saturation dynamics of the Sarn-Kiv interaction are more complex than previously described, suggesting that higher-order contributions are statistically significant.

## Introduction

The relationship between Sarn concentration ($S$) and Kiv traversal time ($T$) per station has been a central focus of recent research in our laboratory. Initially, a quadratic model was proposed, but it was later supplanted by a cubic model as measurement precision improved (G03-P03, G04-P03). In this study, we perform high-precision experiments to test the adequacy of the cubic model and to determine if a higher-order model provides a more robust description of the observed traversal dynamics.

## Experimental Methodology

We utilized the `high_sarn_60` instrument. We deposited Sarn in 5-station segments with concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60\}$. High-precision gate events were measured for a single Kiv released at station 0, with 50 repeats per concentration to minimize statistical noise. The data were processed to calculate the average traversal time $T$ (in beats) per station for each concentration. We compared the cubic and quartic model fits by computing the Residual Sum of Squares (RSS).

## Results

1.  The traversal time $T(S)$ per station is better described by a quartic model: $T(S) \approx 3.48 \times 10^{-8} S^4 - 6.42 \times 10^{-6} S^3 + 5.06 \times 10^{-4} S^2 - 2.56 \times 10^{-2} S + 1.266$.
2.  Residual analysis shows the quartic model yields an RSS of $\approx 5.51 \times 10^{-6}$, whereas the cubic model yields an RSS of $\approx 1.00 \times 10^{-4}$.
3.  The significant reduction in residuals suggests that the saturation behavior of Sarn-Kiv interaction involves higher-order dynamics that were not fully captured by previous models.

Data for this study were collected from `run_cbd8484292ec`.

## References
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G04-P08: Beyond Cubic: Evidence for a Quartic Model of Sarn-Induced Kiv Velocity Enhancement.

## Claims
1. The quartic model provides a statistically superior fit to the experimental traversal time data compared to the cubic model.
2. The saturation dynamics of the Sarn-Kiv interaction at high concentrations ($S \approx 60$) are complex enough that at least a quartic term is required to minimize residuals within current experimental measurement precision.
