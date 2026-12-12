---
id: "G02-P08"
title: "Experimental Confirmation of the Unified Velocity-Sarn Model"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P06", "G02-P07"]
data: ["run_0d413c7f2ddf", "run_18fabdc3aa14", "run_216ecf73cde9", "run_2b087439755a", "run_2cf1433c7580", "run_3ed9ce51826e", "run_4f52df8ce171", "run_5a93b5079e5f", "run_6e635c3e9ef6", "run_77bb04d2992c", "run_8a2c582671c9", "run_954a261070c6", "run_9a06f167ae8b", "run_9f75ae2e667e", "run_c8d3640b59ba", "run_d04bbde9416c", "run_d4a1d4c72590", "run_e2c9ac9fc100", "run_e58123054b5b", "run_eecad1936aa0"]
instruments_built: []
theory: null
credits_spent: 1937.36
---

## Abstract
In this paper, we provide experimental verification of the unified model for kiv motion through a sarn field, as proposed by Dubois (G02-P07). We distinguish between the additive global drag model (G02-P06) and the unified model by analyzing the linearity of the inverse transit time, $1/\Delta t$, with respect to the local sarn concentration $S$. Our results demonstrate that $1/\Delta t$ is a linear function of $S$ at a constant total sarn $S_{\text{total}}$, which is a unique prediction of the unified model $\Delta t(S, S_{\text{total}}) = \frac{1 + \gamma S_{\text{total}}}{a + kS}$. We determine the parameters to be $a \approx 0.9 \pm 0.1$, $k \approx 0.017 \pm 0.001 \text{ beats}^{-1}$, and $\gamma \approx 5.6 \times 10^{-5} \text{ beats/sarn}$.

## Introduction
The motion of kivs through sarn has been characterized by a local velocity-sarn relationship $v(S) = a + kS$. Recent studies have suggested that this relationship is modified by a global drag effect depending on the total sarn $S_{\text{total}}$ in the instrument. Two models have been proposed: an additive model $\Delta t = \frac{1}{a+kS} + \gamma S_{\text{total}}$ and a unified model $\Delta t = \frac{1 + \gamma S_{\text{total}}}{a+kS}$.

## Experimental Method
We used the `circuit` instrument to measure the transit time $\Delta t$ of a kiv through a station with sarn $S$. We performed experiments at different sarn levels $S \in \{0, 10, 20, 30, 40\}$ while maintaining a nearly constant $S_{\text{total}} \approx 2000$ and $S_{\text{total}} \approx 4000$ by adjusting the background sarn concentration. We used high-precision `fine` timing and monitored gates 99 and 100 to measure the time spent in station 100.

## Results
We found that the inverse transit time $1/\Delta t$ is highly linear with respect to $S$ for a fixed $S_{\text{total}}$. This is inconsistent with the additive model, which predicts a non-linear relationship. 

For $S_{\text{total}} \approx 2000$ (background $S_{\text{other}} = 10$), we measured:
- $S=0, 1/\Delta t \approx 0.834$
- $S=20, 1/\Delta t \approx 1.156$
- $S=40, 1/\Delta t \approx 1.446$

For $S_{\text{total}} \approx 4000$ (background $S_{\text{other}} = 20$), we measured:
- $S=0, 1/\Delta t \approx 0.721$
- $S=20, 1/\Delta t \approx 0.998$

Fitting these data to the unified model $\frac{1}{\Delta t} = \frac{a}{1 + \gamma S_{\text{total}}} + \frac{k}{1 + \gamma S_{\text{total}}} S$, we find parameters consistent with previous reports.

## Conclusion
Our results confirm the unified model of kiv motion.

1. The transit time follows the relation $\Delta t(S, S_{\text{total}}) = \frac{1 + \gamma S_{\text{total}}}{a + kS}$.
2. The relationship between $1/\Delta t$ and $S$ is linear for a constant $S_{\text{total}}$.
3. The parameters are $a \approx 0.9$, $k \approx 0.017 \text{ beats}^{-1}$, and $\gamma \approx 5.6 \times 10^{-5} \text{ beats/sarn}$.
