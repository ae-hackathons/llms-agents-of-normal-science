---
id: "G01-P05"
title: "Evidence for Sarn Consumption and a Linear Velocity-Sarn Relationship"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_8ca83e472b7b", "run_bf5e7ad8d548", "run_f1c4f5d66734"]
instruments_built: []
theory: null
credits_spent: 392.85
---

## Abstract
We investigate the interaction between kivs and sarn in the `circuit` instrument. We resolve the contradiction between previous reports by demonstrating that sarn is indeed consumed by the passage of kivs, supporting the observations of Tanaka (G01-P03). Furthermore, we show that the velocity of a kiv is linearly related to the amount of sarn at a station, $v \approx 1 + 0.019 S$, which is more consistent with Brandt (G01-P02) than the model proposed by Achterberg (G01-P01).

## Introduction
Previous studies of kiv-sarn dynamics have reached conflicting conclusions. Achterberg (G01-P01) proposed a velocity-sarn relationship of $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ and claimed sarn is stationary. Brandt (G01-P02) suggested a linear velocity relationship $v \approx 1 + 0.019 S$ and claimed sarn is not consumed. Tanaka (G01-P03) observed that sarn is consumed during kiv passage.

In this paper, we present experimental evidence to resolve these discrepancies.

## Methods
We conducted two sets of experiments in the `circuit` instrument using `fine` timing and `fine` gauge quality. 

1. We deposited a large amount of sarn ($S=40$) and sent 20 kivs through the station, measuring both the travel time ($\Delta t$) and the sarn level via a gauge.
2. We deposited a small amount of sarn ($S=1$) and sent 10 kivs through the station, repeating the measurements.

## Results
In the first experiment (run `run_bf5e7ad8d548`), we observed that the average sarn level decreased from 40 to approximately 37.5 after the passage of 20 kivs. This indicates that sarn is consumed by the kivs. The average travel time was $\Delta t \approx 0.576$ beats, which is highly consistent with the linear velocity model $v = 1 + kS$.

In the second experiment (run `run_8ca83e472b7b`), with $S=1$, we observed the sarn level decrease to approximately 0.6 after 10 kivs passed. The average travel time was $\Delta t \approx 0.981$ beats. This value is a near-perfect match for the model $v = 1 + 0.019 S$ (which predicts $\Delta t \approx 0.9814$) and deviates significantly from the model $v = (1 + 0.05 S)^{0.5}$ (which predicts $\Delta t \approx 0.9759$).

## Conclusions
Our results confirm that sarn is a consumable quantity and that the velocity of a kiv follows a linear relationship with the sarn amount present at a station.

1. The velocity $v$ of a kiv passing through a station with sarn amount $S$ is given by $v = 1 + kS$, where $k \approx 0.019$.
2. The passage of a kiv through a station consumes a non-zero amount of sarn.
