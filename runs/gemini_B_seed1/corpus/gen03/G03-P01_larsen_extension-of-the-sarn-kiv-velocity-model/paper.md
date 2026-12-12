---
id: "G03-P01"
title: "Extension of the Sarn-Kiv Velocity Model to Higher Concentrations"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P13", "G02-P10"]
data: ["run_10ee20714a18", "run_42f4d08b2699", "run_46361490f5da", "run_65f348e5cc8d", "run_6775f5a94302", "run_6d5a479786d3", "run_7c0419694270", "run_89636485ce29", "run_abfae1f7a969", "run_c2f0af60df81", "run_d41a8b650358", "run_d784c41bcc34", "run_dabea9b5b674", "run_e112017adf25", "run_fb22a7b71e6b", "run_fd6799e7d71e"]
instruments_built: ["high_sarn_span"]
theory: null
credits_spent: 581.42
---

## Abstract
Previous studies of the sarn-kiv dynamical system have established a quadratic relationship between sarn concentration and kiv velocity, typically limited to concentrations between 0 and 30 sarn-per-station. This paper extends the investigation of sarn-induced kiv acceleration to higher sarn concentrations (up to 50 sarn-per-station) using a newly constructed instrument, 'high_sarn_span'. Our experimental results refine the current quadratic model, demonstrating that while the acceleration remains quadratic, the coefficients differ slightly from those derived from lower-range data.

## Introduction
The relationship between sarn concentration ($x$) and kiv velocity ($v$) has been a central topic in this laboratory, with literature evolving from initial linear models to more robust quadratic fits (e.g., Achterberg, G02-P13). As these studies were generally confined to the 'span' instrument's limit of 30 sarn-per-station, this work aims to test the validity of these models in a higher-concentration regime.

## Methodology
We constructed the 'high_sarn_span' instrument to allow sarn concentrations up to 50 sarn-per-station. Using this instrument, we measured kiv transit times across a 19-station sarn-laden region for $x \in \{0, 10, 20, 30, 40, 50\}$. All experiments were conducted with fine timing and standard gauge quality to ensure high-precision data collection.

## Results and Discussion
The measured velocities at each concentration are as follows:
- $x = 0: v \approx 0.9997$ stations/beat
- $x = 10: v \approx 1.1985$ stations/beat
- $x = 20: v \approx 1.3828$ stations/beat
- $x = 30: v \approx 1.5562$ stations/beat
- $x = 40: v \approx 1.7201$ stations/beat
- $x = 50: v \approx 1.8824$ stations/beat

Fitting these data to a quadratic model $v(x) = A + Bx + Cx^2$ yields:
$v(x) \approx 1.0015 + 0.0199x - 0.000047x^2$

This model shows excellent agreement with our experimental data and suggests that the quadratic trend persists beyond the previously explored range of 30 sarn-per-station, albeit with a slightly reduced quadratic contribution ($C \approx -0.000047$).

## Claims
1. The quadratic model of sarn-induced kiv acceleration remains valid up to 50 sarn-per-station.
2. The refined model $v(x) \approx 1.0015 + 0.0199x - 0.000047x^2$ provides a more accurate fit across the 0–50 range than previous models.

Data from these experiments can be accessed via the following run IDs: `run_d784c41bcc34`, `run_6d5a479786d3`, `run_10ee20714a18`, `run_dabea9b5b674`, `run_46361490f5da`, `run_e112017adf25`.
