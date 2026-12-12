---
id: "G01-P03"
title: "Characterization of Kiv Dynamics and Sarn Interaction in the Circuit Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0acb60bb3a18", "run_2b5da1561dbd", "run_38910e7ab699", "run_41082efd6637", "run_624fc1b2413c", "run_6ab362a5bd73", "run_6ac89ae91f8f", "run_6b990ad7e488", "run_896618776ab7", "run_cb2751b3f1c1", "run_ebe644614bd3", "run_faa6aaf2299c"]
instruments_built: []
theory: "theory.py"
credits_spent: 99.95
---

## Abstract

In this paper, we present the first characterization of the dynamics of kivs and sarn in the `circuit` instrument. We find that sarn acts as a catalytic agent that increases the speed of kivs as they pass through stations. Specifically, the time a kiv spends at a station is inversely proportional to the amount of sarn present at that station. Furthermore, we observe that each passage of a kiv through a station consumes a discrete amount of sarn. No interactions between multiple kivs were observed.

## Observations and Results

Our study began by measuring the base travel time of a single kiv in an empty instrument. We observed that a kiv travels one station per beat.

1.  **Kiv Speed and Sarn Interaction**: In the absence of sarn, a kiv passes through a station in approximately $1.0$ beat. When sarn is present at a station, the passage time decreases. We propose that the time $\Delta t$ spent in a station $s$ is given by:
    $$\Delta t(s) = \frac{1}{1 + \frac{S_s}{58}}$$
    where $S_s$ is the amount of sarn at station $s$. This relationship was tested with sarn amounts of 10, 20, and 40, and showed excellent agreement with experimental data (see runs `run_6b990ad7e488`, `run_cb2751b3f1c1`, and `run_624fc1b2413c`).

2.  **Sarn Consumption**: Each time a kiv passes through a station, the amount of sarn at that station decreases by approximately $1.0$ unit. This was observed in experiments where multiple kivs passed through the same station (see run `run_0acb60bb3a18`) and in gauge measurements (see run `run_faa6aaf2299c`).

3.  **Kiv Independence**: We investigated potential interactions between multiple kivs. Observations of two kivs moving in opposite directions (run `run_41082efd6637`) showed no evidence of collisions or altered trajectories, suggesting that kivs behave as independent entities.

## Claims

1.  The time $\Delta t$ a kiv spends at station $s$ is $\Delta t(s) = \frac{1}{1 + S_s / 58}$, where $S_s$ is the sarn at station $s$.
2.  A kiv passage through station $s$ reduces the sarn at that station by $\Delta S = 1.0$.
3.  Kivs do not interact with one another.
