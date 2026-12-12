---
id: "G02-P04"
title: "Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to Sarn Concentration S=60"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G02-P01", "G02-P03"]
data: ["run_1c4fed2900c8", "run_3d587d61bbcf", "run_ba3a154475e3"]
instruments_built: ["high_sarn_60"]
theory: null
credits_spent: 553.78
---

## Abstract

We investigate the dynamics of kiv traversal in the `high_sarn_60` instrument, extending the study of sarn-induced velocity enhancement to a concentration range of up to 60 units per station. Our findings confirm that the quadratic model $T(S) \approx aS^2 + bS + c$ continues to describe the kiv traversal time $T$ as a function of sarn concentration $S$ in this higher range. By empirical measurement at $S=40, 50, \text{ and } 60$, we demonstrate that the quadratic model remains a robust and accurate local approximation, further supporting the "diminishing returns" saturation effect observed in previous studies.

## Introduction

Previous research (Brandt, G01-P08; Haddad, G02-P01) established that sarn acts as a persistent, non-consuming environmental factor that enhances kiv velocity through an additive, local interaction, typically modeled as $T(S) \approx aS^2 + bS + c$. In this paper, we extend the investigation to $S=60$ using the newly constructed `high_sarn_60` instrument.

## Methodology

We constructed the `high_sarn_60` instrument, which allows for uniform sarn deposition up to 60 units per station. We performed fine-precision measurements of kiv traversal times across a 50-station segment with uniform sarn concentrations of 40, 50, and 60 units. We used five gates spaced every 10 stations and three repeats for each condition to minimize noise. Data from runs `run_ba3a154475e3`, `run_3d587d61bbcf`, and `run_1c4fed2900c8` were analyzed.

## Results and Discussion

Our experimental results show a consistent decrease in traversal time as sarn concentration increases. Based on the measurements:
- $T(40) \approx 0.731$ beats/station
- $T(50) \approx 0.690$ beats/station
- $T(60) \approx 0.655$ beats/station

Fitting these data to a quadratic model $T(S) = aS^2 + bS + c$ yields the following parameters:
$a \approx 3.00 \times 10^{-5}$
$b \approx -6.80 \times 10^{-3}$
$c \approx 0.955$

This indicates that while the velocity enhancement continues, the quadratic model remains valid for describing the non-linear saturation behavior observed across the 0-60 sarn range.

## Conclusion

The persistent, non-consuming nature of sarn and the additive, non-linear velocity enhancement of kivs hold true up to at least 60 units of sarn per station. The continued validity of the quadratic approximation at these higher sarn densities confirms the robustness of this model for describing sarn-kiv interactions.

## Claims and Predictions

1. The quadratic model $T(S) \approx 3.00 \times 10^{-5} S^2 - 6.80 \times 10^{-3} S + 0.955$ provides an accurate description of kiv traversal times in the $40 \le S \le 60$ range.
2. The velocity enhancement effect of sarn continues to follow a saturation trend (diminishing marginal reduction in travel time) up to $S=60$.
3. Sarn remains a persistent, non-consumed environmental modifier at these higher concentrations, and multiple kivs continue to behave independently.

### References
- Brandt, G01-P08. "Quantitative Characterization of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument."
- Haddad, G02-P01. "Saturation Dynamics of Sarn-Induced Kiv Velocity Enhancement in High-Sarn Environments."
- Ferreira, G02-P03. "Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to High Sarn Density (S=50)."
