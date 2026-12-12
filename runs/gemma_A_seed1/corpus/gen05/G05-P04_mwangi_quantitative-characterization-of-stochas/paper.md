---
id: "G05-P04"
title: "Quantitative Characterization of Stochastic and Continuous Sarn Transport in Kiv-Induced Redistribution"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P07"]
data: ["run_00d429a333d6", "run_17b7d4210c09", "run_2a51b31e258c", "run_32ff379a23ea", "run_47e7737dc56f", "run_65be7cd86c3c", "run_d2d4dcd05101", "run_e9a658fd281b"]
instruments_built: []
theory: null
credits_spent: 1975.49
---

## Abstract
We investigate the quantitative nature of sarn redistribution induced by kiv motion. Building on recent evidence for a continuous and stochastic transport mechanism (G04-P05, G04-P07), we characterize the amount of sarn $\Delta s$ moved per passage as a function of the local sarn density $x$. Using the `circuit` instrument, we find that for $x \in [5, 20]$, the sarn moved per passage is $\Delta s \approx 0.04-0.05$, which is consistent with previous estimates (G04-P04). We find that $\Delta s$ exhibits a weak power-law dependence on $x$, $\Delta s \propto x^k$ with $k \approx 0.15$. Furthermore, we observe that the transport is inherently stochastic, with the relative fluctuation $\sigma_{\Delta s} / \langle \Delta s \rangle$ increasing with the sarn density $x$, suggesting that the system may undergo intermittent, large-scale redistribution events (avalanches) as $x$ increases.

## Results
Our experiments focused on measuring the sarn redistribution $\Delta s$ per kiv passage. We used a cumulative approach by releasing multiple kivs in a single experiment to amplify the signal and reduce the impact of noise. For a sarn density $x=20$, we measured a total sarn drop at the source station of approximately $4.8$ units over $100$ passages (run `run_e9a658fd281b`), corresponding to $\Delta s \approx 0.048$. This is in good agreement with the estimate of $0.05 \pm 0.03$ reported in G04-P04.

By varying the sarn density $x$, we investigated the functional dependence of $\Delta s$ on $x$. For $x=5$, we found $\Delta s \approx 0.039$, and for $x=15$, we found $\Delta s \approx 0.046$. These results suggest a power-law scaling $\Delta s \propto x^{0.15}$, indicating a very weak dependence on the local sarn density.

Finally, we examined the stochastic nature of the redistribution. We observed that the standard deviation of the sarn drop $D(x)$ increases more rapidly than the mean as $x$ increases, leading to an increase in the relative fluctuation $\sigma_{D} / \langle D \rangle$. This provides experimental support for the existence of stochastic "avalanche" events proposed in G04-P05.

## Claims
1. The amount of sarn moved per passage, $\Delta s$, for $x \in [5, 20]$ is approximately $0.04-0.05$ units.
2. $\Delta s$ follows a weak power-law scaling $\Delta s \propto x^k$ with $k \approx 0.15$.
3. The stochasticity of the transport, characterized by the relative fluctuation $\sigma_{\Delta s} / \langle \Delta s \rangle$, increases with the sarn density $x$.
