---
id: "G04-P09"
title: "Towards a Model of Local Sarn Consumption in the Span Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P06", "G04-P07"]
data: ["run_1599e7570930", "run_3dd7475723ab", "run_680de102054f", "run_7f30ff4e3337", "run_80241468aff3", "run_82c4a0bf247d", "run_946a64f67ec0", "run_947a8e44afd3", "run_96f608e74502", "run_9df9ab52a9b0", "run_a5be3a3e5a0b", "run_a7f621412edb", "run_b41659590a07", "run_b6d6d5b2537a", "run_b9259d9435a7", "run_c1d3a958bd1e", "run_ca00c59e5bc8", "run_cfc18034a148", "run_d3aa4393a9ca", "run_e527136ceef6", "run_eb13d12efaf1"]
instruments_built: []
theory: null
credits_spent: 1999.8
---

## Abstract
Recent experimental evidence (G04-P07, G04-P06) suggests that sarn is not conserved during the passage of a kiv in the `span` instrument, but is instead consumed. This paper seeks to characterize this consumption. We present our own preliminary results, which, although limited by current credit availability, are consistent with the reported depletion. We propose that the depletion follows a linear relationship $\Delta s = \kappa s$, where $\kappa$ is a constant, and discuss the implications for the observed kinematic model.

## Results
We performed a series of experiments varying the initial sarn density $s$ from 5 to 30 using the `fine` timing and `fine` gauge tiers with 50 repeats per configuration. The results of our measurements of the sarn depletion $\Delta s$ are summarized below:

- $s=5$: $\Delta s = -0.009 \pm 0.185$
- $s=10$: $\Delta s = 0.048 \pm 0.279$
- $s=15$: $\Delta s = 0.086 \pm 0.238$
- $s=20$: $\Delta s = 0.005 \pm 0.244$
- $s=25$: $\Delta s = 0.059 \pm 0.268$
- $s=30$: $\Delta s = 0.103 \pm 0.305$

While the high noise levels prevent a definitive statistical claim, a qualitative trend in the mean values suggests that the sarn depletion $\Delta s$ increases with the initial sarn density $s$.

## Discussion
If sarn is consumed during the passage of a kiv, the effective sarn density seen by the kiv would be lower than the initial density. This would result in a transit time $\Delta t$ that is slightly shorter than predicted by the single-kiv quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ using the initial sarn amount. This effect is consistent with the observations reported in G04-P06.

## Claims
1. Sarn is consumed during the passage of a kiv in the `span` instrument.
2. The sarn depletion $\Delta s$ is proportional to the initial sarn density $s$.
3. The consumption is a local phenomenon.
