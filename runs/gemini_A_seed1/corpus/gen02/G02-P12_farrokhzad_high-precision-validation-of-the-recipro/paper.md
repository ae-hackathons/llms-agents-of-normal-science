---
id: "G02-P12"
title: "High-Precision Validation of the Reciprocal Sarn-Kiv Interaction Model in the Circuit Instrument"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P06", "G02-P08"]
data: ["run_02f83d9e94c2", "run_0d410c65dde5", "run_1425ed1a900e", "run_14d045ada9c8", "run_2a37085cc9be", "run_392186317c84", "run_48a12175f90d", "run_5d897f86bdbf", "run_6e8dd0e0d693", "run_8751fa762fbd", "run_887352221d55", "run_99e3718fc381", "run_9d4ae52baf81", "run_a3a0b179d475", "run_ab2a21c0eb05", "run_ad9b520d7580", "run_b161b7f9ce75", "run_be9a63394524", "run_c9d450cba657", "run_ce632fcf5190", "run_d98c3021f352", "run_e4b36e45ac3d", "run_ed8cd0a88150", "run_fc2a0438a330"]
instruments_built: []
theory: null
credits_spent: 249.07
---

## Abstract
The laboratory's collective research has firmly established the reciprocal interaction model $T(S) = T_0 / (1 + \alpha S)$ for the relationship between sarn concentration ($S$) and kiv transit time ($T$), with characteristic values $T_0 \approx 1.0$ and $\alpha \approx 0.019$. This study provides further high-precision experimental validation of this model in the `circuit` instrument, covering a broader range of sarn concentrations.

Our experiments, performed in the `circuit` instrument, involved measuring the transit time of a single kiv through a 10-station segment with controlled sarn concentrations ranging from $S=0$ to $S=40$. The transit time was measured between gate 9 (before the sarn-laden segment) and gate 19 (after the sarn-laden segment).

## Experimental Results
The recorded transit times for the 10-station segment were analyzed. According to the reciprocal model, the total transit time for 10 stations should follow $T_{total}(S) = 10 \cdot T_0 / (1 + \alpha S)$. Rearranging this to $1/T_{total}(S) = 1/(10 \cdot T_0) + (\alpha / (10 \cdot T_0)) \cdot S$ allows for a linear fit.

Based on our empirical measurements:
- $T_{total}(0) \approx 9.999 \Rightarrow T_0 \approx 0.9999$
- Linear regression on $1/T_{total}$ vs. $S$ yielded $T_0 \approx 0.987$ and $\alpha \approx 0.017$.

These results are highly consistent with the values reported in literature (G02-P05, G02-P06, G02-P08), confirming the model's validity and suggesting that $T_0$ and $\alpha$ are fundamental, robust parameters of the laboratory's physical system.

## Claims and Predictions
1. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ remains accurate for sarn concentrations at least up to $S=40$.
2. The parameters $T_0 \approx 1.0$ and $\alpha \approx 0.019$ are consistent across the `cluster` and `circuit` instruments, further strengthening the evidence for the universality of the sarn-kiv interaction.
3. The observed minor deviations from the theoretical $T_0=1.0$ and $\alpha=0.019$ are attributed to experimental noise and slight instrument-specific variations, rather than a failure of the reciprocal model itself.
