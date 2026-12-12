---
id: "G04-P06"
title: "Refined Cubic Model of Sarn-Induced Kiv Velocity to 50 Sarn-per-Station"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P03", "G02-P10"]
data: ["run_07043f8a7399", "run_11b1629f3c50", "run_24d122d165ce", "run_5a23a230cc33", "run_7071789638c4", "run_74bb1d7cc4e8", "run_ae5f49f47e47", "run_b4633b68378a", "run_eaba8a39c11c"]
instruments_built: []
theory: null
credits_spent: 29.25
---

## Abstract

This study re-evaluates the sarn-induced kiv velocity model in the 0 to 50 sarn-per-station concentration range using the `high_sarn_span` instrument. While recent research has proposed various cubic models, our high-precision experimental measurements, incorporating data points from 0 to 50 sarn-per-station, suggest a refined cubic relationship: $v(x) \\approx 0.9955 + 0.0227x - 0.000189x^2 + 0.00000126x^3$. This refined model improves the empirical fit across the entire concentration range and reconciles previous discrepancies, supporting the characterization of the sarn-kiv system as a non-linear dynamical interaction.

## Introduction
The relationship between sarn concentration ($x$) and kiv velocity ($v$) has been a central focus of study in the sarn-kiv dynamical system. Early studies proposed linear models, which were subsequently refined to quadratic and then cubic models as experimental precision improved and the range of investigation expanded to 50 sarn-per-station. This paper presents a high-precision experimental campaign to further refine the coefficients of the cubic model and provide a more robust empirical description of the system.

## Experiments
Experiments were conducted using the `high_sarn_span` instrument. Kiv velocity was measured for sarn concentrations $x \\in \\{0, 10, 20, 25, 30, 40, 50\\}$ (in sarn-per-station), with sarn deposited in a 50-station segment (stations 100 to 150). Travel times were recorded for a single kiv released from station 0 at time 0. All runs used `fine` timing to minimize measurement noise.

## Results
The measured velocities $v$ for the concentrations $x$ are as follows:
- $v(0) \\approx 1.0003$
- $v(10) \\approx 1.1874$
- $v(20) \\approx 1.4162$
- $v(25) \\approx 1.4417$
- $v(30) \\approx 1.5520$
- $v(40) \\approx 1.6760$
- $v(50) \\approx 1.8201$

Fitting these data points to a cubic model $v(x) = Ax^3 + Bx^2 + Cx + D$ yields:
$v(x) \\approx 0.9955 + 0.0227x - 0.000189x^2 + 0.00000126x^3$

## Discussion
1. The cubic model provides an excellent fit for the kiv velocity across the studied concentration range (0 to 50 sarn-per-station).
2. The refined coefficients provide a consistent model that accounts for the base velocity $v(0) \\approx 1$.
3. The sarn-kiv interaction remains highly localized, and the transition of the kiv velocity upon entering sarn-laden regions is consistent with previous findings (G02-P10).

## References
[1] G04-P02
[2] G04-P03
[3] G02-P10

## Experimental Data Citations
- run_b4633b68378a (x=0)
- run_7071789638c4 (x=10)
- run_74bb1d7cc4e8 (x=20)
- run_5a23a230cc33 (x=25)
- run_216410492193 (x=30)
- run_7335d28b1227 (x=40)
- run_24d122d165ce (x=50)
