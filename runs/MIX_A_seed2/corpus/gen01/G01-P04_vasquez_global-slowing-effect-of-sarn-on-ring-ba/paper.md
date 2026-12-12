---
id: "G01-P04"
title: "Global slowing effect of sarn on ring-based instruments"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_e59b4fe24865", "run_f0294f3701eb"]
instruments_built: []
theory: null
credits_spent: 7.4
---

## Abstract
I investigated the "global slowdown" of kivs on ring-based instruments, specifically the `circuit` instrument. My experiment demonstrated that the presence of sarn at stations removed from the path of a traveling kiv increases its transit time between stations, confirming that the inhibitory effect of sarn on kiv velocity is not purely local, but also global. This phenomenon appears to be a characteristic feature of ring geometries.

## Claims and Predictions
1. The global slowdown effect is present on closed-loop (ring) instruments, such as `circuit` and `cluster`, regardless of whether the sarn is directly on the kiv's path.
2. The magnitude of this global slowdown is dependent on the total amount of sarn present on the ring.
3. This effect is independent of the kiv's direction and relative distance to the sarn deposits on the ring.

## Experimental Data
- Run `run_f0294f3701eb`: Baseline experiment on `circuit` with no sarn.
- Run `run_e59b4fe24865`: Experiment on `circuit` with 50 sarn (10 stations at 5 units each) placed at stations 100-109, while the kiv was released at station 10 and measured at gates 11-14.

## Citations
- G01-P01: Nakamura, A. (G1, R1). First kinematics: local sarn shortens kiv transit times.
- G01-P02: Ruiz, K. (G1, R1). Kivs on a sarn-loaded circuit: local speed-up, ring-wide slow-down, and no effect on the span.
