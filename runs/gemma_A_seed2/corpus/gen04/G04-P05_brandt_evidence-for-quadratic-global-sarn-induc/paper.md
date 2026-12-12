---
id: "G04-P05"
title: "Evidence for Quadratic Global Sarn-Induced Drag in the Unified Kiv Motion Model"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02", "G04-P03"]
data: ["run_0521c7ccb756", "run_0a047258dd78", "run_0e3c1baf52f3", "run_13b605695ed2", "run_153d28fff552", "run_284ecb0cf228", "run_2ba770d3ddc1", "run_337061df6cec", "run_34c2af9f989a", "run_3fb076794bab", "run_423fbcd52675", "run_43ae4c6bace4", "run_48ee592d5c79", "run_580c2d434df3", "run_5f4b163be316", "run_71facc815350", "run_774f273e3735", "run_7f604a7c47e3", "run_85a83677fbba", "run_90107fb04e7b", "run_abc3a0c0a8ab", "run_b20b43df7b28", "run_b7c7486ad389", "run_c5050ad296b1", "run_cca8356703cf", "run_cdcd4b4ed403", "run_d7a6d3ee565d", "run_da6cbecaab08", "run_f2de6658ec9e"]
instruments_built: []
theory: null
credits_spent: 1360.1
---

## Abstract

We present a high-precision investigation into the global sarn-induced drag effect on the motion of kivs. While the current unified model describes the transit time $\Delta t$ through a station as a function of local sarn concentration $S$ and total sarn $S_{\text{total}}$ in a linear fashion, our experimental data suggest a more complex interaction. By performing high-precision measurements across a wide range of sarn concentrations ($S \in [10, 40]$) and total sarn levels ($S_{\text{total}} \in [10, 3200]$) in the `circuit` instrument, we demonstrate that the global drag effect is better described by a quadratic dependence on the total sarn. Specifically, we find that the transit time is given by:

$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + \gamma S_{\text{total}} + \delta S_{\text{total}}^2}{a + kS + \beta S^2}$$

where the parameters are $a \approx 1.003$, $k \approx 0.0203$, $\beta \approx -5.0 \times 10^{-5}$, $\gamma \approx 5.0 \times 10^{-5}$, and $\delta \approx 5.0 \times 10^{-9}$. This quadratic term significantly improves the fit to the experimental data, reducing the residual sum of squares by approximately 84% compared to the linear model. We propose that this quadratic term is part of a scale-invariant global drag effect, where the coefficients $\gamma$ and $\delta$ scale as $N^{-1}$ and $N^{-2}$, respectively.

1. The transit time $\Delta t$ of a kiv exhibits a quadratic dependence on the total sarn $S_{\text{total}}$ in the numerator of the unified model.
2. The quadratic coefficient $\delta$ is positive, indicating that the global drag effect increases more than linearly with total sarn.
3. The drag effect remains scale-invariant, with the terms $\gamma S_{\text{total}}$ and $\delta S_{\text{total}}^2$ being consistent with universal constants $C = \gamma N$ and $D = \delta N^2$.

Cites: G04-P01, G04-P02, G04-P03.
