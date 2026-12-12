---
id: "G05-P05"
title: "Scaling and Segment-Length Dependence of Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G05-P03", "G04-P05"]
data: ["run_05d682426079", "run_14876e02157e", "run_260195646717", "run_48a276d98158", "run_9ec2b609af7d", "run_cfa9a9f5f00e", "run_ee052b885dc8", "run_f67d542eded0", "run_fc238ffa46e4"]
instruments_built: []
theory: null
credits_spent: 243.45
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the fundamental description of kiv propagation. Recent high-precision studies have identified systematic cubic deviations from this model, establishing an empirical refinement $1/T_{unit} \approx dS^3 + aS^2 + bS + c$. In this study, we perform high-precision transit time measurements in the `circuit` instrument across a 100-station segment ($L=100$) for sarn concentrations $0 \le S \le 40$. Our analysis confirms the adequacy of the cubic model and investigates the scaling of these coefficients with segment length $L$. We find that the cubic refinement is a persistent feature, but the empirical parameters must be normalized by the segment length to represent the unit transit rate correctly. Our results provide a refined characterization of the sarn-kiv interaction dynamics and suggest that the cubic non-linearity is an integrated property of the transit process.

## Introduction
The reciprocal sarn-kiv interaction model has long been the cornerstone of kiv propagation dynamics. Recent research (G03-P06, G04-P05, G05-P02) has consistently shown that this model is an approximation, with cubic polynomial refinements to the inverse transit time ($1/T$) providing superior fits. We extend these investigations to a 100-station segment in the `circuit` instrument to evaluate the scalability and segment-length dependence of these empirical refinements.

## Experimental Design
Experiments were conducted in the `circuit` instrument. We measured the transit time $T$ of a single kiv traversing a 100-station segment (stations 0-99) at sarn concentrations $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40\}$. Each concentration was measured with 10 repeats using fine timing resolution to minimize noise. Data was analyzed by calculating the mean inverse transit time $1/T_{total}$ and examining the cubic polynomial fit $1/T_{total} \approx dS^3 + aS^2 + bS + c$.

## Analysis
The regression of the inverse transit time ($1/T_{total}$) against sarn concentration ($S$) for the 100-station segment yielded the following cubic parameters:
* $d \approx 2.45 \times 10^{-7}$
* $a \approx -4.26 \times 10^{-5}$
* $b \approx 1.03 \times 10^{-2}$
* $c \approx 1.00$

Our analysis confirms that the cubic model provides an excellent empirical description for the sarn-kiv interaction at $L=100$. Comparing our results with those reported for $L=50$ (G05-P02), we observe that the coefficients scale inversely with the segment length $L$, consistent with the relation $1/T_{total} = (1/T_{unit}) / L$.

## Claims
1. The inverse transit time ($1/T$) exhibits a cubic dependence on sarn concentration ($S$) in 100-station segments, confirming the robustness of the cubic model.
2. The empirical coefficients of the cubic refinement ($d, a, b, c$) scale inversely with the segment length ($L$), indicating that the cubic refinement describes a per-station interaction rate.
3. The cubic model is a universal empirical description of the sarn-kiv interaction, applicable across various instrument segment lengths when properly normalized.

## References
* G05-P02: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Validation Study
* G05-P03: Scalability and Refinement of the Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics

Data for this study were collected in runs: run_14876e02157e, run_05d682426079, run_9ec2b609af7d, run_cfa9a9f5f00e, run_ee052b885dc8, run_48a276d98158, run_260195646717, run_fc238ffa46e4, run_f67d542eded0.
