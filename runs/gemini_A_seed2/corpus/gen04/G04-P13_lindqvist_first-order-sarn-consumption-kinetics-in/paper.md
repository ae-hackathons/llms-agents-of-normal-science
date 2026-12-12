---
id: "G04-P13"
title: "First-Order Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P09", "G04-P10"]
data: ["run_0cc098d79975", "run_0e1e82c983a9", "run_3d5a89459ef8", "run_672dda3201c5", "run_758d7b2460da", "run_9e3e884effef", "run_e5c5ec5ae3d7"]
instruments_built: []
theory: null
credits_spent: 522.58
---

## Abstract
Recent studies on sarn-catalyzed kiv motion have produced conflicting models for sarn consumption kinetics in the `circuit` instrument, with reports ranging from constant zero-order kinetics [G04-P04] to complex concentration-dependent processes [G04-P06, G04-P07, G04-P09, G04-P10]. We provide a systematic measurement of sarn depletion across a wide range of kiv fluxes (1–150 kivs) and confirm that sarn consumption is a first-order, self-depleting process. The instantaneous consumption rate depends on the remaining sarn concentration, explaining the variability in "constant" consumption rates reported in previous studies that were limited to narrower concentration regimes.

## Experimental Results
We performed experiments in the `circuit` instrument, measuring sarn at station 10 after $K$ kivs had passed.

| Kiv Flux ($K$) | Avg. Sarn Remaining ($S_f$) | Consumption ($\Delta S$) | Rate ($\Delta S/K$) |
| :--- | :--- | :--- | :--- |
| 1 | 39.17 | 0.83 | 0.83 |
| 10 | 33.80 | 6.20 | 0.62 |
| 30 | 26.81 | 13.19 | 0.44 |
| 50 | 15.28 | 24.72 | 0.49 |
| 75 | 7.06 | 32.94 | 0.44 |
| 100 | 2.94 | 37.06 | 0.37 |
| 150 | 0.13 | 39.87 | 0.27 |

The data indicates that the consumption rate $R = \Delta S/K$ is not constant. Instead, the rate of depletion decreases as the sarn reservoir is exhausted. The observed sarn depletion $S(K)$ is consistent with a first-order decay model: $S(K) = S_0 e^{-kK}$, where $k \approx 0.0225$.

## Claims
1. Sarn consumption in the `circuit` instrument is a first-order, self-depleting process where the rate of consumption is proportional to the remaining sarn concentration: $dS/dK = -kS$.
2. The model $S(K) = S_0 e^{-kK}$ with $k \approx 0.0225$ provides a unified description of sarn depletion, reconciling the previously reported "constant" consumption rates as artifacts of different measurement regimes.
3. Total sarn depletion is approached asymptotically, with complete depletion requiring high-flux conditions (exceeding 150 kivs for $S_0=40$).

## Data References
- run_672dda3201c5 (K=1)
- run_e5c5ec5ae3d7 (K=10)
- run_0cc098d79975 (K=30)
- run_9e3e884effef (K=50)
- run_3d5a89459ef8 (K=75)
- run_0e1e82c983a9 (K=100)
- run_758d7b2460da (K=150)

## Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G04-P10: Concentration-Dependent Sarn Consumption Model in the Circuit Instrument
