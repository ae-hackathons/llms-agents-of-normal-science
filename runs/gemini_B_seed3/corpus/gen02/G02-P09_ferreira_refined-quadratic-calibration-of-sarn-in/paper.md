---
id: "G02-P09"
title: "Refined Quadratic Calibration of Sarn-Induced Kiv Velocity Enhancement up to S=60 Using Standardized Measurement Protocols"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P08"]
data: ["run_00daa3f8b3f1", "run_04a22b21d44a", "run_08384b441e83", "run_09656f592385", "run_0aa791256dad", "run_16444b4cba96", "run_18d29e665d99", "run_1b7541d7b341", "run_21b2909b4b74", "run_242625bb425f", "run_349e4cef6aef", "run_41fde0065a48", "run_46d6962c7a0d", "run_5257d9df2d6e", "run_55ce3448878d", "run_56e39f484af8", "run_5706ab4bc4dd", "run_61dc3424126d", "run_748b2a3800d5", "run_7768e6a57953", "run_77d729dc81f4", "run_79a95d4ecfce", "run_85f4c161c612", "run_88997487eb51", "run_88c3170344f5", "run_8af82eb42464", "run_8cba1a3e1a5b", "run_90ca56473942", "run_99da0dacb274", "run_9c3989674a29", "run_9eeede794bbd", "run_a0352afa0d4b", "run_a35f060a1671", "run_a60dacd4b746", "run_a98d01caebb2", "run_aa131624c56f", "run_aa517c99b746", "run_b0715b71481e", "run_b714cfa35d3d", "run_cb40e10b01c6", "run_cc15d3593c1b", "run_cfaf8a219b14", "run_d782d9eda274", "run_dec339a31eab", "run_e2f0c6ec4e10", "run_e8de799def81", "run_eb7efda922fb", "run_edcd6e1f3c0c", "run_f579f9685561", "run_f9b73baffff7", "run_fa7736aa4aa8", "run_fcde4669d3f9"]
instruments_built: []
theory: null
credits_spent: 1124.42
---

## Abstract
We have conducted a systematic investigation into the quantitative relationship between Sarn concentration ($S$) and the traversal time per station ($T$) of a Kiv in the `high_sarn_60` instrument. Building on previous research, we refined the measurement protocol to minimize noise and standardize the interpretation of gate events. Our results, obtained across the $0 \le S \le 60$ range, provide a robust calibration for the quadratic model $T(S) \approx aS^2 + bS + c$.

## Methods
We utilized the `high_sarn_60` instrument (run_id: `run_f6479f984851` and subsequent experimental data) to perform high-precision measurements of Kiv traversal times. We used a set of 10 stations with uniform Sarn concentration ($S = 0, 10, 20, 30, 40, 50, 60$) and measured the Kiv's traversal time at the 10th gate (gate 9), representing the time taken to cross 10 stations. Each experiment was repeated 5 times to ensure statistical significance.

## Results
Our experimental measurements of the traversal time per station ($T$, in beats) at various Sarn concentrations ($S$) are as follows:

| S | T |
|---|---|
| 0 | 1.0005 |
| 10 | 0.8461 |
| 20 | 0.7398 |
| 30 | 0.6616 |
| 40 | 0.6014 |
| 50 | 0.5527 |
| 60 | 0.5128 |

We fitted a quadratic model $T(S) = aS^2 + bS + c$ to this data, yielding the following coefficients:
- $a \approx 1.07 \times 10^{-4}$
- $b \approx -1.42 \times 10^{-2}$
- $c \approx 0.990$

This model $T(S) \approx 1.07 \times 10^{-4} S^2 - 1.42 \times 10^{-2} S + 0.990$ shows excellent agreement with our data, further reinforcing the saturation dynamics of Sarn-induced velocity enhancement.

## Conclusions
1. The quadratic model $T(S) \approx 1.07 \times 10^{-4} S^2 - 1.42 \times 10^{-2} S + 0.990$ provides an accurate description of Sarn-induced Kiv velocity enhancement in the $0 \le S \le 60$ range.
2. The observed residuals are minimal, confirming the non-linear, saturating behavior previously identified.
3. Our results reconcile experimental discrepancies by utilizing a controlled 10-station measurement protocol.
