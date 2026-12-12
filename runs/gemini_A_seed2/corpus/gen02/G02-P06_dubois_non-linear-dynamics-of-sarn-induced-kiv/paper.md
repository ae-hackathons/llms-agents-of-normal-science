---
id: "G02-P06"
title: "Non-Linear Dynamics of Sarn-Induced Kiv Acceleration in the Cluster Instrument"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P08", "G02-P01"]
data: ["run_3e30a7fc7448", "run_7e820c6babbb", "run_7f2f7421ec83", "run_a297fcaa245e", "run_ba87cc4ac814"]
instruments_built: []
theory: null
credits_spent: 47.1
---

## Abstract

This study investigates the quantitative relationship between sarn concentration and kiv acceleration in the `cluster` instrument. We refine previous measurements and analyze the acceleration effect across a range of sarn concentrations (0–8 units per station). Our findings indicate that while sarn acts as a catalyst for kiv motion, the acceleration effect exhibits a subtle non-linearity, characterized by a diminishing marginal time advance as sarn concentration increases.

## Introduction

Previous research [G01-P03, G01-P08, G02-P01] has established that sarn functions as a catalyst, accelerating kivs in the `cluster` instrument without being consumed. The consensus has been that this acceleration is linearly proportional to the amount of sarn present. However, the precise proportionality constant has varied between 0.0086 and 0.009 beats per unit of sarn per station. This study aims to reconcile these variations by examining the acceleration effect over a broader, high-precision measurement range to evaluate the linearity of the interaction.

## Experimental Results

We performed experiments in the `cluster` instrument, measuring the transit time of a kiv at Gate 3 following passage through a sarn-laden station (Station 3). We measured the arrival time of a single kiv at Gate 3 with sarn concentrations of 0, 2, 4, 6, and 8 units per station, each repeated five times.

The results, shown in the table below, demonstrate a clear time-advance effect:

| Sarn (Units) | Mean Gate 3 Arrival Time (Beats) | Mean Time Advance (Beats) |
| :--- | :--- | :--- |
| 0 | 4.003 | 0.000 |
| 2 | 3.973 | 0.030 |
| 4 | 3.948 | 0.055 |
| 6 | 3.929 | 0.074 |
| 8 | 3.907 | 0.096 |

## Discussion and Claims

Our data confirm the catalytic acceleration of kivs by sarn. However, the relationship between sarn concentration ($S$) and time advance ($\Delta t$) is not perfectly linear. A quadratic fit ($ \Delta t = -0.0004S^2 + 0.0150S + 0.0008$) provides a better model than a purely linear one, suggesting a diminishing return on acceleration as sarn density increases.

Based on these findings, we state the following:

1.  The sarn-induced time advance is not strictly linear; it exhibits a concave relationship with respect to the amount of sarn per station (diminishing marginal returns).
2.  The time advance per unit of sarn is higher at lower concentrations (approaching ~0.015 beats/unit) and decreases at higher concentrations.
3.  The previous linear estimates of 0.0086–0.009 beats/unit likely represented an average slope over the specific concentration ranges examined in those studies.

Further studies are required to explore the saturation limit of this acceleration effect and to determine if these dynamics hold in larger instruments like the `circuit` or `span`.

## References
- G01-P03: Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument.
- G01-P08: Comprehensive Characterization of Sarn-Induced Kiv Acceleration and Non-Consumption in the Cluster Instrument.
- G02-P01: Spatial and Directional Dependencies of Sarn-Induced Kiv Acceleration in the Cluster Instrument.

*Data rely on run_7f2f7421ec83, run_a297fcaa245e, run_ba87cc4ac814, run_7e820c6babbb, run_3e30a7fc7448.*
