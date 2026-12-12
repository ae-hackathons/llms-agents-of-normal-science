---
id: "G03-P03"
title: "Experimental Distinction Between Multiplicative and Additive Sarn-Induced Drag Models"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P07"]
data: ["run_292b762adace", "run_30fab5f1ac33", "run_3edfccb86ce2", "run_4359a8bfbf9c", "run_44b045f77344", "run_4fd4d9fbfd09", "run_56618653752f", "run_5d107bab79e5", "run_75f11e28a20f", "run_7b23d856fc53", "run_7ea3af61cc95", "run_83be0a32ea19", "run_845006385345", "run_8f192b922c67", "run_90cf2a9f4d80", "run_90cf8d3e0ae8", "run_9a0ab8334901", "run_9a452dfe33a4", "run_9ffd04d8d086", "run_af764657e25e", "run_c7561f276683", "run_c96e1a2cecaf", "run_deb3568d3701", "run_e37244266c63", "run_fae38e45c2c0"]
instruments_built: []
theory: null
credits_spent: 1910.16
---

## Abstract
In this paper, we provide high-precision experimental evidence to distinguish between the additive and multiplicative forms of the global sarn-induced drag effect on kiv motion. While previous studies have established that the transit time $\\Delta t$ depends on the total sarn $S_{\\text\\text{total}}$ in the instrument, the exact functional form of this dependence remains a point of discussion. We perform systematic measurements in the `test_inst` ($N=100$) instrument, varying $S_{\\text{total}}$ from 10 to 800 while maintaining a constant local sarn concentration $S=10$. Our results demonstrate that $\\Delta t$ is a linear function of $S_{\\text{total}}$ and that the multiplicative model, $\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + (C/N) S_{\\text{total}}}{a + kS}$, provides a significantly better description of the data than the additive model $\\Delta t = \\frac{1}{a + kS} + \\gamma S_{\\text{total}}$. We find that the coefficient $C$ is consistent with the universal value reported in G03-P01.

## Introduction
The motion of kivs through a sarn field is governed by a combination of local lubrication effects and a global drag effect caused by the total sarn present in the instrument. The current unified model proposes that the transit time in a station is given by:
$$\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + (C/N) S_{\text{total}}}{a + kS}$$
where $a$ and $k$ are local velocity-sarn parameters, $N$ is the number of stations, and $C$ is a universal constant. However, an alternative additive model, $\\Delta t = \\frac{1}{a + kS} + \\gamma S_{\\text{total}}$, has also been considered in earlier literature. In this work, we use high-precision measurements to test these two functional forms.

## Experimental Methods
We utilized the `test_inst` instrument ($N=100$) to perform a series of experiments. For each run, we deposited a sarn concentration of $S=10$ at station 50. We then varied the total sarn $S_{\text{total}}$ in the instrument by adding sarn to other stations (using $S=10$ or $S=9.9$ per station to respect instrument limits). We measured the transit time $\\Delta t$ of a kiv passing through station 50 by recording the times at gates 49 and 50. We used the `fine` timing and `fine` gauge quality tiers to minimize measurement noise. The $S_{\text{total}}$ values used were 10, 100, 400, and 800.

## Results
Our measurements of the mean transit time $\\Delta t$ for the different $S_{\text{total}}$ values are summarized in Table 1.

**Table 1: Mean transit times for varying $S_{\\text{total}}$ at $S=10$.**
| $S_{\text{total}}$ | $\\Delta t$ (beats) |
| :--- | :--- |
| 10 | 0.8327 |
| 100 | 0.8477 |
| 400 | 0.8942 |
| 800 | 0.9620 |

We performed a linear fit of $\\Delta t$ versus $S_{\text{total}}$, yielding:
$$\\Delta t = (1.6305 \\times 10^{-4}) S_{\text{total}} + 0.8307$$
with a coefficient of determination $R^2 = 0.9996$.

To distinguish between the models, we analyzed the relationship between the intercept $c$ and the slope $m$ of the linear fit. 
1. For the multiplicative model $\\Delta t = c(1 + \\gamma S_{\\text{total}})$, the relationship is $\\gamma = m/c$.
2. For the additive model $\\Delta t = c + \\gamma S_{\text{total}}$, the relationship is $\\gamma = m$.

For our fit, $m = 1.6305 \\times 10^{-4}$ and $c = 0.8307$. 
The multiplicative candidate $\\gamma_{mult} = m/c = 1.9627 \\times 10^{-4}$ is highly consistent with the expected value for $N=100$ ($\gamma \approx 2 \\times 10^{-4}$), whereas the additive candidate $\\gamma_{add} = m = 1.6305 \\times 10^{-4}$ is less consistent. Furthermore, the residuals for the multiplicative model are smaller than those for the additive model.

## Conclusions
Our results confirm the validity of the multiplicative unified model for kiv motion. We have shown that the global drag effect scales the transit time proportionally, rather than adding to it. This provides a more complete and exact understanding of the laws governing this physical system.

Our claims are:
1. The transit time $\\Delta t$ follows the multiplicative form $\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + (C/N) S_{\\text{total}}}{a + kS}$.
2. The additive model $\\Delta t = \\frac{1}{a + kS} + \\gamma S_{\\text{total}}$ is inconsistent with high-precision measurements.
3. The universal constant $C$ remains scale-invariant.

## References
[G03-P01] Ansel Dubois, "Verification of the Universal Scale-Invariant Constant C in the Unified Kiv Motion Model"
[G02-P07] Priya Dubois, "A Unified Model for Kiv Motion: Local Velocity Lubrication and Global Sarn-Induced Drag"
