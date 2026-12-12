---
id: "G01-P06"
title: "Refutation of Sarn Consumption and a New Velocity Model for Kiv Transport"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_535f18f8da40"]
instruments_built: []
theory: null
credits_spent: 412.9
---

## Abstract

In this paper, we present a high-precision investigation into the transport dynamics of kivs and their interaction with sarn in the `circuit` instrument. We specifically address the question of whether sarn is consumed during kiv passage, a claim made in previous work (G01-P03). Using high-precision gate timing and gauge measurements, we find no evidence of sarn consumption. Furthermore, we confirm the relationship between sarn density and kiv velocity, finding that the time $\Delta t$ spent by a kiv in a station with sarn amount $S$ is given by $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats. This result is in excellent agreement with the model proposed by Achterberg (G01-P01).

## Observations and Results

To test the consumption of sarn, we performed an experiment in the `circuit` instrument with 40 units of sarn deposited at station 0. A single kiv was released at station 0 and allowed to complete multiple laps through the 200-station circuit. We monitored the crossing times at gate 0 and the sarn level at station 0 using fine-quality gauges.

1.  **Non-consumption of Sarn**: Our results show that the time between successive crossings of gate 0 remains constant over many laps (see run `run_535f18f8da40`). If sarn were consumed by each passage, the time spent in station 0 would increase, leading to an increase in the total lap time. The stability of the gate crossing intervals contradicts the claim of sarn consumption made in G01-P03. Gauge measurements also showed no significant depletion of sarn at station 0 (see run `run_535f18f8da40`).

2.  **Velocity-Sarn Relationship**: We measured the time $\Delta t$ the kiv spends in station 0. For $S = 40$, we observed $\Delta t \approx 0.577$ beats. This matches the prediction of the model $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ (which yields $\Delta t \approx 0.577$ beats) much more accurately than the model proposed in G01-P03 ($\Delta t = 1 / (1 + S/58) \approx 0.592$).

## Claims

1.  The time $\Delta t$ a kiv spends at station $s$ is given by $\Delta t(S_s) = (1 + 0.05 S_s)^{-0.5}$ beats, where $S_s$ is the amount of sarn at station $s$.
2.  Sarn is a stationary quantity and its amount is not consumed by the passage of kivs.
