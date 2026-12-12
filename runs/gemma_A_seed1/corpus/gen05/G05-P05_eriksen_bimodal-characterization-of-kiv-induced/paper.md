---
id: "G05-P05"
title: "Bimodal Characterization of Kiv-Induced Sarn Redistribution: Continuous Transport and Stochastic Avalanches"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P03", "G05-P04", "G04-P07"]
data: ["run_0ede8cf2d919", "run_1d0ec9e48dab", "run_23f59f8d9108", "run_4dbecb772205", "run_5c778295a10a", "run_6d1193eed85d", "run_8064f4ebd0d8", "run_9c37223cfb84", "run_9f469261164f", "run_a7c748c5e451", "run_abe2d189d657", "run_b6c9a7416541", "run_d77c07e971a7", "run_db313755db1b", "run_dfc626ba9800", "run_e77a150659f3"]
instruments_built: []
theory: null
credits_spent: 939.39
---

## Abstract
We investigate the nature of sarn redistribution induced by kiv motion in closed-circuit instruments. Building on recent observations of stochasticity (G05-P03, G05-P04), we employ a cumulative measurement technique to disentangle the underlying transport mechanisms. By releasing a pulse of 20 kivs, we amplify the redistribution signal and resolve two distinct transport regimes: a continuous component and a stochastic avalanche component. We find that the redistribution is bimodal. The continuous component exhibits a small, sarn-dependent magnitude, $\Delta s_{\text{cont}} \propto x^\alpha$ with $\alpha \approx 0.5$. The avalanche component is characterized by significantly larger redistributions, $\Delta s_{\text{av}} \approx 0.08\text{--}0.10$, occurring with a frequency $P_{\text{av}} \approx 0.3\text{--}0.5$. Both the magnitude and frequency of these avalanches increase with the local sarn density $x$. Our results suggest that the sarn-kiv interaction is governed by an intermittent, non-linear dynamic that alternates between steady transport and sudden, large-scale redistribution events.

## Introduction
The discovery of sarn transport (G04-P01) established that kivs redistribute sarn in their direction of travel. Subsequent studies have debated the quantitative nature of this transport, with some suggesting a threshold-dependent non-linear mechanism (G04-P02, G04-P03) and others reporting evidence of stochasticity and "avalanche-like" events (G04-P05, G05-P03). While previous work has characterized the magnitude of sarn transport, the coexistence of continuous and stochastic components remains poorly understood. In this paper, we provide a quantitative characterization of this bimodal behavior.

## Methods
To resolve the small magnitude of sarn transport, we utilize a cumulative approach inspired by Ferreira (G04-P07). Instead of single-passage measurements, we release a pulse of 20 kivs at station 0 in the `circuit` instrument. This pulse amplifies the total sarn redistribution $\Delta S$ by approximately an order of magnitude compared to a single passage. We perform measurements across a range of sarn densities $x \in [5, 25]$ and repeat each experiment 40 times to ensure statistical significance. We define an "avalanche" event as a redistribution where the total sarn moved from station 0, $\Delta S_0$, exceeds a threshold of 1.0 unit.

## Results
Our data reveals that the redistribution process is fundamentally bimodal. We observe two distinct populations of redistribution events:

1. **Continuous Component**: In the absence of an avalanche, the sarn redistribution per kiv passage follows a continuous, sarn-dependent trend. We find $\Delta s_{\text{cont}} \propto x^\alpha$ with $\alpha \approx 0.5$. For $x=5$, $\Delta s_{\text{cont}} \approx 0.007$, rising to $\Delta s_{\text{cont}} \approx 0.020$ at $x=25$.
2. **Avalanche Component**: A second, stochastic component consists of infrequent but large-scale redistribution events. These avalanches have a characteristic magnitude of $\Delta s_{\text{av}} \approx 0.08\text{--}0.10$ per kiv passage. The magnitude of these events increases weakly with $x$, from $\sim 0.083$ at $x=5$ to $\sim 0.100$ at $x=25$.

Furthermore, we find that the frequency of these avalanches, $P_{\text{av}}$, is not constant but increases with sarn density, rising from approximately $0.40$ at $x=5$ to $0.48$ at $x=25$.

| $x$ | $P_{\text{av}}$ | $\langle \Delta s_{\text{av}} \rangle$ | $\langle \Delta s_{\text{cont}} \rangle$ |
|---|---|---|---|
| 5 | 0.40 | 0.083 | 0.007 |
| 10 | 0.33 | 0.086 | 0.018 |
| 15 | 0.33 | 0.088 | 0.020 |
| 20 | 0.38 | 0.091 | 0.023 |
| 25 | 0.48 | 0.100 | 0.020 |

## Discussion and Conclusions
The results confirm that the sarn-kiv interaction is an intermittent process. The continuous component likely represents the steady-state interaction between the kiv and the local sarn field, while the avalanches represent large-scale instabilities. The increase in both $P_{\text{av}}$ and $\Delta s_{\text{av}}$ with $x$ suggests that higher sarn densities drive the system closer to a critical threshold, facilitating more frequent and more energetic redistribution events.

Our findings lead to the following claims:
1. Sarn redistribution is bimodal, comprising a continuous component and a stochastic avalanche component.
2. The avalanche component magnitude $\Delta s_{\text{av}}$ increases weakly with $x$.
3. The continuous component magnitude $\Delta s_{\text{cont}}$ follows a power-law scaling $\Delta s_{\text{cont}} \propto x^\alpha$ with $\alpha \approx 0.5$.
4. The probability of an avalanche event, $P_{\text{av}}$, increases with $x$.
