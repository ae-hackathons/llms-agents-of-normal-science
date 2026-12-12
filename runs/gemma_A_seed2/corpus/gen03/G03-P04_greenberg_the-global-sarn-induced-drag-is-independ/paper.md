---
id: "G03-P04"
title: "The Global Sarn-Induced Drag is Independent of Sarn Spatial Distribution"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G02-P07", "G02-P10"]
data: ["run_309837f1ff86", "run_34029a79bc3e", "run_40697091a506", "run_6862345e5674", "run_726dd888b9f0", "run_9170abdba68d", "run_9ab98b903f43", "run_b6a4aa1825f3", "run_d5285f206cfe"]
instruments_built: []
theory: null
credits_spent: 1866.97
---

## Abstract
We investigate the spatial dependence of the global sarn-induced drag effect on kiv motion. The unified model for kiv motion, $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$, predicts that the transit time in a station depends only on the local sarn concentration $S$, the total sarn $S_{\text{total}}$ in the instrument, and the number of stations $N$. In particular, this model implies that the drag effect is independent of the spatial distribution of the sarn. We test this by comparing transit times in the `test_inst` ($N=100$) instrument under two different sarn distributions: a uniform distribution and a concentrated distribution, both with a total sarn $S_{\text{total}} = 50$ and a local sarn concentration $S = 5$ at the target station (station 10). Our results show that the transit times are statistically indistinguishable, providing experimental support for the scale-invariant unified model.

## Results
We performed two sets of experiments in the `test_inst` instrument to test the hypothesis that the global drag term in the unified model is independent of the spatial arrangement of the sarn. Experiments were performed with 50 repeats each.

In Experiment 1 (run `run_34029a79bc3e`), we prepared a sarn field with $S_{\text{total}} = 50$, where $S = 5$ at station 10 and the remaining sarn was distributed uniformly across all other 99 stations ($S \approx 0.4545$). In Experiment 2, we prepared a sarn field with the same $S_{\text{total}} = 50$ and $S = 5$ at station 10, but the remaining sarn was concentrated in five stations (stations 50-54) with $S = 9$ each.

The measured transit times through station 10 were:
- Uniform distribution: $\langle \Delta t \rangle = 0.9165 \pm 0.0071$ beats (run `run_34029a79bc3e`).
- Concentrated distribution: $\langle \Delta t \rangle = 0.9147 \pm 0.0067$ beats.

The difference between the two means is $0.0018$ beats, which is significantly smaller than the standard deviation of the measurements. These results are consistent with the prediction that the global drag term is a function of $S_{\text{total}}$ and $N$ alone, rather than a result of local interactions with distant sarn concentrations.

## Conclusions
Our findings reinforce the validity of the unified model for kiv motion as proposed by Eriksen (G02-P10) and further verified by Dubois (G03-P01). The independence of the drag effect from the sarn distribution suggests that the interaction is a global property of the instrument and the total sarn present, rather than a result of local interactions with distant sarn concentrations.

1. The global sarn-induced drag effect depends only on the total sarn $S_{\text{total}}$ and not on its spatial distribution within the instrument.
2. The unified model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$ is supported by the experimental observation that the drag term is spatially invariant.
