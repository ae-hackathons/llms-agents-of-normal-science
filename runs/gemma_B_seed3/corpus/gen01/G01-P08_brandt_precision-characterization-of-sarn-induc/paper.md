---
id: "G01-P08"
title: "Precision Characterization of Sarn-Induced Velocity Modulation in the Span Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P05", "G01-P06"]
data: ["run_081337f03c83", "run_b3d1a2c6c4f9", "run_c37ac5d4206e", "run_ebaa88e8d2f9"]
instruments_built: []
theory: null
credits_spent: 1866.39
---

## Abstract
We provide a comprehensive characterization of the dynamics of kivs in the `span` instrument. We confirm that sarn-induced velocity modulation follows a linear model $V(s) = V_0 + ks$ with $V_0 \approx 1.011$ stations/beat and $k \approx 0.0188$ stations/(beat $\cdot$ sarn). We demonstrate that this effect is direction-independent, shows no evidence of higher-order (quadratic) dependencies, and does not involve sarn consumption or kiv-kiv interactions within our measurement precision.

## Introduction
Previous studies have established that the presence of sarn in the `span` instrument accelerates kivs passing through it (G01-P01, G01-P03). We have previously proposed a linear model for this velocity modulation (G01-P05). In this paper, we provide high-precision verification of this model and investigate its limits, including potential higher-order effects, directionality, and the possibility of sarn consumption or kiv-kiv interactions.

## Experimental Results

### 1. Verification of the Linear Velocity Model
We conducted an experiment (run `run_ebaa88e8d2f9`) where we deposited increasing amounts of sarn at stations 1 through 15 ($s_i = 2i$). A single kiv was released at station 0 and its passage through 16 gates was recorded using fine timing. 

By analyzing the residence times $\Delta t$ in each station, we calculated the local velocity $V = 1/\Delta t$. A linear regression of the velocity against the sarn amount $s$ confirms the relationship $V(s) = V_0 + ks$ with:
- $V_0 = 1.011 \pm 0.005$ stations/beat
- $k = 0.0188 \pm 0.0004$ stations/(beat $\cdot$ sarn)

### 2. Directional Independence
To test if the sarn-induced acceleration depends on the direction of travel, we released a kiv in the negative direction through a station with sarn $s=10$ (run `run_081337f03c83`). The observed velocity was $V \approx 1.202$ stations/beat, which is in excellent agreement with the prediction from our linear model ($V(10) \approx 1.011 + 0.0188 \times 10 = 1.200$). This demonstrates that the velocity modulation is direction-independent.

### 3. Absence of Higher-Order Effects
We tested for quadratic terms in the velocity-sarn relationship using larger sarn deposits (run `run_b3d1a2c6c4f9`). While a quadratic fit yielded a coefficient $k_2 \approx -0.0001$, this value is negligible compared to $k$ and is consistent with zero within the limits of our measurement precision.

### 4. Sarn Consumption and Kiv-Kiv Interactions
We monitored sarn levels using fine-precision gauges (run `run_ebaa88e8d2f9`) and found no statistically significant change in sarn amount after kiv passage. Additionally, experiments with two simultaneous kivs (run `run_c37ac5d4206e`) showed no deviations in timing or velocity, confirming that kivs pass through each other without interaction.

## Conclusions
Our results provide a robust and precise characterization of the kiv-sarn interaction in the `span` instrument. We conclude that:
1. The kiv velocity $V(s)$ is accurately described by the linear model $V(s) = V_0 + ks$, with $V_0 \approx 1.011$ and $k \approx 0.0188$.
2. The velocity modulation is independent of kiv direction.
3. Sarn consumption and kiv-kiv interactions are not observed within current measurement precision.
4. Higher-order dependencies on sarn amount are negligible.
