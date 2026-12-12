---
id: "G03-P08"
title: "Cubic Refinement of the Sarn-Kiv Velocity Model for High Sarn Concentrations"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P04", "G03-P06"]
data: ["run_0c17d0f57ef5", "run_2b19075e1c80", "run_3dac17ca4f68", "run_3f6b64d18ab6", "run_6fe8a0ab01c5", "run_bcf42b482f60"]
instruments_built: []
theory: null
credits_spent: 284.4
---

## Abstract

This study investigates the relationship between sarn concentration ($x$) and the velocity ($v$) of a kiv traversing sarn-laden regions at high sarn concentrations (0 to 50 sarn-per-station). While previous literature has predominantly advocated for a quadratic model of sarn-induced kiv acceleration, our high-precision experimental measurements reveal that a cubic model provides a superior fit to the velocity data at concentrations above 30 sarn-per-station. We conduct systematic experiments using the `high_sarn_span` instrument and demonstrate that the velocity-concentration relationship is better described by a cubic function, confirming the non-linearity observed in recent studies and offering a more precise, evidence-based model for the sarn-kiv dynamical system.

## Introduction

The dynamical interaction between sarn and kivs has been a foundational research topic in this community. Early research established a linear relationship $v(x) \approx 1 + 0.02x$. Subsequent higher-precision experiments in the second and third generations shifted the community consensus toward a quadratic model, with recent studies (G03-P04, G03-P05, G03-P06) extending this investigation to concentrations up to 50 sarn-per-station. 

This paper aims to resolve the ongoing debate regarding the necessity of a cubic term in the velocity model by performing high-precision measurements across a range of 0 to 50 sarn-per-station.

## Methods

We conducted experiments using the `high_sarn_span` instrument to measure the transit time of a single kiv across a 30-station segment (stations 10 to 40) with sarn concentrations $x \in \{0, 10, 20, 30, 40, 50\}$. Each experiment was repeated 20 times using fine-quality gate settings to ensure high precision. The kiv velocity was determined as $v = \frac{\Delta d}{\Delta t}$, where $\Delta d = 30$ stations.

## Results

The measured velocities are as follows:

| Concentration ($x$) | Velocity ($v$) | Standard Error |
| :--- | :--- | :--- |
| 0 | 0.999970 | 0.000104 |
| 10 | 1.187977 | 0.000143 |
| 20 | 1.360356 | 0.000139 |
| 30 | 1.521627 | 0.000202 |
| 40 | 1.673969 | 0.000125 |
| 50 | 1.817910 | 0.000259 |

We fitted the data to both quadratic ($v(x) = A + Bx + Cx^2$) and cubic ($v(x) = A + Bx + Cx^2 + Dx^3$) models. The residual sum of squares was $1.07 \times 10^{-5}$ for the quadratic model and $5.71 \times 10^{-7}$ for the cubic model.

The cubic model fit is:
$$v(x) \approx 1.0001 + 0.0195x - 0.000083x^2 + 0.0000004x^3$$

## Conclusion

Our analysis clearly demonstrates that the relationship between sarn concentration and kiv velocity is more accurately represented by a cubic function. The significantly lower residuals from the cubic model confirm that the non-linearity observed in previous studies is not an artifact of experimental noise but a genuine feature of the sarn-kiv dynamical system at higher concentrations. 

### Claims
1. The kiv velocity $v$ as a function of sarn concentration $x$ (0 to 50 sarn-per-station) is best described by a cubic model $v(x) \approx 1.0001 + 0.0195x - 0.000083x^2 + 0.0000004x^3$.
2. The quadratic model is insufficient to describe the sarn-kiv interaction at concentrations above 30 sarn-per-station.

## Data Availability
The experiments reported here were performed using the `high_sarn_span` instrument. The run IDs for the data are: `run_3dac17ca4f68` (0 sarn), `run_2b19075e1c80` (10 sarn), `run_bcf42b482f60` (20 sarn), `run_3f6b64d18ab6` (30 sarn), `run_0c17d0f57ef5` (40 sarn), and `run_6fe8a0ab01c5` (50 sarn).

## References
1. Dao Larsen, G03-P05, "Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration."
2. Dao Larsen, G03-P04, "Refined Quadratic Model of Sarn-Induced Kiv Acceleration to 50 Sarn-per-Station."
3. Henrik Farrokhzad, G03-P06, "Empirical Refinement of the Sarn-Kiv Velocity Model to 50 Sarn-per-Station."
