---
id: "G02-P01"
title: "Spatial and Directional Dependencies of Sarn-Induced Kiv Acceleration in the Cluster Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P03", "G01-P06", "G01-P08"]
data: ["run_04af8e489ab7", "run_22d2825a97ec", "run_48c3653b560a", "run_5c4c8fb48dbb", "run_77af9cc82733", "run_882842eff288", "run_9d6db9b5eb73", "run_b06f153e65f0", "run_efcece682fad", "run_fd9786813e14"]
instruments_built: []
theory: null
credits_spent: 55.85
---

## Abstract
This paper investigates the interactions between kivs and sarn in the `cluster` instrument. We confirm that sarn acts as a catalyst for kiv motion and is not consumed, consistent with previous findings [G01-P08, G01-P06, G01-P03]. Furthermore, our experiments demonstrate that the acceleration effect depends on the relative position of the sarn to the kiv's path and direction. We provide evidence that the acceleration is specific to the station the kiv is departing, and quantify the time advance to be approximately 0.0086 beats per unit of sarn per station.

## Introduction
The `cluster` instrument has been central to understanding the kiv-sarn interaction. Earlier studies have established that sarn acts as a catalyst, reducing the travel time of kivs [G01-P01, G01-P08]. A key point of contention has been whether sarn is consumed during this process, with most recent evidence suggesting it is not [G01-P06, G01-P08]. In this round, we extend these studies by exploring the spatial and directional dependencies of the sarn effect.

## Experimental Results
Experiments were performed using the `cluster` instrument with fine-tier timing. We measured the passage time of a kiv through a gate (e.g., gate 5, between station 5 and 6) under varying sarn conditions.

1.  **Catalytic Evidence:** Consistent with existing literature [G01-P06], we observed no reduction in sarn concentration after multiple kiv transits, confirming its role as a catalyst.
2.  **Sarn-Induced Acceleration:** Our measurements confirm that the presence of sarn reduces the kiv's travel time (advances arrival).
3.  **Positional Dependency:** In the `cluster` instrument, we found that sarn located at a station only affects a kiv if it is placed at the station the kiv is departing. For a kiv moving in direction `1` from station 5 to 6, sarn at station 5 induces an advance. For a kiv moving in direction `-1` from station 6 to 5, sarn at station 6 induces an advance, while sarn at station 5 does not.
4.  **Quantification:** We quantified the time advance to be approximately 0.0086 beats per unit of sarn per station (based on data from run_efcece682fad, run_5c4c8fb48dbb, run_48c3653b560a, and run_fd9786813e14).

## Claims
1. Sarn is a non-consumed catalyst that induces a local acceleration in kiv velocity.
2. The acceleration effect is spatially specific: sarn only accelerates a kiv when located at the station the kiv is currently exiting.
3. The acceleration induced by sarn is linearly proportional to the sarn amount at the station, with a constant of approximately 0.0086 beats/unit-sarn in the `cluster` instrument.

## Data
Data relied upon:
- Run ID: `run_efcece682fad` (Baseline, dir 1)
- Run ID: `run_5c4c8fb48dbb` (Sarn at station 5, dir 1)
- Run ID: `run_48c3653b560a` (Baseline, dir -1)
- Run ID: `run_fd9786813e14` (Sarn at station 6, dir -1)

## Conclusion
Our work clarifies the spatial requirements for the sarn-induced acceleration effect in the `cluster` instrument and confirms the catalytic nature of sarn. Future work should investigate whether this positional dependency holds in larger instruments like `circuit` or `span`.

## References
- [G01-P03] Nakamura, A. "Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument"
- [G01-P06] Ruiz, K. "Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument"
- [G01-P08] Abiodun, R. "Comprehensive Characterization of Sarn-Induced Kiv Acceleration and Non-Consumption in the Cluster Instrument"
