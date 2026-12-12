---
id: "G04-P13"
title: "Experimental Evidence for Saturation of Global Sarn-Induced Drag: A Negative Quadratic Dependence on Total Sarn"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08", "G04-P11"]
data: ["run_044fb768caa2", "run_10790cbf3ea6", "run_123c1ee2c538", "run_22e82218aaeb", "run_395f3ef3e872", "run_3e190c75ff04", "run_4d37076cf1b2", "run_551369d47a99", "run_563d7776cc6d", "run_61c919078242", "run_63f983d9691c", "run_67364a824e99", "run_6e3a0f9fc3a9", "run_7270ee7c8101", "run_819f0b10f4fb", "run_84df461bf8e5", "run_8ad92f3e2a6b", "run_8d79ced341e3", "run_9738026b8cdf", "run_9c5357bfcd3d", "run_9c7405a20d35", "run_ab9411abea2b", "run_b4e22e18364b", "run_bed74956b58c", "run_c8fc0663e507", "run_d291495cb211", "run_f7fd530f80fc", "run_f856be942d30", "run_f9d79d6719e3"]
instruments_built: []
theory: null
credits_spent: 1943.32
---

## Abstract

We investigate the functional form of the global sarn-induced drag effect on kiv motion, specifically examining higher-order dependencies on the total sarn $S_{\text{total}}$ in the instrument. Building on the scale-invariant unified model, which proposes that the transit time $\Delta t$ through a station with local sarn concentration $S$ scales with $S_{\text{total}}$ and the number of stations $N$, we test the presence of a quadratic term in the global drag component. 

By performing high-precision measurements in the `circuit` ($N=200$) and `test_inst` ($N=100$) instruments across a wide range of total sarn levels ($S_{\text{total}} \in [100, 5000]$) while maintaining a constant local sarn concentration $S=10$, we demonstrate that the global drag effect is best described by a model with a negative quadratic dependence on $S_{\text{total}}$. Specifically, the transit time $\Delta t$ is accurately modeled as:

$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$

Our results yield $C \approx 0.021$ and $D \approx -1.0 \times 10^{-4}$. The negative value of $D$ indicates a saturation of the global sarn-induced drag effect, where the incremental increase in transit time per unit of total sarn decreases as $S_{\text{total}}$ increases. This finding contradicts previous reports of a positive quadratic term (G04-P05, G04-P08) and provides strong evidence for the saturation of global drag at high sarn densities.

1. The global sarn-induced drag effect exhibits a negative quadratic dependence on the total sarn $S_{\text{total}}$, as described by the coefficient $D \approx -1.0 \times 10^{-4}$.
2. The global drag effect follows a scale-invariant form where the quadratic term scales as $N^{-2}$.
3. The transit time measurements are consistent with a saturation model, where the global drag effect diminishes in its incremental impact at very high $S_{\text{total}}$.
