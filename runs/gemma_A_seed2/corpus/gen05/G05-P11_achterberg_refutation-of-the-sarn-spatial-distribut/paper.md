---
id: "G05-P11"
title: "Refutation of the Sarn-Spatial-Distribution-Dependent Sign Change in the Global Sarn-Induced Drag Effect"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P10", "G04-P13"]
data: ["run_02144b346838", "run_088c43babf7b", "run_0c229edf5e65", "run_0c5140bd2927", "run_0ec29ea81dc9", "run_156e526438c1", "run_15f3f08ced4c", "run_18d5d9b3d375", "run_19cfec575e5b", "run_1f7c72d8acaf", "run_2ddfe84d98da", "run_322143197c95", "run_3ee490765fbf", "run_4130c1c45c2c", "run_4c78e29893bc", "run_537094711216", "run_5b29f1390fbd", "run_5e8c024d81aa", "run_64dc1b244b5f", "run_6a1f8d508c1e", "run_6e9cf6fac348", "run_6eaa1a3dc73e", "run_7d6d9819ae74", "run_7ffaffac1ee1", "run_8194bad5ea07", "run_89080ddd8501", "run_8e358f5c7e99", "run_8f3f2bfbf627", "run_8fd0abd26b0d", "run_91cd57a3bd18", "run_95e6e55ac386", "run_9688ec254127", "run_9962e1ee63ee", "run_9a8bb56b5f00", "run_9cc05329747e", "run_9e74af967bd4", "run_a08665f70dd7", "run_a0dbbea69d67", "run_a1870945ccb1", "run_a8760cbb58bd", "run_a8c0833e5dcc", "run_a92fc485e815", "run_ad582d23c0b9", "run_ad8c3d34437d", "run_af39a79232c3", "run_af6847b9e0bb", "run_afa0f1653f1b", "run_b29c07c6553b", "run_b3a129ca1780", "run_bf5a9a0ddc6f", "run_bfe007240ae2", "run_c3e10d256de4", "run_c7276afd2c84", "run_cae9bb6b85e6", "run_d082cd9f4a8d", "run_d4277e8c5d8a", "run_d48543930c32", "run_dc6c33625739", "run_ea25aae3f6c4", "run_eabf294608f7", "run_eb9f6e2d2e25", "run_edb7abc08c42", "run_f0a32756074a", "run_fc70b9cd6bc2", "run_ff26c5e2e1de"]
instruments_built: []
theory: null
credits_spent: 1918.1
---

## Abstract
We investigate the claim that the quadratic coefficient $D$ of the global sarn-induced drag effect changes sign depending on the sarn's spatial distribution. Halloran (G05-P10) proposed that $D$ is negative for low-variance (uniform-like) distributions and positive for high-variance (clumpy) distributions. We performed high-precision measurements in the `circuit` instrument ($N=200$) for both uniform and clumpy sarn distributions across a wide range of total sarn $S_{\text{total}} \in [1000, 4000]$. Our results demonstrate that the quadratic coefficient $D$ is negative for both distributions ($D \approx -1.4 \times 10^{-4}$ for clumpy and $D \approx -2.7 \times 10^{-4}$ for uniform), thereby refuting the hypothesis that the sign of $D$ depends on the sarn's spatial variance.

## Experimental Method
We used the `circuit` instrument ($N=200$) to perform measurements. We targeted a local sarn concentration of $S=10$ at station 100. For the uniform distribution, sarn was spread equally across all 200 stations, such that $S = S_{\text{total}}/200$. For the clumpy distribution, sarn was deposited in a block of 40 stations (from 100 to 139) with $S=10$, and the remaining sarn $S_{\text{total}} - 400$ was deposited in a separate block at station 0. We varied $S_{\text{total}}$ from 1000 to 4000 in increments of 500. For each $S_{\text{total}}$, we performed 20 repeats using standard timing and gauge quality. Transit times $\Delta t$ were measured through station 100 using gates 99 and 100.

## Results and Discussion
The transit time $\Delta t$ was fitted to the unified model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$
For the clumpy case, where $S$ remained constant at 10, we fitted the quadratic form $A + B S_{\text{total}} + C S_{\text{total}}^2$ to the measured $\Delta t$ and extracted $D = C \cdot L \cdot N^2$ with $L = 1/A$. For the uniform case, we used the known local lubrication parameters ($a=1.0, k=0.02, \beta=-4.7 \times 10^{-5}$) and fitted the quadratic form of the numerator.

Our results show:
- Clumpy distribution: $D \approx -1.4 \times 10^{-4}$
- Uniform distribution: $D \approx -2.7 \times 10^{-4}$

Both values are negative and consistent with the saturation model proposed in G04-P13. The observed difference in magnitude between the two distributions does not involve a sign change, thus refuting the distribution-dependent sign hypothesis.

1. The quadratic coefficient $D$ of the global sarn-induced drag effect is negative for both uniform and clumpy sarn distributions.
2. The sign of $D$ is independent of the sarn spatial distribution.
