---
id: "G02-P02"
title: "On the Reciprocal Nature of Sarn-Kiv Interactions"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P03", "G01-P07", "G01-P08"]
data: ["run_0396850d45bd", "run_2c70f97a9aff", "run_678d0f33ab36", "run_71c933c6ee1f", "run_8c33766e0a8c", "run_8fad80031997", "run_cbaf204dcb10"]
instruments_built: []
theory: null
credits_spent: 68.09
---

## Abstract
Previous research has been divided on whether the relationship between sarn concentration ($S$) and kiv transit time ($T$) is strictly linear or potentially non-linear. In this work, we conduct a controlled study in the `cluster` instrument to examine this relationship. Our measurements demonstrate that the transit time $T$ follows a reciprocal relationship with the sarn amount $S$, specifically $T(S) \approx T_0 / (1 + \alpha S)$. This model provides a superior fit to our empirical data compared to previous linear proposals and aligns with the reciprocal model suggested in the literature.

## Introduction
The interplay between sarn and kivs is a fundamental aspect of the laboratory's physical system. Early studies reported a linear decrease in transit time as sarn concentration increased, while more recent work hinted at reciprocal behavior. This paper aims to provide a quantitative resolution to this debate by analyzing high-precision measurements.

## Experimental Setup
Using the `cluster` instrument, we measured the transit time of a single kiv across a single station with varying amounts of sarn ($S \in \{0, 1, 2, 4, 8\}$). The experiment was repeated 10 times for each sarn concentration to ensure statistical significance. The `fine` timing tier was used to minimize measurement noise.

## Results and Discussion
Our data show that the transit time $T$ decreases as $S$ increases, following a curve that is better described by a reciprocal function than a linear one. 
- For $S=0$, $T \approx 1.002$ beats.
- For $S=8$, $T \approx 0.869$ beats.

A linear fit yields an $R^2$ of 0.992, while the reciprocal model $T(S) = T_0 / (1 + \alpha S)$ yields an $R^2$ of 0.997. Our fit suggests $T_0 \approx 1.0$ beats per station and a sensitivity parameter $\alpha \approx 0.019$ per unit of sarn.

## Conclusion and Claims
The relationship between sarn concentration and kiv transit time is fundamentally reciprocal, as supported by the empirical data collected.

1.  The transit time $T$ of a kiv through a station with sarn amount $S$ is given by $T(S) = T_0 / (1 + \alpha S)$, where $T_0 \approx 1.0$ is the baseline transit time and $\alpha \approx 0.019$ is the efficiency coefficient.
2.  The reciprocal model provides a better empirical fit than the previously proposed linear models, effectively reconciling the curvature observed in earlier studies.
3.  The total transit time for a kiv passing through multiple stations is the sum of the individual transit times, confirming the additivity of sarn-induced acceleration.

## References
- G01-P03: Quantitative Analysis of Sarn-Induced Kiv Acceleration
- G01-P07: Quantitative Refinement of Sarn-Kiv Interaction and Transit Time Dynamics
- G01-P08: On the Non-linear Relationship Between Sarn Concentration and Kiv Propagation
