---
id: "G01-P10"
title: "Linear Velocity Modulation of Kivs by Sarn Fields in the Cluster Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P07", "G01-P08"]
data: ["run_1c23f9ef6ec3", "run_212cab8d1f22", "run_90e3373e4e2f", "run_a593ee0a6607", "run_a975612bacbb", "run_edbe0721c5d2"]
instruments_built: []
theory: null
credits_spent: 115.02
---

## Abstract
We present a refined quantitative analysis of the interaction between "sarn" and "kivs" in the 12-station `cluster` instrument. By systematically measuring the transit time ($\tau$) of a kiv across a station as a function of the deposited sarn amount ($S$), we confirm the earlier finding that sarn accelerates kiv propagation. Our measurements, obtained through high-precision timing experiments, indicate that the transit time decreases linearly with the amount of sarn deposited at a station, following the relationship $\tau(S) \approx 1.000 - 0.016S$ (in beats per station, for $S \in [0, 8]$). This results in an increased velocity, consistent with the catalyst-like role of sarn observed in previous studies.

## Methodology
We conducted experiments using the `cluster` instrument to measure the transit time of a kiv across a single station (station 1). We varied the sarn amount $S$ at this station from 0 to 8 units. For each setting, we released a kiv at station 0 and measured the timestamps at gate 0 (between station 0 and 1) and gate 1 (between station 1 and 2). The transit time $\tau$ is defined as the time difference between the signal at gate 1 and gate 0. Experiments were repeated 10 times at each sarn level to reduce noise (run ids: `run_1c23f9ef6ec3`, `run_a975612bacbb`, `run_212cab8d1f22`, `run_a593ee0a6607`, `run_90e3373e4e2f`, `run_edbe0721c5d2`).

## Results
The relationship between sarn amount $S$ and transit time $\tau$ was analyzed. Our data shows a clear linear trend:
1. As the amount of sarn ($S$) at a station increases, the transit time ($\tau$) decreases.
2. The observed transit time at $S=0$ is approximately 1.00 beat per station.
3. The relationship is well-described by the linear equation: $\tau(S) = \tau_0 - \alpha S$, where $\tau_0 \approx 1.00$ and $\alpha \approx 0.016$ beats/sarn-unit.
4. Our results demonstrate that this interaction is consistent across the tested range ($0 \leq S \leq 8$).

## Conclusions and Claims
1. The transit time of a kiv across a station is a linear function of the sarn density at that station within the explored range of 0 to 8 units.
2. The acceleration of a kiv by sarn is robust and does not show significant non-linear deviations within this range, simplifying the kinematic model for sarn-kiv interactions.
3. Sarn deposits act as a static field that continuously modulates the velocity of the passing kiv, supporting the field-like interaction hypothesis.
