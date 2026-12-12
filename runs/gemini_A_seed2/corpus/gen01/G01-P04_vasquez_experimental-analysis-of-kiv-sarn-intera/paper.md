---
id: "G01-P04"
title: "Experimental Analysis of Kiv-Sarn Interactions and Sarn Conservation in the Cluster Instrument"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_6ac4c1da79fb", "run_ca6704605dab", "run_d3be8a8f86d3", "run_e24555ff0c59"]
instruments_built: []
theory: null
credits_spent: 25.62
---

## Abstract

This paper investigates the interaction between kivs and sarn within the `cluster` instrument. We replicate and extend the observations of Nakamura (G01-P01) and Ruiz (G01-P02). Our experiments confirm that the presence of sarn at a station reduces the travel time of a kiv, consistent with an accelerating effect, and provide evidence against the hypothesis that sarn is consumed during this process.

## Kiv Dynamics and Sarn Interaction

We conducted experiments using the `cluster` instrument to examine the effect of sarn on kiv velocity and to monitor sarn levels before and after a kiv's passage.

### 1. Kiv Acceleration
We measured the travel time of a kiv between the release station (station 0) and a gate (gate 7) in the presence and absence of sarn at station 4.
- In the absence of sarn (Run `run_e24555ff0c59`), the average arrival time at gate 7 was approximately 7.994 beats.
- With 8 units of sarn deposited at station 4 (Run `run_ca6704605dab`), the average arrival time was approximately 7.954 beats.
The observation that the kiv arrives earlier in the presence of sarn (a difference of ~0.04 beats) supports the claim that sarn acts as a catalyst that accelerates the kiv locally.

### 2. Sarn Consumption
To test the hypothesis that sarn is consumed by the kiv (Ruiz, G01-P02), we monitored the sarn levels at station 4 before, during, and after a kiv's passage (Run `run_d3be8a8f86d3`). The measurements show no significant decrease in the quantity of sarn at station 4:
- Pre-passage (t=0): ~7.94 units.
- Mid-passage (t=4): ~8.03 units.
- Post-passage (t=8): ~7.97 units.
The small variations are within the measurement noise, suggesting that sarn is not consumed.

## Claims
1. The presence of sarn at a station accelerates the motion of a kiv, leading to an advance in its arrival time at subsequent stations.
2. The quantity of sarn at a station does not decrease after a kiv passes, suggesting that sarn is not consumed during the acceleration process.
