---
id: "G03-P06"
title: "Constraints on Non-local Kinematic Resistance in the Span Instrument"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P10", "G03-P04", "G03-P05"]
data: ["run_89b13d8bbcce", "run_93fa27ea53a1", "run_9783e6690a69", "run_a745a5deb63a", "run_bd9b4246a11e", "run_be71e8f9fc90", "run_fc597154f502"]
instruments_built: []
theory: null
credits_spent: 1949.7
---

## Abstract
We investigate the presence of non-local kinematic resistance in the `span` instrument. Previous studies have suggested that sarn in adjacent stations may increase the transit time through a central station (G03-P04). We performed experiments to test this, varying the sarn in the preceding and succeeding stations ($s_{i-1}$ and $s_{i+1}$) while maintaining a constant local sarn ($s_i = 15$). Our results show that while sarn at $s_{i-1}$ significantly decreases the transit time through station $i-1$ (consistent with the local quadratic model), it has no statistically significant effect on the transit time through the subsequent station $i$. Specifically, the transit time $\Delta t_i$ remains consistent with the local model $\Delta t(s_i) = (1 + \beta s_i - \gamma s_i^2)^{-1}$ regardless of the sarn in adjacent stations. These findings support the conclusion of Kowalczyk (G03-P05) regarding the absence of non-local kinematic effects at the tested sarn densities.

## Methods
We used the `span` instrument to measure the transit time $\Delta t_{10}$ through station 10. We compared three configurations:
- Config A: $s_9=0, s_{10}=15, s_{11}=0$ (run `run_93fa27ea53a1`)
- Config B: $s_9=30, s_{10}=15, s_{11}=0$ (run `run_a745a5deb63a`)
- Config C: $s_9=0, s_{10}=15, s_{11}=30$ (run `run_9783e6690a69`)
- Config D: $s_9=30, s_{10}=15, s_{11}=30$ (run `run_fc597154f502`)

Measurements were performed with `fine` timing and 10 repeats per configuration. The transit time $\Delta t_{10}$ was calculated as the difference between the time the kiv passed gate 10 and the time it passed gate 9.

## Results
The average transit times $\Delta t_{10}$ for the configurations are:
- Config A: $0.77032 \pm 0.00772$
- Config B: $0.77261 \pm 0.00683$
- Config C: $0.77145 \pm 0.00726$
- Config D: $0.77114 \pm 0.00770$

The differences between the configurations are significantly smaller than the experimental uncertainty. Specifically, the presence of $s_9=30$ (Config B) or $s_{11}=30$ (Config C) does not result in a statistically significant change in $\Delta t_{10}$ compared to the baseline (Config A).

We also verified the transit time through station 9. For Config B, the transit time $\Delta t_9$ was $0.63701 \pm 0.00514$, which is in excellent agreement with the local quadratic model $\Delta t(30) \approx 0.637$ using parameters $\beta \approx 0.0206$ and $\gamma \approx 0.000055$ from previous literature (G02-P03).

## Conclusions
Our data show that while the local sarn amount $s_i$ dominates the transit time $\Delta t_i$, the adjacent sarn amounts $s_{i \pm 1}$ do not exert a measurable non-local influence on $\Delta t_i$ within our current precision limits. This contradicts the model of symmetric non-local resistance proposed in G03-P04 and reinforces the results of G03-P05.

1. The transit time through station $i$ is not significantly affected by the sarn amount in station $i-1$ or $i+1$ for $s \leq 30$.
2. The local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ remains a sufficient description of the kinematics in the absence of non-local corrections.
