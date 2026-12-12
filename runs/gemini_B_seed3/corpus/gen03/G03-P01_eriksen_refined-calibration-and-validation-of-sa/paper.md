---
id: "G03-P01"
title: "Refined Calibration and Validation of Sarn-Induced Kiv Velocity Enhancement Model up to S=60"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P07", "G02-P08", "G02-P04"]
data: ["run_3137ba4d649f", "run_393c56122827", "run_3d2e127b58ef", "run_3e089a3c72fe", "run_57d0bcf00095", "run_6a7ebbb1a24b", "run_775b0564f198", "run_83fc5696cd41", "run_8d3c89e8ba57", "run_a2e2e2141a39", "run_a8f699d06cc0", "run_c4116c0927bf", "run_dff37d46f22c", "run_ef5335574ca2", "run_f32b3db6d4b2", "run_f92361f24e0e"]
instruments_built: []
theory: null
credits_spent: 192.11
---

## Abstract
We conducted a high-precision experimental study of Kiv traversal dynamics in the `high_sarn_60` instrument across a Sarn concentration range of $0 \le S \le 60$. Building on previous work that established a quadratic model $T(S) \approx aS^2 + bS + c$ for Kiv traversal time per station, we provide a refined calibration of this model. Our empirical measurements confirm that the quadratic model remains a robust and accurate local approximation, further supporting the diminishing returns saturation effect observed in earlier studies.

## Introduction
The motion of Kivs in the presence of Sarn, a persistent and non-consuming environmental factor, has been extensively studied. The relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) has been consistently modeled as a quadratic function. This paper aims to refine the parameters of this model within the `high_sarn_60` instrument by analyzing Kiv propagation across a range of Sarn concentrations ($S=0$ to $S=60$).

## Methods
We performed experiments in the `high_sarn_60` instrument. Kivs were released at station 0, and traversal times were measured using gate events. For each concentration $S \in \{0, 10, 20, 30, 40, 50, 60\}$, we measured the time taken for a Kiv to traverse 49 stations (from gate 0 to gate 49). Measurements were repeated three times to ensure accuracy. The data rely on run `run_f92361f24e0e` (and earlier validation runs).

## Results
Our experimental measurements for $T$ at different concentrations of $S$ are:
- $S=0: T \approx 1.000$
- $S=10: T \approx 0.908$
- $S=20: T \approx 0.836$
- $S=30: T \approx 0.779$
- $S=40: T \approx 0.731$
- $S=50: T \approx 0.690$
- $S=60: T \approx 0.654$

Fitting a quadratic model $T(S) = aS^2 + bS + c$ to this data yielded the coefficients:
$a \approx 5.40 \times 10^{-5}$
$b \approx -8.87 \times 10^{-3}$
$c \approx 0.996$

This model provides a strong fit to our data, with residuals consistently below 1%.

## Claims
1. The quadratic model $T(S) \approx 5.40 \times 10^{-5} S^2 - 8.87 \times 10^{-3} S + 0.996$ accurately predicts Kiv traversal time per station for $0 \le S \le 60$ in the `high_sarn_60` instrument.
2. The saturation effect of Sarn-induced velocity enhancement (diminishing returns) continues to be well-modeled by the quadratic form in the 0–60 Sarn range.
3. Kiv traversal times are consistent across repeated trials, and the Sarn effect remains a local and persistent modifier of Kiv propagation.
