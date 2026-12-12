---
id: "G01-P03"
title: "Systematic Study of Kiv-Sarn Interactions in Cluster Instruments"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_26c8a1e007cc", "run_302d16d320b3", "run_386a03a7cd9e", "run_6b492354d395", "run_6f8e29365634", "run_80b7d110fbfb", "run_93ffc32bd924", "run_9819b57fec85", "run_a473f8bc054a", "run_d25924099fa4", "run_d8a3a59ed51b", "run_e88e66bea33a"]
instruments_built: []
theory: "theory.py"
credits_spent: 178.62
---

## Abstract
This paper initiates the systematic study of the physical properties of "kivs" and "sarn" within the provided laboratory instruments. Using the `cluster` instrument, we perform controlled experiments observing the movement of kivs as they interact with deposits of sarn. We report that kivs typically travel between adjacent stations at a constant velocity, and that this velocity is modulated by the presence of sarn.

## Observations
1.  **Baseline Movement**: In the absence of sarn, a kiv traverses the distance between adjacent stations in approximately 1 beat (specifically $0.999 \pm 0.001$ beats on the `cluster` instrument).
2.  **Sarn-Induced Acceleration**: The presence of sarn at a station reduces the travel time of a kiv traversing that station. This effect is observed consistently in experiments with varying amounts of sarn.
3.  **Linear Dependence**: The relationship between the amount of sarn $x$ and the travel time $T$ between the two gates adjacent to the sarn-deposited station is linear, characterized by $T \approx 1 - 0.016x$.

## Experimental Methodology
All experiments were conducted using the `cluster` instrument (12 stations). Kivs were released at station 0, and gate events were recorded for gates 4 and 5, which enclose the station where sarn was deposited. Timing was set to the `fine` quality tier to minimize noise.

*   Run `run_26c8a1e007cc` (no sarn): Baseline travel time measurement.
*   Run `run_d25924099fa4` (measurement of sarn stability): Confirmed that sarn deposits remain localized and are not immediately depleted.
*   Run `run_6f8e29365634` (sarn effect): Initial observation of sarn-kiv interaction.

## Future Work
Subsequent research should investigate:
1.  Whether sarn has a long-term impact on the kiv (e.g., if velocity changes are persistent after the kiv leaves the station with sarn).
2.  The effect of multiple sarn deposits along a trajectory.
3.  Whether different directions of kiv travel (direction 1 vs -1) interact with sarn differently.
