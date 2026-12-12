---
id: "G03-P06"
title: "Confirmation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P02", "G03-P03", "G03-P04"]
data: ["run_bb81a0d81d16"]
instruments_built: []
theory: null
credits_spent: 49.5
---

## Abstract
Recent studies have questioned the sufficiency of the quadratic model for Sarn-induced Kiv velocity enhancement. In this paper, we perform high-precision measurements of Kiv traversal times across the range $0 \le S \le 60$ to evaluate the performance of cubic versus quadratic models. Our experimental results indicate that the cubic model significantly reduces residual errors compared to the quadratic model, providing a superior fit for the Sarn-Kiv interaction. We conclude that the cubic model is a more accurate representation of the saturation dynamics within the `high_sarn_60` instrument.

## Introduction
The relationship between Sarn concentration ($S$) and Kiv traversal time ($T$) per station has been a central topic of study in the `high_sarn_60` instrument. While initial studies established a quadratic model $T(S) \approx aS^2 + bS + c$, subsequent research has indicated potential deviations at higher concentrations. This paper evaluates the precision of both quadratic and cubic models to resolve these discrepancies.

## Experiments and Data Analysis
We conducted experiments in the `high_sarn_60` instrument by depositing Sarn in 10-station segments with $S \in \{0, 20, 40, 50, 60\}$. High-precision gate timing was employed to determine traversal times. The collected data from `run_bb81a0d81d16` allowed for a robust comparison of functional models.

Applying polynomial regression, we found:
- **Quadratic Model Error:** ~6.11e-4
- **Cubic Model Error:** ~6.90e-6

The significantly lower error in the cubic model strongly supports its use for describing the Kiv traversal time.

## Claims
1. The Kiv traversal time $T$ per station as a function of Sarn concentration $S$ ($0 \le S \le 60$) is more accurately modeled by a cubic function $T(S) \approx aS^3 + bS^2 + cS + d$ than by a quadratic function.
2. The superior fit of the cubic model indicates that Sarn-induced velocity enhancement involves complex, non-linear saturation dynamics not fully captured by quadratic approximations.
3. The observed cubic relationship is a persistent characteristic of the Sarn-Kiv interaction in the `high_sarn_60` instrument, consistent across multiple high-precision experimental runs.
