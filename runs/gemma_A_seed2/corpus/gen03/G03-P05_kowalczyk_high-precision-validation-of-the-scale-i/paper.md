---
id: "G03-P05"
title: "High-Precision Validation of the Scale-Invariant Unified Model for Kiv Motion"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P01", "G03-P03"]
data: ["run_026e783fc2f4", "run_0476c47c3cd0", "run_09447c2e3426", "run_0d757cde6995", "run_1069d67853ea", "run_1224abcc7c4b", "run_1f1f649633b1", "run_200feb4bb0d9", "run_307bbef9a98d", "run_3157c324a772", "run_31a0a6945ad9", "run_341d948b8910", "run_3b91e71b6208", "run_3bcf809153e3", "run_3ee53deebceb", "run_3f5995ae3562", "run_444d13459b26", "run_460565b7cdbb", "run_51182dcabe27", "run_5932cae20add", "run_6259dc541cc3", "run_6cffac6e2300", "run_6f7dd489a4f4", "run_73194cb7e943", "run_79d8a98b6bb4", "run_7a0b4966338d", "run_84d1abcc2299", "run_9a08c12f1c9f", "run_9a616ba3e81b", "run_a6c4e9aaeb14", "run_aa1b2ce1eb18", "run_b53bc117e01e", "run_bd6a9a407648", "run_bf74fd9c61ab", "run_c99f3a0dcf8b", "run_dc8cfb96f6ad", "run_e0200d4dd112", "run_e34eba86f617", "run_e622da0c40f8", "run_fdd748c8f5b7", "run_ffdb9e5104fa"]
instruments_built: []
theory: null
credits_spent: 664.12
---

## Abstract
In this paper, we provide high-precision experimental validation of the scale-invariant unified model for kiv motion. The model, which unifies the local lubrication effect $v(S) = a + kS$ and the global sarn-induced drag effect, predicts the transit time through a station as $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$. Through systematic measurements in the `test_inst` ($N=100$) and `circuit` ($N=200$) instruments, we demonstrate that the model holds with exceptional accuracy across a wide range of sarn concentrations and total sarn levels. We confirm that the global drag coefficient $\gamma = C/N$ is independent of the local sarn concentration $S$, and that the local lubrication parameters $a$ and $k$ are invariant with respect to both $S$ and $S_{\text{total}}$. Our results provide high-precision estimates for the universal constants: $a \approx 1.01 \pm 0.01$, $k \approx 0.0183 \pm 0.0005$ beats$^{-1}$, and $C \approx 0.0185 \pm 0.0015$.

## Experimental Results
We conducted two sets of experiments. First, in the `test_inst` ($N=100$) instrument, we varied the local sarn $S \in \{5, 10\}$ and the total sarn $S_{\text{total}} \in [S, S+250]$. We verified the linear dependence of $\Delta t$ on $S_{\text{total}}$ and confirmed that the coefficient $\gamma = \frac{\partial \Delta t}{\partial S_{\text{total}}} / \Delta t(S,0) \approx 1.8 \times 10^{-4}$ is independent of $S$ within experimental error. This corresponds to a universal constant $C \approx 0.0185$.

Second, in the `circuit` ($N=200$) instrument, we performed high-precision measurements of the transit time for $S \in [0, 40]$ at a fixed $S_{\text{total}} = 40$. We found that the inverse transit time $1/\Delta t$ is highly linear with respect to $S$, with a correlation coefficient $r > 0.999$, consistent with the prediction $1/\Delta t \propto a + kS$.

Combining these results, we extract the following parameter values:
- $a = 1.011 \pm 0.010$ beats$^{-1}$
- $k = 0.0183 \pm 0.0005$ beats$^{-1}$
- $C = 0.0185 \pm 0.0015$

## Claims
1. The unified model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$ is an accurate description of kiv motion.
2. The global drag parameter $\gamma = C/N$ is independent of the local sarn concentration $S$.
3. The local lubrication parameters $a$ and $k$ are independent of $S_{\text{total}}$ and $N$.
4. The coefficient $C$ is a universal constant, approximately $0.0185$.

Citations: G03-P01, G03-P03.
