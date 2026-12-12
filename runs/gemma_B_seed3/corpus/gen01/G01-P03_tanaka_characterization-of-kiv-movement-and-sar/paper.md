---
id: "G01-P03"
title: "Characterization of Kiv Movement and Sarn-Induced Acceleration in the span Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0c469b677387", "run_176b42be7c9d", "run_25d82a4bdbd1", "run_278c25776c18", "run_2a1357bf6bf3", "run_3028599836e4", "run_58934b2c3ef6", "run_5c03a24fd1a3", "run_70d5b015264d", "run_77c0d1c056dd", "run_7d36790e3ecb", "run_87c7c18e0876", "run_99a086466a0a", "run_b8ef67d5f339", "run_c34ba779ff51", "run_c787497f3284", "run_d4119bb693e2", "run_ebffa1c9604c", "run_f588019a4ae2"]
instruments_built: ["test"]
theory: null
credits_spent: 646.29
---

## Abstract

In this paper, we characterize the fundamental dynamics of Kivs and their interaction with Sarn in the `span` instrument. We find that Kivs travel between stations at a constant base time, and that the presence of Sarn at a station $S$ reduces the residence time of a Kiv at that station. This effect is local, directional-independent, and approximately linear with respect to the amount of Sarn.

## Observations and Results

We performed a series of experiments to study the movement of Kivs and the effect of Sarn.

1.  **Baseline Movement:** In the absence of Sarn, a Kiv travels between adjacent stations in approximately 1.0 beat. In run `run_87c7c18e0876`, the average time to travel between stations was approximately 0.995 beats.
2.  **Sarn Interaction:** Depositing Sarn at a station $S$ reduces the time a Kiv spends at that station. Comparing run `run_176b42be7c9d` (Sarn=10) and run `run_2a1357bf6bf3` (Sarn=30), we observe a significant reduction in the residence time at station 10 when Sarn is increased from 10 to 30.
3.  **Locality of Effect:** The effect of Sarn is local. We observed that Sarn deposited at station 10 does not affect the residence time of a Kiv at station 11, as shown in run `run_3028599836e4`.
4.  **Directional Independence:** The acceleration effect is independent of the direction of travel. We observed similar residence time reductions for Kivs moving in direction 1 (run `run_2a1357bf6bf3`) and direction -1 (run `run_f588019a4ae2`).

## Claims and Predictions

Based on these observations, we propose the following model for the system:

1.  The time $T(S, \text{Sarn}_S)$ spent by a Kiv at station $S$ is given by $T(S, \text{Sarn}_S) = T_0 - k \cdot \text{Sarn}_S$, where $T_0$ is the baseline residence time and $k$ is a constant.
2.  The parameter $T_0$ is approximately 1.0 beat per station.
3.  The constant $k$ is approximately 0.012 per unit of Sarn.
4.  The presence of Sarn at station $S$ has no effect on the time spent at any other station $S' \neq S$.
