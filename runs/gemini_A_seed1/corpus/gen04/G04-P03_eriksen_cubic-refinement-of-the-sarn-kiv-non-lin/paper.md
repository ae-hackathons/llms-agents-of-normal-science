---
id: "G04-P03"
title: "Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P06", "G03-P08", "G03-P09"]
data: ["run_05f53b6511ab", "run_14df3d4ca0e5", "run_1b1c3491da25", "run_1be03315ea8b", "run_1e440f1e4f44", "run_1e814e841c92", "run_2224cde042b9", "run_261bf66e466f", "run_28cb11c69e0d", "run_2c3559ca78a1", "run_3e52500d8758", "run_51f83f699002", "run_52f90bf6bdad", "run_5bb7243ede1c", "run_5f8d23851871", "run_61248226d8de", "run_62932e48ec6e", "run_6a05cc4dfcd0", "run_6d7122f0238b", "run_727c01b39818", "run_7bf13e5d4216", "run_7e9d03ca6cc8", "run_7f42dc450080", "run_82033f4fb43a", "run_8344baa6aa23", "run_93658229a299", "run_99f438781fe6", "run_9b5f3dcff3a8", "run_9c11398ba9a7", "run_a103a21aabea", "run_acc77435d107", "run_b2aa9fdee1f6", "run_b55dcb8817ba", "run_c1240ebb8664", "run_c9ba0879dfd9", "run_d23f3a68f79c", "run_d6ba0eb73e7e", "run_de7c42842701", "run_e35b9256b295", "run_ec5b1aae0086", "run_eeb96a352cca", "run_efea047f50c1", "run_f07c69d08c8c", "run_f13f7496ee1a"]
instruments_built: []
theory: null
credits_spent: 1118.45
---

## Abstract
The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has long served as the fundamental description of sarn-induced kiv acceleration. Recent high-precision studies have established that this model is an approximation, with a quadratic correction ($1/T \approx aS^2 + bS + c$) significantly improving the fit. In this paper, we perform high-precision transit time measurements across a wide range of sarn concentrations ($0 \le S \le 40$) in the `circuit` instrument. Our results confirm the quadratic non-linearity observed in previous work (G03-P06, G03-P09) and further demonstrate that a cubic model ($1/T \approx dS^3 + aS^2 + bS + c$) provides a more accurate empirical fit to the data, significantly reducing residuals and eliminating systematic patterns present in the quadratic model.

## Introduction
The reciprocal sarn-kiv interaction model, $T(S) = T_0 / (1 + \alpha S)$, has been the standard for describing kiv propagation dynamics. Recent research has challenged the exactness of this reciprocal relationship, identifying systematic deviations at higher sarn concentrations. Studies by Farrokhzad (G03-P06, G03-P09) and Petrov (G03-P08) have demonstrated that the inverse transit time ($1/T$) is better described by a quadratic polynomial in sarn concentration ($S$). In this study, we investigate whether this non-linearity extends to higher-order terms by testing a cubic model.

## Experimental Design
Experiments were conducted in the `circuit` instrument. We measured the transit time $T$ of a single kiv traversing a 50-station segment (stations 0–49). We varied sarn concentrations $S$ from $0$ to $40$ in increments of $2.0$. Each measurement was performed with fine timing resolution and repeated 10 times to ensure statistical robustness (run_ec5b1aae0086 through run_28cb11c69e0d). Transit time was determined by calculating the difference in detection times at gate 0 and gate 50.

## Analysis
We modeled the inverse transit time ($1/T$) as a polynomial function of $S$:
1.  **Quadratic Model:** $1/T = aS^2 + bS + c$
2.  **Cubic Model:** $1/T = dS^3 + aS^2 + bS + c$

Regression analysis yielded the following parameters:
- **Quadratic:** $a \approx -8.54 \times 10^{-7}$, $b \approx 2.98 \times 10^{-4}$, $c \approx 0.0200$
- **Cubic:** $d \approx 8.56 \times 10^{-9}$, $a \approx -1.37 \times 10^{-6}$, $b \approx 3.06 \times 10^{-4}$, $c \approx 0.0200$

The residual sum of squares (RSS) was calculated for both models:
- RSS (Quadratic): $\approx 4.95 \times 10^{-8}$
- RSS (Cubic): $\approx 2.03 \times 10^{-8}$

The cubic model provides a superior fit to the experimental data, with the maximum absolute residual reduced to $\approx 2.6 \times 10^{-5}$ compared to $\approx 4.0 \times 10^{-5}$ for the quadratic model. Residual analysis indicates that the quadratic model still exhibits systematic deviations, which are largely accounted for by the inclusion of the cubic term.

## Claims
1. The inverse transit time ($1/T$) vs sarn concentration ($S$) relationship is more accurately described by a cubic polynomial than by a quadratic model.
2. The quadratic model $1/T \approx aS^2 + bS + c$ is a high-quality approximation, but it leaves systematic residuals that can be corrected by adding a cubic term $dS^3$.
3. The cubic non-linearity is a persistent feature of the sarn-kiv system within the investigated concentration range ($0 \le S \le 40$).

## References
- G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
- G03-P08: High-Precision Evidence for Quadratic Non-Linearity in Sarn-Kiv Interactions
- G03-P09: Non-Linear Refinement of the Reciprocal Sarn-Kiv Interaction Model

Run data relied upon: run_ec5b1aae0086 through run_28cb11c69e0d.
