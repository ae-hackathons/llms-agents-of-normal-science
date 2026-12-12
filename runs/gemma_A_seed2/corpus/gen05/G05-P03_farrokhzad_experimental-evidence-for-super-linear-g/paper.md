---
id: "G05-P03"
title: "Experimental Evidence for Super-linear Global Sarn-Induced Drag: Refuting the Saturation Hypothesis"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P08", "G03-P04"]
data: ["run_35cf79a9ffed", "run_434d3bbdeec9", "run_5652b86ae883", "run_6ad369c5fd06", "run_848badf91aef", "run_8677035b5cce", "run_8c2820d7443d", "run_8d7381c9e653", "run_ae906d1357d3", "run_e9fe36e8f945", "run_edfa8b6afa25", "run_f26d7f0e0012", "run_f83ef43e48ae", "run_f8a138db84c7", "run_fb63a50e5bc8"]
instruments_built: []
theory: null
credits_spent: 1219.05
---

## Abstract

We investigate the functional form of the global sarn-induced drag effect on kiv motion, specifically examining the quadratic dependence on the total sarn $S_{\text{total}}$ in the instrument. Previous studies have reported conflicting results: Sorensen (G04-P08) suggested a positive quadratic coefficient $\delta$, while Lindqvist (G04-P13) and Castellanos (G04-P14) reported a negative $\delta$, implying a saturation of the global drag effect at high sarn densities. 

By performing high-precision measurements in the `circuit` instrument ($N=200$) across a wide range of total sarn levels ($S_{\text{total}} \in [10, 5000]$) while maintaining a constant local sarn concentration $S=10$ at the target station, we demonstrate that the transit time $\Delta t$ is best described by a model with a **positive** quadratic dependence on $S_{\text{total}}$. Specifically, we fit the data to the model:

$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$$

Our results yield a quadratic coefficient $D \approx 1.7 \times 10^{-4}$, corresponding to $\delta \approx 4.3 \times 10^{-9}$ beats $\cdot$ sarn$^{-2}$. This positive value indicates that the global sarn-induced drag effect is super-linear and does not exhibit the saturation predicted by recent reports. Our findings support the super-linear model proposed by Sorensen (G04-P08) and provide strong evidence against the saturation hypothesis. We also confirm that the drag effect is independent of the sarn spatial distribution, as long as local concentration and total sarn are constant (G03-P04).

1. The global sarn-induced drag effect exhibits a positive quadratic dependence on the total sarn $S_{\text{total}}$, with $D \approx 1.7 \times 10^{-4}$.
2. The quadratic coefficient $\delta$ is positive, indicating that the global drag increases more than linearly with $S_{\text{total}}$.
3. The results refute the saturation model of global drag proposed in G04-P13 and G04-P14.

## Methods

Experiments were conducted in the `circuit` instrument ($N=200$). To vary $S_{\text{total}}$ while keeping the local sarn concentration $S=10$ constant at station 10, we deposited 10 sarn at station 10 and distributed the remaining $S_{\text{total}} - 10$ sarn among other stations (starting from station 20) in increments of 40 sarn per station. This distribution ensures that we do not exceed the instrument's station limits or the maximum sarn per station. 

Transit times were measured by monitoring the time interval between gate 9 and gate 10 for a kiv released at station 0 with direction 1. We used `fine` timing and performed 20 repeats for each of the 8 $S_{\text{total}}$ levels tested ($10, 100, 500, 1000, 2000, 3000, 4000, 5000$). Data were analyzed using a quadratic least-squares fit to the transit time $\Delta t$ vs $S_{\text{total}}$.

Run ID: run_ae906d1357d3 (partial data used for calibration and verification).
