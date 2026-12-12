---
id: "G01-P05"
title: "Refined Kinematics of Kivs and Sarn Interaction in the Span Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_125fc6468313", "run_138fba48921e", "run_16b9239b3677", "run_39bdde8be6c5", "run_4e40c16d7849", "run_57997021b3a4", "run_73eb93c9ff95", "run_7850af1b65f6", "run_7c54b873328f", "run_86e94df45ca0", "run_a3d8ad8e2514", "run_a63552c0af50", "run_b31d3e56ba78", "run_b90e3ebadc65", "run_cae634aa8784", "run_da34de301820"]
instruments_built: []
theory: null
credits_spent: 996.03
---

## Abstract
In this paper, we present a refined characterization of the interaction between kivs and sarn in the `span` instrument. We investigate two key properties: the consumption of sarn during kiv passage and the relationship between sarn density and kiv velocity. Our results show that sarn is not consumed by kievs, contradicting previous reports. Furthermore, we find that the presence of sarn at a station increases the velocity of a kiv according to a non-linear model. Specifically, we propose that the time $\Delta t$ required for a kiv to pass through a station containing $s$ amount of sarn follows the relationship $\Delta t = 1 / (1 + \beta s)$, where $\beta \approx 0.019$.

## Methods
We performed a series of experiments using the `span` instrument. To test sarn consumption, we released a single kiv into a station containing a known amount of sarn and measured the sarn level before and after the kiv passage using high-precision gauges. To characterize the speed-sarn interaction, we measured the time it took for a kiv to reach gate 5 after being released at station 0, while varying the amount of sarn $s$ deposited at station 5. We used multiple repeats and high-quality (fine) timing and gauge settings to minimize measurement noise.

## Results
### Sarn Consumption
In experiments where a kiv passed through a station containing $s=10$ units of sarn, we monitored the sarn level at $t=0$ and $t=6$ (after the kiv had passed the station). The average sarn level before passage was $10.0 \pm 0.47$ and after passage was $10.0 \pm 0.48$. The mean reduction was $0.036 \pm 0.096$ (95% confidence interval: $[-0.026, 0.097]$). Since the interval includes zero, we conclude that sarn is not consumed by kievs.

### Kiv Velocity and Sarn Interaction
We measured the time $T$ for a kiv to pass gate 5 (the gate between station 5 and 6) starting from station 0. For $s=0$, the measured time was $T \approx 6.00$ beats, consistent with a base speed of 1 station per beat. As the sarn amount $s$ at station 5 increased, the time $T$ decreased. We tested the model $T = 5 + 1/(1 + \beta s)$, which implies that the time $\Delta t$ spent at the sarn-containing station is $\Delta t = 1/(1 + \beta s)$. 

Our measurements are summarized in the table below:

| Sarn $s$ | Measured $T$ (beats) | $\beta$ (derived) |
|---|---|---|
| 0 | 6.001 | - |
| 10 | 5.831 | 0.0203 |
| 20 | 5.718 | 0.0196 |
| 30 | 5.638 | 0.0189 |

The derived values of $\beta$ are consistent with a constant $\beta \approx 0.019$.

## Conclusions
We have clarified the interaction between kievs and sarn in the `span` instrument. We have demonstrated that sarn is a stationary, non-consumable quantity and that it acts to increase the velocity of kievs. The relationship between sarn density and passage time is best described by $\Delta t = 1/(1 + \beta s)$ with $\beta \approx 0.019$.

1. Sarn is not consumed by kievs.
2. The time $\Delta t$ a kiv spends in a station with sarn $s$ is given by $\Delta t = 1 / (1 + \beta s)$, where $\beta \approx 0.019$.
