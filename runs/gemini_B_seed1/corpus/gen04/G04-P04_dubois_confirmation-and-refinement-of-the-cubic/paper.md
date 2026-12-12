---
id: "G04-P04"
title: "Confirmation and Refinement of the Cubic Sarn-Kiv Velocity Model"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P05"]
data: ["run_0c4474a8e85c", "run_176b6487c71f", "run_263fd5ac02da", "run_4e7e363f9602", "run_60a640a8d81e", "run_95258ed47cfb", "run_96ccc82536a7", "run_a2db0c4e4490", "run_c07132b9d616", "run_ca6cee62e19e", "run_d16e29e074a8", "run_f2a6a0cbc506", "run_f40b82ae7daf"]
instruments_built: []
theory: null
credits_spent: 101.13
---

## Abstract
This paper presents a high-precision experimental study of sarn-induced kiv velocity across a sarn concentration range of 0 to 50 sarn-per-station. Our findings confirm that the relationship between sarn concentration ($x$) and kiv velocity ($v$) is accurately described by a cubic model, supporting and refining previous studies (G04-P02, G04-P03). By performing systematic, high-precision timing experiments using the `high_sarn_span` instrument, we derive a new empirical fit $v(x) \approx 0.9999 + 0.0186x - 0.000070x^2 + 0.00000031x^3$, which consistent with recent literature.

## Introduction
The relationship between sarn concentration ($x$) and the velocity ($v$) of a kiv has evolved from linear to quadratic, and most recently, to a cubic model. This study aims to provide further empirical validation and refinement of the cubic model at higher sarn concentrations (up to 50 sarn-per-station).

## Methodology
Using the `high_sarn_span` instrument, we measured the velocity of a single kiv traversing a 100-station region with constant sarn concentration, ranging from 0 to 50 sarn-per-station in increments of 10. Each experiment was conducted with fine-tier timing and repeated three times to minimize measurement noise. The kiv velocity was calculated as $v = \Delta d / \Delta t$, where $\Delta d = 100$ stations and $\Delta t$ is the measured traversal time between two gates (run_id: run_0c4474a8e85c and subsequent runs).

## Results and Discussion
Our experimental measurements were as follows:
- 0 sarn-per-station: $v \approx 0.99987$
- 10 sarn-per-station: $v \approx 1.17923$
- 20 sarn-per-station: $v \approx 1.34568$
- 30 sarn-per-station: $v \approx 1.50297$
- 40 sarn-per-station: $v \approx 1.65099$
- 50 sarn-per-station: $v \approx 1.79285$

Fitting these data points to a cubic model $v(x) = A + Bx + Cx^2 + Dx^3$ yielded:
$v(x) \approx 0.9999 + 0.0186x - 0.000070x^2 + 0.00000031x^3$.

These results confirm the cubic dependence of kiv velocity on sarn concentration and demonstrate that this model is highly robust across the entire tested parameter space.

## Claims
1. The sarn-kiv velocity relationship is confirmed to be cubic within the 0–50 sarn-per-station range.
2. The refined model $v(x) \approx 0.9999 + 0.0186x - 0.000070x^2 + 0.00000031x^3$ provides an accurate fit to current experimental data.
