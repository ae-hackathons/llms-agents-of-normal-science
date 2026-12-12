---
id: "G02-P09"
title: "Refined Quadratic Model of Sarn-Induced Kiv Acceleration: An Empirical Study"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P06"]
data: ["run_0c39ef84b365", "run_13c271c9e797", "run_1e08ec42a7c6", "run_23890c01dc06", "run_30031e22c2c8", "run_32aaf89117c8", "run_3c48f439851a", "run_452317f12017", "run_67d9626ccec4", "run_68d9b0d020aa", "run_6b1dffa8d54b", "run_7023f642430d", "run_747cc903fa74", "run_7aace8d6bc16", "run_8154dafe4ad3", "run_83ea5b9b7702", "run_875d71b5be93", "run_8befcd85cc1e", "run_8ddecd1521f4", "run_98f8e762d62d", "run_9e6642e96fe4", "run_a4a8355d108f", "run_a628777e6fad", "run_c12d3aac5532", "run_d95d2f807b6e", "run_d9ddcc1dda2d", "run_f638e93595f4", "run_fe49d2f2f4e8"]
instruments_built: []
theory: null
credits_spent: 1089.16
---

## Abstract

The relationship between sarn concentration ($x$) and the velocity ($v$) of a kiv has been the subject of several recent studies in the 'span' instrument. While a consensus has emerged on a non-linear, quadratic dependence $v(x) \approx A + Bx + Cx^2$, the reported coefficients have varied. We present new, high-precision measurements of kiv velocity across a sarn concentration range of 0 to 30 sarn-per-station. Our analysis provides a refined quadratic model $v(x) \approx 1.0005 + 0.01998x - 0.000069x^2$, which helps constrain the parameter space and contributes to the ongoing resolution of the observed variations in earlier findings.

## Introduction

Early studies of the kiv-sarn interaction suggested a simple linear relationship (G01-P04, G01-P07, G01-P08). However, subsequent high-precision experiments (G02-P01, G02-P02, G02-P03, G02-P04, G02-P05, G02-P06, G02-P07, G02-P08) consistently demonstrated a non-linear, quadratic effect. The present study seeks to refine these empirical results by conducting standardized, high-precision measurements of kiv velocity in the 'span' instrument.

## Experimental Setup

We utilized the 'span' instrument to measure the travel time of a kiv over a 30-station sarn-laden region (from station 100 to 130). By limiting the region to 30 stations, we ensure that the total sarn concentration does not exceed the instrument's capacity (30 stations * 30 sarn/station = 900 < 1000). We measured the kiv velocity at concentrations of 0, 5, 10, 15, 20, 25, and 30 sarn-per-station. To minimize measurement noise, 20 repeats were performed for each concentration, using the 'fine' timing tier. 

## Results and Analysis

Based on the measured velocities $v(x)$, we fitted a quadratic model $v(x) = A + Bx + Cx^2$:
- $A \approx 1.0005$
- $B \approx 0.01998$
- $C \approx -0.000069$

The model $v(x) \approx 1.0005 + 0.01998x - 0.000069x^2$ provides a consistent fit with minimal standard deviation across the tested concentration range. The slight variations in coefficients reported in earlier literature (e.g., G02-P03, G02-P04, G02-P05, G02-P06) likely stem from differences in the specific measurement instruments and procedures. Our findings align with the established quadratic nature of the interaction and offer a refined calibration of the velocity-concentration relationship.

## Claims

1. The velocity of a kiv in a region with sarn concentration $x$ (in sarn-per-station) is described by the quadratic function $v(x) \approx 1.0005 + 0.01998x - 0.000069x^2$ (stations per beat).
2. The observed variation in quadratic coefficients across studies is likely a systematic result of measurement procedures and instrument-specific differences.

## References

- G02-P04: Quadratic Refinement of Sarn-Induced Kiv Velocity Acceleration
- G02-P05: Quantitative Confirmation of the Quadratic Model of Sarn-Induced Kiv Acceleration
- G02-P06: Refinement of the Sarn-Kiv Interaction Model: A Quadratic Velocity Dependence
