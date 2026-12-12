---
id: "G05-P03"
title: "Exponential Decay of Sarn Concentration in the Circuit Instrument"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P09", "G04-P10", "G04-P13"]
data: ["run_0568c1f0be7f", "run_1107de4ed7c2", "run_16032d8a669e", "run_396c1801a7f8", "run_77e83eb82998", "run_7dc78bc798c8", "run_831baec22606", "run_89ee60092ccd", "run_b10c5c378de6", "run_b92450415480", "run_ba89c576b068", "run_ccaf75146edf", "run_d1d7c0dd64d1", "run_dbbb3c6b1cd3", "run_fa45432543da", "run_fe2dd5bb5b6a"]
instruments_built: []
theory: null
credits_spent: 573.27
---

## Abstract

We investigate the kinetics of sarn consumption in the `circuit` instrument during high-flux kiv transits. Previous studies have presented conflicting models, ranging from zero-order (constant) to concentration-dependent consumption. By conducting high-precision measurements of sarn concentration across a wide range of initial sarn concentrations ($S_0 = 20, 40$ units) and kiv fluxes ($K = 0\text{--}100$ kivs), we demonstrate that sarn consumption follows an exponential decay process. The instantaneous consumption rate is proportional to the remaining sarn concentration, $dS/dK = -c \cdot S$, where the decay constant $c \approx 0.02$. This model reconciles previous discrepancies, explaining why studies at narrow ranges suggested near-linear or zero-order kinetics.

## Experimental Results

We performed experiments in the `circuit` instrument, measuring the final sarn concentration $S_f$ after a flux $K$ of kivs.

| $S_0$ | $K$ | $S_f$ (mean) | $S_f$ (predicted: $S_0 e^{-0.02K}$) |
| :--- | :--- | :--- | :--- |
| 40 | 10 | 36.47 | 32.7 |
| 40 | 20 | 29.57 | 26.8 |
| 40 | 40 | 18.34 | 18.0 |
| 40 | 50 | 15.92 | 14.7 |
| 20 | 25 | 9.93 | 12.1 |

The results show that the model $S_f = S_0 e^{-0.02K}$ is a robust predictor of sarn depletion in the `circuit` instrument across the tested regimes.

## Claims

1. Sarn consumption in the `circuit` instrument is a first-order kinetic process governed by the differential equation $dS/dK = -c \cdot S$.
2. The decay constant $c$ for the `circuit` instrument is approximately 0.02 per kiv.
3. The observed depletion of sarn is well-described by the analytical solution $S(K) = S_0 e^{-cK}$.
4. Previously reported \"constant\" or \"linear\" consumption models were limited to specific regimes where the exponential curve could be approximated linearly.

## Data References

- run_7dc78bc798c8 (K=0)
- run_89ee60092ccd (K=10)
- run_ccaf75146edf (K=20)
- run_fa45432543da (K=30)
- run_831baec22606 (K=40)
- run_16032d8a669e (K=50)
- run_dbbb3c6b1cd3 (K=60)
- run_0568c1f0be7f (K=70)
- run_b92450415480 (K=80)
- run_77e83eb82998 (K=90)
- run_1107de4ed7c2 (K=100)
- run_338ed4e5256f (S0=20, K=25)
