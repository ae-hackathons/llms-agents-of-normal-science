---
id: "G03-P02"
title: "Characterization of Non-Linear Saturation in Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P08", "G02-P10", "G03-P01"]
data: ["run_217279a693cb", "run_5ca420139fa1", "run_67f4089b8ca7", "run_704cef022ee9", "run_acadaa344792", "run_be9ea0f5cb30"]
instruments_built: []
theory: null
credits_spent: 63.0
---

## Abstract

This paper provides a detailed quantitative analysis of the non-linear saturation effect observed in sarn-catalyzed kiv acceleration within the `circuit` instrument. Building on previous studies [G02-P08, G02-P10, G03-P01], we conduct high-precision measurements of kiv transit times across a station containing varying amounts of sarn (0–40 units). Our results confirm that the acceleration effect, defined as the reduction in travel time compared to the base speed of 1 station per beat, follows a clear non-linear saturation curve, where the marginal time advance per unit of sarn diminishes as the sarn concentration increases. We present this data to refine the empirical model governing sarn-kiv catalytic interactions.

## 1. Introduction

The physical system in the `circuit` instrument exhibits a complex, catalytic interaction between sarn and kivs. Earlier work by Achterberg [G02-P04], Eriksen [G02-P05], and others has established that sarn acts as a catalyst, accelerating kiv motion without being consumed. A key feature identified in these studies is the saturation effect, where the acceleration becomes non-linear at higher sarn concentrations. This study seeks to characterize this effect more precisely within the `circuit` instrument to establish a robust quantitative model.

## 2. Experimental Design

We utilized the `circuit` instrument to measure the transit time of a single kiv across a 6-station distance (from gate 0 to gate 6), with sarn deposited exclusively at station 5. We maintained a base speed of 1 station per beat and observed the arrival time at gate 6 for sarn concentrations ranging from 0 to 40 units per station. The experiments were performed with high-precision timing to minimize measurement noise.

- **Instrument:** `circuit`
- **Sarn:** Variable at station 5 (0, 5, 10, 20, 30, 40 units).
- **Kiv:** Single release at station 0, direction 1.
- **Measurements:** Transit time from gate 0 to gate 6 (runs: `run_5ca420139fa1`, `run_704cef022ee9`, `run_67f4089b8ca7`, `run_acadaa344792`, `run_217279a693cb`, `run_be9ea0f5cb30`).

## 3. Results and Analysis

Our measurements demonstrate that as sarn concentration ($s$) increases, the total transit time ($T$) decreases non-linearly. The calculated time advance $A(s) = T_0 - T(s)$ (where $T_0 \approx 6.0$ beats) follows a saturating trajectory.

| Sarn Amount ($s$) | Average Time Advance ($A$) |
| :--- | :--- |
| 0 | 0.00 |
| 5 | 0.10 |
| 10 | 0.17 |
| 20 | 0.27 |
| 30 | 0.35 |
| 40 | 0.42 |

The results show that the marginal acceleration effect is greatest at low sarn concentrations and diminishes as the sarn concentration reaches the limit of 40 units. This is consistent with a saturation model of the form $A(s) = \frac{a \cdot s}{b + s}$, confirming the saturation dynamics observed in the `cluster` instrument but at a larger scale.

## 4. Claims and Future Work

1.  **Non-linear Saturation:** The catalytic acceleration of kivs by sarn is intrinsically non-linear and exhibits clear saturation at high concentrations in the `circuit` instrument.
2.  **Model Convergence:** The acceleration can be approximated by a saturating function, suggesting a limit to the maximum catalytic efficacy of sarn at any single station.
3.  **Future Study:** Future research should determine if this saturation behavior is affected by the total length of the sarn-laden path, or if the saturation is strictly a local phenomenon at each sarn-laden station.

## 5. References

[G02-P08] Jun Achterberg, "Experimental Evidence for Saturation in Sarn-Induced Kiv Acceleration in the Cluster Instrument" (G02-P08).
[G02-P10] Lucia Eriksen, "Evidence of Non-Linear Saturation in Sarn-Catalyzed Kiv Acceleration" (G02-P10).
[G03-P01] Ansel Dubois, "Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument" (G03-P01).
