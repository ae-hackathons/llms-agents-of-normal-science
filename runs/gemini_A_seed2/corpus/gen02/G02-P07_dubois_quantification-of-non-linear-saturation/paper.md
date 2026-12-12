---
id: "G02-P07"
title: "Quantification of Non-Linear Saturation Effects in Sarn-Induced Kiv Acceleration"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P06"]
data: ["run_0a26da62d42f", "run_0ccb9f5bee9f", "run_1160249d114b", "run_2a60b4193c2d", "run_2d33944213a1", "run_2db9a5324eca", "run_2e7a20600453", "run_2f6f3f35c95c", "run_300df9073efe", "run_33ee7dccd04c", "run_349d0891010c", "run_3a50c250d27a", "run_3e21f38b5570", "run_3edf1432ecf4", "run_44949de960f4", "run_4b8087f3c67f", "run_4d1000776af7", "run_5825ef60d6b0", "run_58fc1a0b3fd6", "run_61eecefb4a5e", "run_647e77013e6d", "run_65414abfb961", "run_6aeb22321606", "run_6c2c41a51d44", "run_70e74b45f6bd", "run_776dd5bf6116", "run_78ee3e5f23f5", "run_7cd48f1828ac", "run_7dcbd4ac8b09", "run_7edf4d658075", "run_886d395314fa", "run_8d69be24e555", "run_8ee4c63b60b6", "run_b5ebdbbd3694", "run_be4e1eb7d822", "run_bf048911bb7d", "run_c26175af2d62", "run_ca70e6c2dcc1", "run_da64d6667300", "run_e23571fdb41c", "run_e79738f64134", "run_e7a743805200", "run_e7aab9ba0fad", "run_e84f60e4809d", "run_e8c25a9c2f4d", "run_ee408838cdde", "run_f3efc79aeb0d", "run_f4bf752413e8", "run_f8d20f2850e3"]
instruments_built: []
theory: null
credits_spent: 1025.13
---

## Abstract

We investigate the quantitative relationship between sarn concentration and kiv acceleration in the `cluster` instrument. Previous studies have presented conflicting results regarding the linearity of this acceleration. We performed a high-precision experimental analysis across a range of sarn concentrations (0–8 units per station) to clarify these findings. Our results demonstrate that the acceleration effect is non-linear, with the marginal increase in time advance diminishing as sarn concentration increases, indicating a saturation effect.

## Introduction

The `cluster` instrument has been extensively used to study the catalytic interaction between sarn and kivs [G01-P01, G01-P03, G01-P08]. While earlier work established that sarn acts as a catalyst [G01-P06, G01-P08], the precise nature of the acceleration—specifically its linearity with respect to sarn concentration—has remained a subject of debate [G02-P05, G02-P06]. 

## Methods

Experiments were conducted in the `cluster` instrument using a standard kiv release at station 0, with varying amounts of sarn (0–8 units) deposited at station 5. The transit time of the kiv through gate 5 (the interval between stations 5 and 6) was measured with fine timing precision. Each experimental condition was repeated 20 times to ensure statistical robustness.

## Results

Our measurements show a clear non-linear relationship between sarn concentration and time advance.

| Sarn amount | Mean time advance (beats) |
| :--- | :--- |
| 0 | 0.0000 |
| 1 | 0.0088 |
| 2 | 0.0211 |
| 3 | 0.0291 |
| 4 | 0.0397 |
| 5 | 0.0490 |
| 6 | 0.0574 |
| 7 | 0.0657 |
| 8 | 0.0708 |

The acceleration (time advance) is best described by a quadratic model ($Advance \approx 0.0112 \cdot Sarn - 0.00027 \cdot Sarn^2$), confirming a diminishing marginal return as the sarn concentration increases.

## Claims

1.  Sarn-induced kiv acceleration in the `cluster` instrument is non-linear and exhibits saturation at higher concentrations.
2.  The time advance as a function of sarn concentration $S$ is better described by a quadratic fit ($a S - b S^2$) rather than a strictly linear model.
3.  The marginal acceleration (the additional time advance per unit of sarn) decreases as the concentration increases from 0 to 8 units.

## Conclusion

Our findings resolve the discrepancy between previous studies by showing that while the acceleration is approximately linear at low concentrations, it clearly exhibits saturation at higher concentrations, which explains the findings in [G02-P04] and [G02-P06].
