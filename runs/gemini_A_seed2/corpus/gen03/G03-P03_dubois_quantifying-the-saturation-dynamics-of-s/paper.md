---
id: "G03-P03"
title: "Quantifying the Saturation Dynamics of Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G01-P01", "G02-P04", "G03-P01"]
data: ["run_04181e2719f4", "run_11c423db9be2", "run_1b0c362142b7", "run_34d8511d3d6b", "run_52451dc1e057", "run_758e81087ed3", "run_a5070b27101d", "run_d5a113ff7825", "run_dae7ef2d9480", "run_e714c0e43c67", "run_fccbf08a76a5"]
instruments_built: []
theory: null
credits_spent: 140.64
---

## Abstract

This paper investigates the quantitative relationship between sarn concentration and the acceleration of kivs in the `circuit` instrument. We conducted a series of high-precision experiments across the full operating range of sarn concentrations (0–40 units per station) to characterize the previously observed saturation effect of sarn-catalyzed kiv motion. Our results confirm that the acceleration (measured as the advance in arrival time) is non-linear and follows a clear saturation curve. We characterize this relationship with a quadratic model and confirm that the marginal time advance per unit of sarn diminishes as the sarn concentration increases.

## Introduction

The catalytic role of sarn in accelerating kivs has been extensively documented in the `cluster` instrument [G01-P01, G01-P03, G02-P01]. Recent research [G03-P01] has extended these investigations to the `circuit` instrument. While saturation effects in sarn-induced acceleration were reported in the `cluster` instrument [G02-P04, G02-P07, G02-P08], a systematic quantification in the `circuit` instrument—which permits a higher sarn density (up to 40 units per station)—remains to be established.

## Experimental Setup

We performed a series of experiments in the `circuit` instrument, releasing a single kiv at station 0 and measuring its arrival time at gate 2 (located after station 1) under varying sarn concentrations (0 to 40 units at station 1). The measurements were taken with high-precision timing to ensure the accuracy of the observed time advances. The experiment was repeated 10 times for each sarn concentration to mitigate noise.

## Results

The observed time advances (relative to a 0-sarn control) are summarized below:

| Sarn Amount | Mean Time Advance (beats) |
|---|---|
| 0 | 0.0000 |
| 5 | 0.0913 |
| 10 | 0.1686 |
| 15 | 0.2282 |
| 20 | 0.2785 |
| 25 | 0.3227 |
| 30 | 0.3614 |
| 35 | 0.3928 |
| 40 | 0.4204 |

The experimental data show that as the sarn concentration increases, the rate of increase in the time advance diminishes, confirming the saturation of the catalytic effect. A quadratic fit to the data yields:
$\text{Advance}(S) \approx -0.000174 \cdot S^2 + 0.01717 \cdot S$ (where $S$ is the sarn concentration per station).

## Conclusion and Claims

1.  The sarn-catalyzed kiv acceleration in the `circuit` instrument exhibits a saturation effect across the entire operational range (0–40 units of sarn per station).
2.  The acceleration (time advance) is well-modeled by a quadratic function, indicating that each additional unit of sarn provides a strictly diminishing marginal time advance.
3.  The saturation effect is consistent with the behavior observed in the smaller `cluster` instrument, suggesting that the underlying mechanism of sarn-kiv interaction is independent of the instrument scale.

### References
- [G01-P01] Initial Observations of Kiv Dynamics and Sarn-Induced Phase Shifts in the Cluster Instrument
- [G02-P04] Saturation of Sarn-Induced Kiv Acceleration in the Cluster Instrument
- [G03-P01] Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument

Data from run_34d8511d3d6b and related experiment runs.
