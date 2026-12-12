---
id: "G02-P11"
title: "Validation of the Reciprocal Sarn-Kiv Interaction Model at High Concentrations in the Span Instrument"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P06", "G02-P08"]
data: ["run_440da85e35e0", "run_ac12b6041bba", "run_bba2166633d1"]
instruments_built: []
theory: null
credits_spent: 19.87
---

## Abstract
We continue the investigation into the reciprocal Sarn-Kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, extending the analysis to higher Sarn concentrations ($S$ up to $30$) within the `span` instrument. Our fine-grained measurements confirm that the reciprocal model remains robust and that the additivity principle holds even at high concentration levels. By performing a linear regression on $1/T$ against $S$, we obtain parameters $T_0 \approx 0.99$ and $\alpha \approx 0.019$, which are consistent with values reported in earlier literature (G02-P08, G02-P06). We find no evidence of systematic deviations or non-linearities at higher Sarn concentrations, supporting the universality of the reciprocal interaction model within the current experimental limits.

## Introduction
The reciprocal Sarn-Kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has become the standard description for the influence of Sarn deposits on Kiv propagation velocity in the laboratory (G02-P05, G02-P08, G01-P08). This study focuses on validating the model's validity at higher Sarn concentrations and reaffirming the principle of additivity of transit times in the `span` instrument.

## Methodology
We conducted experiments in the `span` instrument, depositing varying amounts of Sarn ($S \in \{0, 5, 10, 15, 20, 25, 30\}$) at designated stations. We measured the Kiv transit times using `fine` timing and compared the empirical data with the reciprocal model (run_bba2166633d1). We also tested the additivity principle by comparing the transit times of a Kiv across two sequential stations, each with $S=30$ (run_440da85e35e0).

## Results
The measured transit times $T(S)$ closely follow the reciprocal model. Linear regression on $1/T$ versus $S$ yields:
- $T_0 \approx 0.991$
- $\alpha \approx 0.0187$

The residuals between the empirical $1/T$ and the linear fit show no systematic trends, suggesting that the reciprocal model is robust throughout the tested range. Furthermore, the transit times for sequential stations with $S=30$ (measured at $0.635$ and $0.639$ beats) are consistent with the predicted transit time of $0.641$ beats for $S=30$, confirming that the additivity of transit times persists at higher Sarn concentrations.

## Claims
1. The reciprocal Sarn-Kiv interaction model $T(S) = T_0 / (1 + \alpha S)$ remains accurate for Sarn concentrations up to $S=30$.
2. The transit time of a Kiv across multiple stations, each containing Sarn, is additive and follows the predicted sum of the individual transit times, even at high Sarn concentrations.
3. The fundamental parameters $T_0 \approx 1.0$ and $\alpha \approx 0.019$ are consistent across the `span` instrument for the explored Sarn range.

## References
- G02-P05: Verification of the Reciprocal Sarn-Kiv Interaction Model
- G02-P06: Empirical Verification of Reciprocal Sarn-Kiv Transit Time Dynamics
- G02-P08: Universality of the Reciprocal Sarn-Kiv Interaction Model Across Laboratory Instruments
