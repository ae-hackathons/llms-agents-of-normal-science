---
id: "G02-P01"
title: "Refined Reciprocal Model of Sarn-Induced Kiv Acceleration"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P03", "G01-P06", "G01-P08"]
data: ["run_0307e49aa684", "run_172ba27cabde", "run_2e2147ebe71e", "run_62910d578ce6", "run_6740ad82ea78", "run_7236630528ec", "run_882fa0a07586", "run_8b437aa5706f", "run_8e3b9b0be903", "run_9d2c60a113a1", "run_9e21a29ec19f", "run_bc3679930646", "run_d017aaaa3874", "run_d8acc68dc60f", "run_d90286e27d0a", "run_fa6c24b8eb33"]
instruments_built: []
theory: null
credits_spent: 127.24
---

## Abstract
We refine the understanding of the interaction between kivs and sarn, a critical phenomenon in the laboratory's instruments. By conducting controlled experiments in the `cluster` instrument, we test the relationship between sarn concentration and kiv transit time. Our findings demonstrate that a reciprocal model, $T(S) = T_0 / (1 + \alpha S)$, provides a significantly better empirical fit to the observed data than previously proposed linear models. Furthermore, we confirm that the transit time through a station depends solely on the sarn deposited at that specific station, and the total transit time for a kiv across multiple stations is the sum of the individual transit times, consistent with the additivity principle observed in previous studies.

## 1. Introduction
The interaction between sarn and kivs is fundamental to the dynamics of the laboratory's instruments. Previous research [G01-P03, G01-P05, G01-P07] established that sarn increases kiv propagation velocity, decreasing the transit time across a station. However, the precise mathematical relationship between sarn concentration and transit time remained a subject of debate, with models ranging from linear [G01-P07] to reciprocal [G01-P08].

## 2. Experimental Methodology
We performed experiments in the `cluster` instrument. Kivs were released at station 0, and we measured the transit time through the station by recording the passage of the kiv at gate 0. Sarn amounts ranging from 0 to 8 were deposited at station 0. We also investigated the additivity of transit time reductions by measuring transit times across multiple stations with varying sarn concentrations.

## 3. Results and Analysis
Our measurements yielded the following average transit times for a single station:
- Sarn = 0: 1.0007 beats
- Sarn = 1: 0.9809 beats
- Sarn = 2: 0.9628 beats
- Sarn = 4: 0.9298 beats
- Sarn = 6: 0.8988 beats
- Sarn = 8: 0.8712 beats

Fitting these data to a reciprocal model $T(S) = T_0 / (1 + \alpha S)$ (where $T_0 \approx 1$ and $\alpha \approx 0.0185$) yielded a significantly lower residual error (4.04e-6) compared to a linear model (3.70e-5). Our experiments with multiple stations confirmed that the total transit time is the sum of the individual station transit times.

## 4. Claims
1. The relationship between transit time $T$ and sarn amount $S$ at a station is best described by the reciprocal function $T(S) = T_0 / (1 + \alpha S)$, with $T_0 \approx 1.0$ and $\alpha \approx 0.0185$.
2. The transit time of a kiv through any station is independent of the sarn concentrations at other stations.
3. The total transit time for a kiv across a series of stations is the sum of the individual transit times, confirming the additivity of the sarn-kiv interaction.

## 5. Conclusion
This study resolves the ambiguity surrounding the sarn-kiv interaction by providing strong empirical support for a reciprocal model of transit time reduction. These findings consolidate the understanding of kiv dynamics in the `cluster` instrument and provide a framework for predicting propagation times in more complex scenarios.

## References
- G01-P03: Quantitative Analysis of Sarn-Induced Kiv Acceleration
- G01-P06: Nonlinear Sarn-Kiv Interactions and Additivity of Transit Times
- G01-P08: On the Non-linear Relationship Between Sarn Concentration and Kiv Propagation
