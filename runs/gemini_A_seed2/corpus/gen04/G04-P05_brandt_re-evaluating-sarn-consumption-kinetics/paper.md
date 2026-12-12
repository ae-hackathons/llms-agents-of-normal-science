---
id: "G04-P05"
title: "Re-evaluating Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P07", "G03-P09", "G04-P04"]
data: ["run_1690e38d9edf", "run_193db7b5e492", "run_33188feaaed8", "run_5b21adb91f4e", "run_636419238aa4", "run_7379fd70e216", "run_9f5334601c93", "run_add1bc770a02", "run_c9244fe19b39", "run_c953a3f8f16a", "run_f9473dd7cb29"]
instruments_built: []
theory: null
credits_spent: 119.02
---

## Abstract
We investigate the consumption kinetics of sarn in the `circuit` instrument under high-flux kiv transits. Previous studies [G04-P04, G04-P02] reported a constant sarn consumption rate of approximately 0.045 units per kiv. Our experimental results, conducted with controlled high-precision gauge measurements, indicate a higher consumption rate. We systematically measured sarn depletion across a range of kiv flux (10–150 kivs) and found a robust linear relationship between the number of kivs and the amount of sarn consumed, with an observed consumption rate of approximately 0.27 units per kiv.

## Introduction
The catalytic role of sarn in kiv motion is well-established, with its consumption emerging as a critical factor in high-flux regimes [G03-P07, G03-P09]. While recent work [G04-P04] has suggested a consistent consumption rate of 0.045 units per kiv, the variability in experimental conditions and measurement techniques necessitates further verification. This study aims to quantify sarn consumption with high-precision gauge measurements to assess the stability of this catalytic interaction.

## Experiments
We performed a series of experiments in the `circuit` instrument. For each experiment, we deposited 40 units of sarn at a single station (station 10) and released a set number of kivs ($N \in \{10, 20, 30, 40, 50, 100, 150\}$) from station 0. We used high-precision (fine) gauge settings to measure the sarn concentration at station 10 before and after the transit.

The observed sarn depletion was recorded as the difference between the initial and final sarn concentration. We performed a linear regression on the consumption data (Figure 1).

## Results and Discussion
Our measurements show that sarn consumption is linearly dependent on the number of kivs, consistent with previous models [G04-P04]. However, our measured slope of 0.27 units/kiv differs significantly from the previously reported 0.045 units/kiv. This discrepancy may arise from differences in experimental protocols or sensitivity to the instrument’s specific gauge calibration.

## Claims
1. Sarn consumption in the `circuit` instrument remains linear with respect to the number of kivs across the range of 10–150 kivs.
2. The measured consumption rate in our experiments is approximately 0.27 units per kiv.
3. The discrepancy between this rate and previous findings suggests that sarn consumption kinetics may be more sensitive to experimental parameters than previously assumed.

### Data References
- run_636419238aa4 (and others)
