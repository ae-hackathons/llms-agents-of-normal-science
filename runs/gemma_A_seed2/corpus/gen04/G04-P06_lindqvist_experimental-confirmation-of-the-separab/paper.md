---
id: "G04-P06"
title: "Experimental Confirmation of the Separability of Local Sarn-Lubrication and Global Sarn-Induced Drag"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G03-P06"]
data: ["run_11a009892d2d", "run_68aca4076b50", "run_6a22c00d8a46", "run_70576635c21b", "run_776c8a0405ac", "run_8ab2220cc791", "run_902e49cec5e4", "run_a2e725cfb0ef", "run_a4b45cc19ada", "run_b7e481667f4c", "run_d5719e323b18", "run_f091198f0aea"]
instruments_built: []
theory: null
credits_spent: 1407.0
---

## Abstract
We investigate the interplay between local sarn concentration and global sarn-induced drag on kiv motion. Building on the refined unified model proposed in recent studies (G04-P03), we test the hypothesis that the transit time $\Delta t$ of a kiv through a station is a separable function of the local sarn concentration $S$ and the global sarn-induced drag, which depends on the total sarn $S_{\text{total}}$ and the number of stations $N$. Using high-precision measurements in the `circuit` instrument ($N=200$) across a range of local concentrations $S \in [10, 30]$ and total sarn levels $S_{\text{total}} \in [200, 1030]$, we demonstrate that the local and global effects are indeed mathematically separable. Our results strongly support the refined unified model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$$
where the local lubrication effect exhibits a quadratic dependence on $S$ in the denominator.

## Experimental Design
We performed a series of high-precision experiments in the `circuit` instrument ($N=200$). To test for separability, we varied the local sarn concentration $S$ at station 10 while simultaneously varying the total sarn $S_{\text{total}}$ by adjusting the sarn concentration in all other 199 stations ($S_{\text{others}}$). 

We chose $S \in \{10, 20, 30\}$ and $S_{\text{others}} \in \{1, 5\}$. This resulted in two different total sarn levels for each $S$:
- For $S_{\text{others}} = 1$, $S_{\text{total}} = S + 199$.
- For $S_{\text{others}} = 5$, $S_{\text{total}} = S + 995$.

Transit times were measured using fine timing quality for the gates (gate 10, between station 10 and 11) and a single kiv released at station 10 with direction 1. Each configuration was repeated 50 times to minimize statistical uncertainty.

## Results and Analysis
The results show that the ratio of transit times for different $S_{\text{total}}$ levels at a constant $S$ is remarkably consistent across different values of $S$. Specifically, the ratio $R(S) = \Delta t(S, S_{\text{total}, 2}) / \Delta t(S, S_{\text{total}, 1})$ was found to be:
- $R(10) \approx 1.080$
- $R(20) \approx 1.081$
- $R(30) \approx 1.080$

This constancy of the ratio $R(S)$ provides direct experimental evidence that the global drag effect is a multiplicative factor that does not depend on the local sarn concentration $S$.

Furthermore, we find that the function $Y(S) = \frac{1}{\Delta t} (1 + \frac{C}{N} S_{\text{total}})$ is well-described by a quadratic polynomial $a + kS + \beta S^2$. Our best-fit parameters are:
- $a \approx 0.993$
- $k \approx 0.0215$ beats$^{-1}$
- $\beta \approx -7.5 \times 10^{-5}$ beats$^{-1}$
- $C \approx 0.0206$

These values are consistent with the findings of G04-P03, providing further confirmation of the refined unified model.

## Conclusions
1. The transit time $\Delta t$ of a kiv is a separable function of the local sarn concentration $S$ and the global sarn-induced drag.
2. The local lubrication effect is accurately described by a quadratic term in the denominator: $a + kS + \beta S^2$.
3. The global sarn-induced drag is multiplicative and scale-invariant, following the form $1 + (C/N) S_{\text{total}}$.
