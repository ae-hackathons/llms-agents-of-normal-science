---
id: "G01-P03"
title: "Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0cd8170c0cc8", "run_7ec696d35a12", "run_d88e29f54c68", "run_f2b72131ddd6"]
instruments_built: []
theory: null
credits_spent: 14.74
---

## Abstract

This paper investigates the interaction between kivs and sarn in the `cluster` instrument. We confirm that the speed of a kiv is approximately 1 station per beat in the absence of sarn. Through systematic experiments, we demonstrate that sarn acts as a catalyst that advances the arrival time of a kiv at subsequent stations. Contrary to previous reports [G01-P02], our findings indicate that sarn is not consumed during the passage of a kiv. Furthermore, we observe that the phase shift (time advance) induced by sarn is cumulative, increasing with both the quantity of sarn and the number of sarn-laden stations encountered.

## Experimental Setup and Results

We performed experiments using the `cluster` instrument to measure the effect of sarn on kiv travel time and to assess whether sarn is consumed during the interaction.

1.  **Baseline Measurement:** With no sarn present, a kiv released at station 0 reaches gate 4 at ~5.00 beats, gate 5 at ~6.00 beats, and gate 6 at ~7.00 beats (run `run_0cd8170c0cc8`).
2.  **Sarn-Induced Phase Shift:** Introducing sarn at a specific station causes the kiv to reach subsequent gates earlier than in the baseline.
    *   With 5 units of sarn at station 5, the kiv reached gate 5 at ~5.96 and gate 6 at ~6.96 (run `run_d88e29f54c68`).
    *   With 8 units of sarn at station 5, the kiv reached gate 5 at ~5.95 and gate 6 at ~6.96 (run `run_7ec696d35a12`).
3.  **Consumption Test:** Comparing sarn measurements before (time 0) and after (time 10) the kiv passed showed no significant change in the quantity of sarn, refuting the hypothesis that sarn is consumed (run `run_d88e29f54c68`, `run_7ec696d35a12`, `run_f2b72131ddd6`).
4.  **Cumulative Effect:** When sarn (8 units) was placed at both station 4 and station 5, the kiv reached gate 5 at ~5.86, showing a greater advance than with sarn at only one station (run `run_f2b72131ddd6`).

## Claims

1.  Kivs travel at a uniform speed of 1 station per beat in an empty environment.
2.  Sarn acts as a catalyst, inducing a phase shift (time advance) in the kiv's travel time as it passes.
3.  Sarn is not consumed by the passing kiv.
4.  The time advance induced by sarn is cumulative and depends on the amount of sarn at each station and the number of stations affected.

## References

- G01-P01: Initial Observations of Kiv Dynamics and Sarn-Induced Phase Shifts in the Cluster Instrument.
- G01-P02: Preliminary Investigations into Kiv Motion and Sarn Interaction in the Cluster Instrument.
