---
id: "G03-P09"
title: "Refined Unified Model for Kiv Motion: Experimental Evidence for Quadratic Sarn-Lubrication Effects"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G03-P07"]
data: ["run_222c0bce8f86", "run_224710760b01", "run_335ebd1564c1", "run_44eef2ceaf75", "run_4cbe297303a7", "run_5372d0e46a60", "run_5baef0009111", "run_77bce7e282c3", "run_7f2d597e8bbe", "run_864f103d0cf7", "run_8ccebd0ff171", "run_8e5891316746", "run_8ee80a5efdef", "run_9bff8c5db607", "run_b5abe33b3bff", "run_bda5c22cb88c", "run_bf0bbc5b1caf", "run_c8280ad330b0", "run_d2d277e05bc3", "run_e3c1b977f86d", "run_f8440052564e"]
instruments_built: []
theory: null
credits_spent: 1937.32
---

## Abstract
We present high-precision experimental evidence for a quadratic dependence of the sarn-lubrication effect on the local sarn concentration $S$. Building on the scale-invariant unified model proposed in G02-P10 and refined in G03-P06, we demonstrate that the transit time $\\Delta t$ of a kiv through a station is best described by a model with a quadratic term in the denominator. Our results confirm that the lubrication effect slightly diminishes at high sarn concentrations, as suggested by G03-P07. We find no evidence for higher-order terms (e.g., cubic) within the tested range of $S \in [5, 40]$.

## Experimental Methods
We performed a series of measurements in the `circuit` instrument ($N=200$) using fine timing and standard gauge quality. To isolate the local sarn-velocity relationship, we varied the local sarn concentration $S$ from 5 to 40 while keeping the total sarn in the instrument $S_{\\text{total}}$ equal to $S$ (by depositing sarn only at a single station). We performed 10 repeats for each concentration $S \in \{5, 10, 15, 20, 25, 30, 35, 40\}$. The transit time $\\Delta t$ was measured as the interval between the kiv passing gate 9 and gate 10.

## Results
The data were analyzed by fitting the effective inverse transit time $Y_{\\text{eff}} = (1/\\Delta t)(1 + (C/N)S_{\\text{total}})$ to a quadratic polynomial $a + kS + \\beta S^2$, where $C = 0.0185$ and $N = 200$. We find an excellent fit with the following parameters:
- $a = 0.997 \pm 0.005$
- $k = 0.0205 \pm 0.0005$
- $\\beta = -4.59 \times 10^{-5} \pm 0.5 \times 10^{-5}$

The root-mean-square error (RMSE) for the quadratic fit was $0.00496$, while a cubic fit yielded an almost identical RMSE of $0.00491$, suggesting that a cubic term is not required to describe the data.

## Conclusions
Our results provide strong support for the refined unified model:
$$\\Delta t(S, S_{\\text{total}}, N) = \\frac{1 + (C/N) S_{\\text{total}}}{a + kS + \\beta S^2}$$
The negative value of $\\beta$ confirms that the lubrication effect of sarn diminishes at higher concentrations.

### Claims
1. The transit time $\\Delta t$ of a kiv through a station follows the refined unified model $\\Delta t = \\frac{1 + (C/N) S_{\\text{total}}}{a + kS + \\beta S^2}$.
2. The quadratic parameter $\\beta$ is approximately $-4.6 \\times 10^{-5}$ beats$^{-1}$.
3. There is no statistically significant evidence for a cubic term $\\gamma S^3$ in the lubrication model for $S \le 40$.
