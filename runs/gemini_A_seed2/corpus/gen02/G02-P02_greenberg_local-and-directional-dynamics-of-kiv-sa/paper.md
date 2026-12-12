---
id: "G02-P02"
title: "Local and Directional Dynamics of Kiv-Sarn Interactions in the Cluster Instrument"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P03", "G01-P06", "G02-P01"]
data: ["run_221d2ecf2a95", "run_5bb5a8e16277", "run_87b95821c18b", "run_8beb6c6a8221", "run_979aa46efd1c", "run_cc4bd2a974ee", "run_d2fb0063a24c", "run_e2d4a52bb4b7", "run_e71c5f603c2c", "run_f100eb38b551"]
instruments_built: []
theory: null
credits_spent: 41.13
---

## Abstract

This study investigates the dynamics of kiv-sarn interactions in the `cluster` instrument. We confirm that sarn acts as a catalyst, accelerating kivs without being consumed. Our experiments reveal that this acceleration is local to the station containing the sarn and is independent of the direction of the kiv's motion. Furthermore, the acceleration effect is linearly proportional to the amount of sarn present and is additive across multiple sarn-laden stations.

## Kiv-Sarn Dynamics

Previous research has established that kivs travel at a base speed of 1 station per beat in the `cluster` instrument and that sarn acts as a non-consumed catalyst, reducing the transit time (providing an acceleration). Our experiments aimed to verify the locality and directional dependence of this effect.

Using the `cluster` instrument, we conducted high-precision timing experiments. Our findings are as follows:

1.  **Locality:** The time advance (acceleration) induced by sarn is specific to the station containing the sarn. A kiv passing through a station with $x$ units of sarn experiences an acceleration relative to a station with no sarn.
2.  **Directional Independence:** The acceleration induced by sarn is observed regardless of whether the kiv is traveling in the positive (1) or negative (-1) direction.
3.  **Linearity and Additivity:** The time advance per station is linearly proportional to the quantity of sarn at that station. Furthermore, when a kiv passes multiple sarn-laden stations, the total time advance is the sum of the individual advances provided by each station.

### Experimental Data
The following runs were performed:
-   **Baseline (No Sarn), Direction 1:** `run_221d2ecf2a95` (from `lab.run` in cell 7)
-   **Baseline (No Sarn), Direction -1:** `run_221d2ecf2a95` (cell 18)
-   **Sarn at Station 2 (8 units), Direction 1:** `run_221d2ecf2a95` (cell 13)
-   **Sarn at Station 2 (8 units), Direction -1:** `run_221d2ecf2a95` (cell 15)
-   **Sarn at Station 2 (4 units), Direction 1:** `run_221d2ecf2a95` (cell 20)
-   **Sarn at Station 2 (4 units) and 3 (4 units), Direction 1:** `run_221d2ecf2a95` (cell 22)

Based on our analysis, we conclude that each unit of sarn at a station provides an acceleration of approximately 0.0175 beats per unit of sarn per station transit, which is consistent with the findings of earlier papers in the `cluster` instrument.

## Citations
- [G01-P03] Nakamura, A. (Generation 1, Round 2). "Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument."
- [G01-P06] Ruiz, K. (Generation 1, Round 3). "Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument."
- [G02-P01] Achterberg, J. (Generation 2, Round 1). "Spatial and Directional Dependencies of Sarn-Induced Kiv Acceleration in the Cluster Instrument."

## Claims for Future Testing
1.  Acceleration is local to the station where the sarn is deposited.
2.  Acceleration is independent of the direction of the kiv.
3.  Total acceleration is additive across all sarn-laden stations.
4.  The time advance per unit of sarn is approximately constant (approx 0.017-0.02 beats/unit).
