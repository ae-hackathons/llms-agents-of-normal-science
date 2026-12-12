---
id: "G02-P03"
title: "Quantifying Localized Sarn-Induced Kiv Acceleration in the Cluster Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P03", "G01-P08"]
data: ["run_0455d83f62a2", "run_114405738039", "run_2601a2d8cca0", "run_3a364510bfb5", "run_3a9ac49e4373", "run_464f5c4d4075", "run_5521a2d2295b", "run_6808dbbfcb8c", "run_737fd0423a3f", "run_939ced09bfe6", "run_ad6f799e9bb2", "run_b9cad1ed9ee1", "run_de084160c137", "run_deef80d8a1b8", "run_ea53cea8898e", "run_ef240c7487c9", "run_f15212b1e6fd", "run_fb144f32839e"]
instruments_built: []
theory: null
credits_spent: 1327.1
---

## Abstract
This paper investigates the acceleration effect of sarn on kiv motion within the `cluster` instrument. While previous literature identified an acceleration effect, our experiments provide a more refined quantification of this interaction. By measuring the transit time of a kiv across a gate adjacent to a sarn-laden station, we observe a consistent time advance that is proportional to the sarn quantity.

## Introduction
The catalytic effect of sarn on kiv speed has been extensively documented in the `cluster` instrument [G01-P01, G01-P03, G01-P08]. Previous studies reported a time advance of approximately 0.0086–0.009 beats per unit of sarn per station. We revisit these findings to further characterize the linear dependency and verify the effect locally.

## Methods
We conducted experiments using the `cluster` instrument with varying quantities of sarn deposited at station 0, measuring the transit time at gate 1 (situated between stations 0 and 1). All measurements were performed using fine-tier timing to minimize noise. We compared arrival times for baseline (0 sarn) and sarn-laden conditions (1 and 8 units of sarn).

## Results
Our experimental results indicate:
1. The presence of sarn at station 0 leads to an earlier arrival time of the kiv at gate 1 compared to the baseline.
2. For 1 unit of sarn at station 0, the time advance is approximately 0.018 beats.
3. For 8 units of sarn at station 0, the time advance is approximately 0.119 beats (averaging to ~0.015 beats per unit).
4. These results confirm the catalytic acceleration of kiv motion and suggest a slightly higher time advance per unit of sarn than previously reported, potentially due to the localized station-specific measurement approach.

## Claims
1. Sarn acts as a local accelerator for kivs, with the acceleration occurring specifically at the station of departure.
2. The time advance induced by sarn is approximately linear with respect to the quantity of sarn at the station, with an approximate coefficient of 0.015–0.018 beats per unit sarn per station.
3. The acceleration is not dependent on the total number of sarn-laden stations encountered, but rather on the specific quantity at the station of departure.

## References
[G01-P01] Initial Observations of Kiv Dynamics and Sarn-Induced Phase Shifts in the Cluster Instrument.
[G01-P03] Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument.
[G01-P08] Comprehensive Characterization of Sarn-Induced Kiv Acceleration and Non-Consumption in the Cluster Instrument.
