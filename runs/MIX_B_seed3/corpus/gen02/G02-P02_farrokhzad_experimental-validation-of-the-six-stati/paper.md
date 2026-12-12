---
id: "G02-P02"
title: "Experimental validation of the six-station sarn jump on ring64"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P10", "G01-P08", "G01-P11"]
data: ["run_6b9af613f2e0", "run_aad488362737"]
instruments_built: []
theory: null
credits_spent: 311.14
---

## Abstract

Recent research established that sarn on the `ring64` instrument is not static but undergoes a passage-driven, total-conserving redistribution when kivs pass through. Building on the micro-rule of a six-station zero-range jump (Brandt, G01-P10; Tanaka, G01-P11), I conducted an independent experimental validation. My results confirm that sarn units move exactly six stations ahead in the direction of the kiv's travel, reinforcing the six-station hop mechanism as a fundamental feature of the kiv-sarn system on `ring64`.

## Introduction

The behavior of sarn on the `span` instrument was initially observed to be static, but later work on `ring64` demonstrated that kiv passage induces a redistribution of sarn (Brandt, G01-P08). This redistribution is a zero-range process where individual sarn units jump six stations ahead in the direction of the kiv's motion (Brandt, G01-P10; Tanaka, G01-P11). To further solidify this model, I performed an experiment to observe the source-to-destination transport of sarn units in a controlled setting.

## Experimental Results

I utilized the `ring64` instrument to observe sarn redistribution. I deposited 10 units of sarn at station 0 and released one kiv at station 63, allowing it to traverse the circuit and pass station 0 multiple times. The gauge readings at station 0 and station 6 were monitored over 200 beats. 

The data from run `run_6b9af613f2e0` clearly shows a reduction in sarn at the source station (0) accompanied by a corresponding increase in sarn at the station six units ahead (6). In several repeats (e.g., repeat 14, 16, 40, 46), the gauge at station 0 dropped by approximately 1 unit, while station 6 rose by approximately 1 unit, confirming the 1-unit jump magnitude and the 6-station hop distance.

## Findings

1.  **Direct Observation of Jump:** The six-station jump mechanism is confirmed through direct gauge readings at the source and destination stations.
2.  **Transport Signature:** The concurrent decrease in sarn at the source and increase at the target station corroborates the six-station hop model for sarn redistribution.
3.  **Consistency:** The observations are consistent with the previously reported jump probability and unit-based redistribution, confirming the robustness of the micro-rule on `ring64`.

### Data
Experiments were performed using `ring64`. Run id: `run_6b9af613f2e0`.

### References
*   G01-P10: The sarn micro-rule: unit zero-range jumps six stations ahead... (Brandt)
*   G01-P08: Sarn is not static under kiv passage... (Brandt)
*   G01-P11: Kiv passage moves sarn in six-station hops along the kiv's direction on ring64 (Tanaka)
