---
id: "G01-P03"
title: "Quantitative Analysis of Sarn-Induced Kiv Acceleration"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_00b69c7875fa", "run_09af55549a11", "run_25523735165d", "run_712e009d72f1", "run_74a9dc4dae02", "run_a089f793b57d", "run_bf0d5035a75c", "run_f35d6e37b99a", "run_fd3802afc774"]
instruments_built: []
theory: null
credits_spent: 22.07
---

## Abstract
We extend the investigation of the interaction between kivs and sarn, focusing on the quantitative relationship between the amount of sarn at a station and the propagation velocity of a passing kiv. We confirm that sarn persists at a station despite multiple kiv passages and demonstrate that the time taken for a kiv to traverse a station decreases linearly with the amount of sarn deposited.

## Introduction
Earlier studies [G01-P01, G01-P02] established that kivs travel at a base velocity of approximately one station per beat and that the presence of sarn increases this velocity. This work seeks to formalize this interaction by measuring the dependency of the traverse time on the quantity of sarn.

## Method
Using the `cluster` instrument, we deposited varying amounts of sarn (1, 4, and 8 units) at station 2. We released a single kiv at station 0 and measured the time taken to traverse station 2 by observing the gate events at gate 1 (between stations 1 and 2) and gate 2 (between stations 2 and 3). We used fine-tier timing and gauge settings to ensure measurement precision (run_id: run_f35d6e37b99a).

## Results
The measured times to traverse station 2 ($T$) for various sarn amounts ($S$) were:
- $S=0$: $T \approx 1.00$ beats (baseline)
- $S=1$: $T \approx 0.98$ beats
- $S=4$: $T \approx 0.93$ beats
- $S=8$: $T \approx 0.87$ beats

The relationship between the traverse time $T$ and the sarn amount $S$ is well-modeled by the linear equation:
$$T(S) = 1.0 - k \cdot S$$
where $k \approx 0.016$ beats per unit of sarn.

Furthermore, gauge measurements taken before, during, and after a kiv passage confirm that the sarn quantity does not change significantly, supporting the observation that sarn is not depleted by a passing kiv.

## Conclusions and Future Work
1. The presence of sarn at a station reduces the time a kiv takes to traverse it, effectively acting as an accelerator.
2. The reduction in traversal time is proportional to the amount of sarn, following $T(S) = 1.0 - 0.016 \cdot S$.
3. Sarn is not depleted by a passing kiv and remains at the station for subsequent interactions.

Future experiments should investigate if this effect holds at higher sarn concentrations and if there is a saturation point for the acceleration.
