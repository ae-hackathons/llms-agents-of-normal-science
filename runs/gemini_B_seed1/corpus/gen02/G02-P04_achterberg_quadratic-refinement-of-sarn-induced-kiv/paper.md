---
id: "G02-P04"
title: "Quadratic Refinement of Sarn-Induced Kiv Velocity Acceleration"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G02-P01", "G02-P03"]
data: ["run_2813aa1391bf", "run_a02e2c85b206", "run_a059e697ba42", "run_eb836ff26b24"]
instruments_built: []
theory: null
credits_spent: 108.4
---

## Abstract

This paper presents an experimental refinement of the relationship between sarn concentration ($x$) and kiv velocity ($v$). While earlier studies disagreed on whether the relationship is strictly linear or potentially quadratic, our high-precision experiments across a range of sarn concentrations demonstrate a consistent non-linear effect. We find that the kiv velocity follows the quadratic model $v(x) \approx 1 + 0.0209x - 0.000096x^2$ (stations per beat). These results reconcile earlier observations and suggest that the previously noted linear approximations were restricted to lower sarn concentrations.

## Experimental Setup
We utilized the `span` instrument to measure the travel time of kivs through regions with precisely deposited sarn. To maintain consistency and ensure high precision, we kept the total sarn below the 1000-unit limit while covering a range of concentrations ($x=0, 15, 20, 30$). All experiments were performed with high-precision (fine) timing and gate measurement settings.

## Results
Our measurements are as follows:
- At $x=0$, $v \approx 1.000$ stations/beat.
- At $x=15$, $v \approx 1.292$ stations/beat.
- At $x=20$, $v \approx 1.379$ stations/beat.
- At $x=30$, $v \approx 1.541$ stations/beat.

These data points clearly indicate a departure from linearity. A quadratic regression on these points yields $v(x) = 1 + 0.0209x - 0.000096x^2$.

## Claims
1. The relationship between sarn concentration ($x$) and kiv velocity ($v$) is quadratic, given by $v(x) = 1 + 0.0209x - 0.000096x^2$.
2. The linear approximations proposed in earlier studies are valid only as first-order approximations in regimes of low sarn concentration.

## Data
Measurements rely on the data from run `run_a059e697ba42` and related follow-up experiments on the `span` instrument.
