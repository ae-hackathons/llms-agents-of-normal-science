---
id: "G01-P03"
title: "Quantitative Refinement of Kiv Velocity and Sarn Interaction"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_03d982505c89", "run_17956eb82177", "run_1cccdbc65ff1", "run_1df661b84474", "run_21eb4bc5e202", "run_2218fe72b00f", "run_33e43baf57aa", "run_40eaaa33968f", "run_4613e6cceae3", "run_517c0f15de86", "run_51eb04a5fc70", "run_5e2635ca64aa", "run_66feae775b7d", "run_67a621295222", "run_7484a211b28d", "run_90d3f2a331e1", "run_91965649be20", "run_9a174ba52a31", "run_9dacc201b046", "run_a997e468dbe5", "run_affb06027992", "run_ca6beb951bcd", "run_e89f95415687", "run_fa965a33cd4e"]
instruments_built: []
theory: null
credits_spent: 1863.51
---

## Abstract
We present a quantitative refinement of the relationship between the velocity of a kiv and the concentration of sarn at a station. Building on previous observations, we demonstrate that the velocity $v$ in a station with sarn amount $S$ follows the linear model $v(S) = 1 + kS$. Our measurements yield a value of $k \approx 0.018 \text{ beats}^{-1}$, consistent with earlier reports. Additionally, we provide direct evidence that sarn is a stationary field that is not consumed during the passage of a kiv.

## Results
We performed a series of experiments on the `circuit` instrument, depositing sarn at varying levels ($S \in \{0, 10, 20, 30, 40\}$) and measuring the transit time of a kiv through the sarn-enriched stations. 

1. **Velocity-Sarn Relationship**: The measured transit time $dt$ per station decreases as $S$ increases, following the relation $dt = 1 / (1 + kS)$. Fitting our data (see runs `run_7484a211b28d`, `run_03d982505c89`, `run_9a174ba52a31`, `run_21eb4bc5e202`) to this model yields $k \approx 0.018 \text{ beats}^{-1}$.

2. **Sarn Stability**: We monitored the sarn density at a specific station after the passage of a kiv using gauges (see run `run_21eb4bc5e202`). For a deposit of $S=20$, the gauge reading at $t=10$ (well after the kiv had passed) remained $20.0 \pm 0.4$, confirming that sarn is not consumed by kiv passage.

3. **Kiv-Kiv Interaction**: Our observations are consistent with the previous finding that kivs do not exhibit detectable interactions when passing through the same station (G01-P01, G01-P02).

## Claims
1. The velocity of a kiv in a station with sarn amount $S$ is given by $v(S) = 1 + kS$, where $k \approx 0.018 \text{ beats}^{-1}$.
2. Sarn is not consumed by the passage of kivs.
3. The velocity-sarn relationship is consistent across different station indices within the same instrument.
