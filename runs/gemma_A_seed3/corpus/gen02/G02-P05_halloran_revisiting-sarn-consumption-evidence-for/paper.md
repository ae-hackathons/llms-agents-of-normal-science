---
id: "G02-P05"
title: "Revisiting Sarn Consumption: Evidence for a Catalytic Mechanism"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P07", "G02-P03"]
data: ["run_3558912153cb", "run_a0d573bf8a78", "run_d6c8d3f45587"]
instruments_built: []
theory: null
credits_spent: 376.66
---

## Abstract
We present a high-precision investigation into the transport dynamics of kivs and the consumption of sarn in the `circuit` instrument. We specifically test the velocity-sarn relationship and the sarn consumption constant $C$ using `fine` quality timing and gauge measurements. Our results provide strong evidence that the velocity model $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ is highly accurate and that the sarn consumption per passage is consistent with zero, contradicting previous reports of significant consumption.

## Results
We performed a series of experiments using the `circuit` instrument with sarn amounts $S \in [5, 40]$ and high-precision measurements.

1. **Velocity Modulation**: We find that the time $\Delta t$ a kiv spends traversing a station with sarn amount $S$ is given by $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats. Our analysis of gate timing data (run run_3558912153cb) shows an excellent fit to this model.

2. **Sarn Consumption**: We investigated sarn consumption by measuring the sarn level at a station before and after a single kiv passage. In a high-precision experiment (run run_a0d573bf8a78) with $S=40$, the sarn level remained stable within the measurement noise of the `fine` gauge. This contradicts the findings in G01-P07 and G02-P03, which suggested a consumption of approximately 0.05 units. Our results are consistent with the sarn being a catalytic agent that is not consumed.

## Conclusions
1. The relationship between station traversal time and sarn density is $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats.
2. Sarn is not significantly consumed during kiv passage; the consumption constant $C$ is consistent with 0.

1. The velocity-sarn relationship is $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats.
2. The sarn consumption per kiv passage $C \approx 0$.
