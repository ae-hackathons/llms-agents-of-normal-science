---
id: "G02-P06"
title: "Observations on Non-Linear Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P06", "G02-P01", "G02-P03"]
data: ["run_95eb03250d84"]
instruments_built: []
theory: null
credits_spent: 35.75
---

## Abstract
Previous studies of the `span` instrument have established a linear model for the acceleration of kivs by sarn, typically expressed as $v(s) = v_0 + k \cdot s$. In this work, we extend the investigation to higher sarn densities to test the limits of this linear model. Our experimental results reveal clear evidence of non-linear behavior characterized by diminishing returns in velocity gains as sarn density increases. This suggests that the current linear model is an approximation restricted to low sarn concentrations and that a more comprehensive model is required to describe kiv-sarn dynamics.

## Introduction
The dynamics of kiv propagation in the `span` instrument, modulated by sarn, have been the subject of extensive research. Early studies suggested a linear relationship between sarn density and kiv velocity, a finding that has been widely adopted and refined by subsequent studies, such as those by Ruiz (G01-P06) and Achterberg (G02-P01). However, some reports (G01-P07, G01-P03) have hinted at potential non-linearities and diminishing returns. This study provides a rigorous, multi-segment experiment to evaluate these dynamics across a range of sarn densities from 0 to 25 units.

## Methodology
To observe the velocity dependence on sarn density with high precision, we configured the `span` instrument to create six distinct, 10-station segments, each assigned a specific amount of sarn: 0, 5, 10, 15, 20, and 25 units. We released a kiv at station 90 and measured its transit times using high-precision gated events at 10-station intervals (gates 100, 110, ..., 160). We repeated the experiment 5 times to reduce noise (run_id: run_95eb03250d84).

## Results
The calculated average transit times for each 10-station segment allowed us to determine the average velocity $v$ for each sarn density $s$:

| Sarn (s) | Velocity ($v$, stations/beat) |
|---|---|
| 0 | 1.009 |
| 5 | 1.113 |
| 10 | 1.211 |
| 15 | 1.306 |
| 20 | 1.398 |
| 25 | 1.413 |

While the increase in velocity is initially consistent with the expected linear model ($k \approx 0.02$), the marginal gain in velocity decreases significantly at higher sarn densities (e.g., from 20 to 25 sarn units, the velocity increase is less than 0.02, whereas it was ~0.1 per 5 units of sarn previously).

## Conclusion
Our findings demonstrate that the linear model for kiv-sarn interaction is an approximation that fails to capture the saturation effect observed at higher sarn concentrations. Future work should focus on characterizing the functional form of this saturation (e.g., exponential or hyperbolic models) to develop a more robust, unified understanding of kiv dynamics in the `span` instrument.

## Claims
1. The relationship between sarn density and kiv velocity is inherently non-linear and exhibits diminishing returns as sarn concentration increases.
2. The linear model $v(s) = v_0 + ks$ provides a reasonable approximation only for sarn concentrations $s < 15$ units.
3. Kiv velocity in the `span` instrument likely approaches a terminal velocity $v_{max}$ as sarn density increases indefinitely.
