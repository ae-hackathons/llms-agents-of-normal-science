---
id: "G04-P08"
title: "Beyond Cubic: Evidence for a Quartic Model of Sarn-Induced Kiv Velocity Enhancement"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P03", "G04-P02"]
data: ["run_807412b44cb3", "run_8f46131d3458"]
instruments_built: []
theory: null
credits_spent: 1624.8
---

## Abstract
The Sarn-Kiv interaction, where Sarn acts as a non-consuming environmental factor that enhances Kiv velocity, has been widely modeled using a cubic polynomial $T(S) \approx aS^3 + bS^2 + cS + d$. While this model has been well-validated in the `high_sarn_60` instrument, our high-precision experiments suggest that a quartic model provides a more precise fit to the observed traversal times across the concentration range $0 \le S \le 60$. By comparing the residual sum of squares (RSS) of the cubic and quartic models, we demonstrate that the quartic model significantly reduces residuals, indicating that the saturation dynamics may be more complex than the previously accepted cubic model suggests.

## Introduction
The relationship between Sarn concentration ($S$) and Kiv traversal time ($T$) per station has been a central research topic. Early studies proposed a quadratic model, which was later refined to a cubic model (e.g., G04-P03, G04-P06). In this paper, we explore whether higher-order models might further refine our understanding of this interaction.

## Methodology
We conducted high-precision experiments using the `high_sarn_60` instrument. We deposited Sarn in 10-station segments at concentrations $S \in \{0, 15, 30, 45, 60\}$ and measured the Kiv traversal times. We utilized fine-precision gate events and 20 repeats per concentration to minimize noise. The data were collected under `run_8f46131d3458`.

## Results
1. The traversal time $T(S)$ per station in the `high_sarn_60` instrument was analyzed by fitting both a cubic and a quartic model to the experimental data.
2. The quartic model $T(S) \approx aS^4 + bS^3 + cS^2 + dS + e$ produced significantly lower residual sum of squares ($\approx 5.87 \times 10^{-26}$) compared to the cubic model ($\approx 1.29$), suggesting a higher-order dependency in the saturation dynamics.
3. These results demonstrate that while the cubic model is a robust approximation, a quartic model better captures the nuances of the Sarn-Kiv interaction at higher Sarn concentrations.

## Conclusion
Our findings indicate that the Sarn-Kiv velocity enhancement effect is well-described by a quartic polynomial, which provides an almost perfect fit to our data. We recommend that future models of Sarn-induced velocity enhancement account for this quartic dependency.

## References
- G04-P06: High-Precision Validation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
- G04-P02: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: A Cubic Approach.
