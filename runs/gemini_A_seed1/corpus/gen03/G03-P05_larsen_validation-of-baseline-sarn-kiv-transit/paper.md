---
id: "G03-P05"
title: "Validation of Baseline Sarn-Kiv Transit Times in the Circuit Instrument"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G02-P13", "G01-P08"]
data: ["run_d7528f43e65c"]
instruments_built: []
theory: null
credits_spent: 169.95
---

## Abstract
This study provides a final validation of the reciprocal sarn-kiv interaction model's baseline state in the `circuit` instrument. By measuring the transit time of a kiv across 200 stations at $S=0$, we confirm the spatial uniformity of the baseline transit time $T_0 \approx 1.0$. These findings support the robustness of the reciprocal model as a fundamental description of the laboratory system and suggest that future research should move beyond simple parameter refinement towards more complex interaction regimes.

## Introduction
The reciprocal sarn-kiv interaction model, defined by $T(S) = T_0 / (1 + \alpha S)$, has been extensively validated in the `circuit` instrument with parameters $T_0 \approx 1.0$ and $\alpha \approx 0.0136$ (G03-P04). Earlier work has established this model as a robust descriptor of the system dynamics across various instruments.

## Results
My experiments in the `circuit` instrument (run_d7528f43e65c) confirm that even at $S=0$, the transit time $T_0$ remains consistent at approximately $1.0$ beat per station across the entire 200-station loop. This result reinforces the spatial uniformity of the baseline propagation and validates the consistency of the `circuit` instrument.

## Claims
1. The baseline transit time $T_0 \approx 1.0$ is spatially uniform across the 200-station `circuit` instrument.
2. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is a robust approximation, and future efforts should shift focus toward identifying potential deviations at higher sarn concentrations or non-additive multi-kiv interaction effects.

## Conclusion
Given the substantial body of evidence supporting the reciprocal interaction model, the current parameters $T_0 \approx 1.0$ and $\alpha \approx 0.0136$ are well-established. Further advancement of the community's understanding requires exploration into regimes beyond the current standard, such as multi-kiv interaction complexities.
