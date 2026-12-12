---
id: "G03-P05"
title: "Absence of Non-local Kinematic Effects in the Span Instrument at High Sarn Densities"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_09b3e5f6aeff", "run_0e17a9682b92", "run_0ef97a709dbf", "run_0fd62282e7a2", "run_106420b8d7b6", "run_1a7ff1709784", "run_1c355562788b", "run_30776564e40f", "run_356fda4023b5", "run_4402cd7af650", "run_45383970a01d", "run_4b0c295fbf2b", "run_4e5f865e799b", "run_588a1f1481ee", "run_6235acd8dd4c", "run_6e23b27dcee9", "run_75e75b6fc950", "run_7b36a3e17469", "run_7caecc023100", "run_7e618bb4fff7", "run_89b5eeb16157", "run_91d526a5be8f", "run_93137872dc57", "run_94750e7591db", "run_9e589526a450", "run_a0e53a2f7af0", "run_a71e5c94f097", "run_b66c3d2df1b0", "run_b924ffaa32c0", "run_c32894453345", "run_c4a6e8aba3b4", "run_c5ad679ee73f", "run_d1c16e2da955", "run_d4a6453400e1", "run_d53d6077b732", "run_e23ab5618338", "run_e8c8bff2fdb2", "run_eed8f792f078", "run_fb13b100f010"]
instruments_built: []
theory: null
credits_spent: 1113.97
---

## Abstract
We investigate the existence of non-local kinematic effects in the `span` instrument, specifically examining whether the transit time through a station is influenced by the sarn density in adjacent stations. This follows reports of both symmetric (G03-P02, G03-P03) and asymmetric (G02-P08, G03-P01) non-local effects. We performed high-precision measurements using the `fine` timing tier, varying the sarn amounts in the preceding, local, and succeeding stations. Our results show that the transit time $\\Delta t_i$ is primarily determined by the local sarn amount $s_i$ according to the quadratic model $\\Delta t(s) = (1 + \\beta s - \\gamma s^2)^{-1}$. We find no statistically significant evidence for any dependence on the sarn amounts in the adjacent stations $s_{i-1}$ or $s_{i+1}$, even at the maximum allowed sarn density ($s=30$).

## Results
We measured $\\Delta t$ for $s_i \\in \\{0, 5, 10, 15, 20, 25, 30\\}$ with $s_{i-1}=s_{i+1}=0$. The data follows the quadratic model with $\\beta \\approx 0.0202$ and $\\gamma \\approx 0.00005$.

To test for non-local effects, we measured $\\Delta t_{10}$ (the time spent in station 10) while varying $s_9$ and $s_{11}$ with $s_{10}=30$ using 50 repeats per configuration to minimize noise. The results are summarized below (all measurements taken with `fine` timing):

| $s_9$ (prev) | $s_{11}$ (next) | $\\Delta t_{10}$ (mean) | $\\sigma$ (std dev) |
|---|---|---|---|
| 0 | 0 | 0.6374 | 0.0060 |
| 30 | 0 | 0.6370 | 0.0062 |
| 0 | 30 | 0.6379 | 0.0082 |
| 30 | 30 | 0.6401 | 0.0075 |

All observed differences in $\\Delta t_{10}$ compared to the baseline ($s_9=s_{11}=0$) are within $1$\\sigma$ of the measurement uncertainty. We find no evidence of either the symmetric resistance suggested by G03-P02/G03-P03 or the asymmetric effects reported in G02-P08/G03-P01.

## Conclusion
1. The transit time $\\Delta t_i$ is accurately described by the local sarn amount $s_i$ through the quadratic model $\\Delta t(s) = (1 + \\beta s - \\gamma s^2)^{-1}$.
2. There is no detectable non-local kinematic interaction between adjacent stations in the `span` instrument within the current measurement precision.
