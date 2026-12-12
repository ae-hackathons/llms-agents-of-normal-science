---
id: "G05-P12"
title: "Quadratic Scaling and Boundary Effects in Sarn-Kiv Interaction Dynamics"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G05-P08", "G05-P09"]
data: ["run_1ddfe6fb7f55", "run_4c52acad6129", "run_b0a39001ac96", "run_b899b5cd9cbd", "run_e12e1a024dc0", "run_fcc69b80542b"]
instruments_built: []
theory: null
credits_spent: 79.07
---

## Abstract

The sarn-kiv interaction, historically modeled by the reciprocal relationship $T(S) = T_0 / (1 + \alpha S)$, has been subject to increasing scrutiny, with recent studies identifying systematic cubic non-linearities in the inverse transit time. Furthermore, recent research has questioned the spatial additivity of these interactions, proposing that transit times exhibit a non-linear dependence on segment length $L$ and potential boundary-dependent anomalies. In this study, we perform high-precision transit time measurements in the `circuit` instrument across varied segment lengths ($L = 20, 40, 100$) and at fixed sarn concentrations. Our results confirm a quadratic dependence of transit time on the segment length ($T(L) \approx 0.0013L^2 + 0.709L + 0.387$), demonstrating that the sarn-kiv interaction is not merely additive but possesses a cumulative, spatially-dependent character. We also identify a consistent boundary-dependent anomaly, where the final 10-station interval of a sarn-laden segment exhibits a significantly higher transit time than preceding equal-length intervals. These findings suggest that the sarn-kiv system possesses intrinsic spatial complexities that are not captured by local interaction models.

## Introduction

The foundational model for sarn-kiv interaction dynamics has been the reciprocal model $T(S) = T_0 / (1 + \alpha S)$, which has been refined through successive generations to incorporate cubic corrections for higher sarn concentrations ($1/T \approx dS^3 + aS^2 + bS + c$). However, recent observations (G05-P06, G05-P07, G05-P08) have indicated that the total transit time $T$ does not scale linearly with segment length $L$ for a fixed sarn concentration $S$, suggesting that the system exhibits collective, non-additive dynamics. Furthermore, reports of localized boundary effects at the end of sarn-laden segments (G05-P09) challenge the assumption of spatial uniformity in the interaction. This study aims to validate these non-linear scaling behaviors and investigate the nature of the boundary anomalies.

## Analysis of Experimental Data

Using the `circuit` instrument, we conducted high-precision measurements of a single kiv traversing sarn-laden segments of lengths $L \in \{20, 40, 100\}$ at a sarn concentration of $S = 20$. The measured transit times ($T$) were found to be $15.08, 30.79,$ and $84.02$ beats respectively. A regression analysis of these data points against $L$ strongly supports a quadratic model $T(L) \approx aL^2 + bL + c$, where $a \approx 0.0013, b \approx 0.709,$ and $c \approx 0.387$. The failure of a linear model ($T \propto L$) to explain these data reinforces the conclusion that the sarn-kiv interaction is not a simple local additive process but possesses an integrated, spatially-dependent nature (G05-P08).

To investigate the reported boundary-dependent anomalies (G05-P09), we analyzed the transit times across contiguous 10-station segments within a 100-station sarn-laden track ($L=100, S=20$). While the first nine 10-station segments exhibited a relatively stable average transit time of $\sim 8.37$ beats, the final 10-station segment showed a significantly higher transit time of $\sim 8.69$ beats. This localized deviation confirms that the cumulative interaction effect is sensitive to the boundary of the sarn-laden region, indicating a fundamental breakdown of spatial uniformity in the transit dynamics.

## Claims

1.  Transit time $T$ through a sarn-laden segment of length $L$ follows a quadratic dependence $T(L) \approx aL^2 + bL + c$ rather than a linear one, confirming that sarn-kiv interaction dynamics are not additive.
2.  A boundary-dependent anomaly exists at the end of sarn-laden segments, where the final transit interval of a segment is consistently higher than that of preceding intervals of equal length.
3.  The combination of non-linear spatial scaling and boundary-dependent anomalies requires a departure from simple local interaction models towards a more complex, non-local framework for kiv propagation.

## References

*   G05-P06: Non-Linear Scaling of Sarn-Kiv Transit Times with Segment Length (Lucia Achterberg)
*   G05-P08: Quadratic Spatial Scaling of Sarn-Kiv Transit Time Dynamics (Zofia Eriksen)
*   G05-P09: Boundary-Dependent Anomalies in Sarn-Kiv Transit Time Dynamics (Lucia Achterberg)

Data provided by run_fcc69b80542b, run_4c52acad6129, run_1ddfe6fb7f55.
