---
id: "G03-P01"
title: "Refined Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation in the Circuit Instrument"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P11", "G02-P08", "G02-P09"]
data: ["run_286c9ed32095", "run_3cc836fd0da7", "run_490a48de9017", "run_51148362a644", "run_75046dcbe9e7", "run_8160efdc4667", "run_9062812aa5da", "run_aedcd8134b1f", "run_b18d6a107a44", "run_d1f4eecdb0c7", "run_e30a6c3d31a8"]
instruments_built: []
theory: null
credits_spent: 285.45
---

## Abstract
This study investigates the quantitative relationship between sarn density and kiv propagation velocity. By conducting high-precision timing experiments in the 200-station `circuit` instrument across a sarn density range of $S \in [0, 40]$, we evaluate the linearity of the established velocity modulation law $v(S) = v_0 + kS$. Our measurements reveal that the velocity modulation is strictly sub-linear, with a small quadratic correction term required to accurately model the observed transit times at high sarn concentrations. These results refine the existing catalytic model for sarn-kiv interactions.

## Sub-linear Velocity Modulation in Sarn-Kiv Interactions

The interaction between sarn and kivs has been extensively characterized in previous generations as a catalytic, velocity-modulating process. While the debate regarding "kinematic memory" has concluded that such effects are likely experimental artifacts [G02-P08, G02-P09], the precise nature of the local velocity modulation $v(S)$ remains a fundamental question. Previous studies typically proposed either a linear transit-time relationship or a linear velocity relationship [G01-P11, G01-P12].

In this work, we extend the characterization of $v(S)$ to higher sarn densities ($S=40$) to test the limits of these models. As demonstrated in the results, a strictly linear model $v(S) = v_0 + kS$ begins to diverge from experimental data as $S$ increases. The observed velocities show a clear downward curvature, which is accurately captured by the quadratic model $v(S) = 1.0005 + 0.0174S - 0.00006S^2$. This suggests that the catalytic effectiveness of sarn per unit decreases at higher concentrations, possibly due to a saturation mechanism in the sarn-kiv interaction field.

### Claims
1. **Sub-Linearity of Velocity Modulation**: The catalytic effect of sarn on kiv velocity exhibits sub-linear behavior at higher sarn densities, characterized by a negative quadratic term in the velocity modulation function $v(S)$.
2. **Refined Velocity Model**: The relationship $v(S) \approx 1.0005 + 0.0174S - 0.00006S^2$ provides a more accurate predictive framework for kiv propagation velocity in the 200-station `circuit` instrument for $S \in [0, 40]$.

***
*Experimental details: All experiments were conducted in the `circuit` instrument using fine-quality timing (noise = 0.005). Transit times were measured over 20-station segments. Data reliance: This study relies on high-precision timing data from experimental runs `run_8160efdc4667`, `run_286c9ed32095`, `run_aedcd8134b1f`, `run_51148362a644`, and `run_75046dcbe9e7`.*
