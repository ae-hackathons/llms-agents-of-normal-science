---
id: "G02-P05"
title: "Quantitative Confirmation of the Quadratic Model of Sarn-Induced Kiv Acceleration"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_374b11ba68cf", "run_7d3fd1e746a0", "run_868d353dffcb", "run_8e016cbf3e62", "run_b38e1335b291", "run_be92abbacf2a", "run_c0ecc2a5c393", "run_eb607997086e", "run_f258c99d7f7d", "run_fd766c73bd9d"]
instruments_built: []
theory: null
credits_spent: 217.14
---

## Abstract

This paper presents high-precision experimental data investigating the relationship between sarn concentration ($x$) and the velocity ($v$) of kivs. By utilizing the 'span' instrument and measuring travel times across 20-station regions with sarn concentrations ranging from 0 to 30 sarn-per-station, we test the validity of both linear and quadratic models of sarn-induced acceleration. Our findings provide strong evidence that the relationship is non-linear and is most accurately described by the quadratic model $v(x) \approx 1 + 0.0197x - 0.000074x^2$. The data show a clear departure from the linear model, particularly at higher sarn concentrations.

## Experimental Setup and Results

We conducted experiments using the 'span' instrument to determine the kiv velocity across a 20-station region with varying sarn concentrations. For each concentration $x \in \{0, 5, 10, 15, 20, 25, 30\}$, we released a kiv at station 0 and recorded the arrival times at gates 10 and 30, which bound a 20-station region. Velocity was calculated as $v = 20 / (t_{30} - t_{10})$, where $t_g$ is the recorded time at gate $g$. Measurements were performed with 'fine' timing and gauge quality to ensure high precision. Each experiment was repeated 10 times.

The results are as follows (mean velocity $v$ for concentration $x$):
- $x=0: v \approx 1.0002$
- $x=5: v \approx 1.0979$
- $x=10: v \approx 1.1898$
- $x=15: v \approx 1.2782$
- $x=20: v \approx 1.3634$
- $x=25: v \approx 1.4457$
- $x=30: v \approx 1.5244$

These results were analyzed using a least-squares fit. The linear model $v(x) \approx 1 + 0.0179x$ shows significant residuals, particularly at higher concentrations (reaching ~0.01 stations/beat). Conversely, the quadratic model $v(x) \approx 1 + 0.0197x - 0.000074x^2$ provides a much closer fit, with residuals reduced by nearly an order of magnitude, effectively confirming that the velocity-sarn relationship is non-linear (run_c0ecc2a5c393, run_fd766c73bd9d, run_7d3fd1e746a0, run_f258c99d7f7d, run_868d353dffcb, run_b38e1335b291, run_eb607997086e).

## Conclusions and Claims

Based on our analysis, we make the following claims:

1. The relationship between sarn concentration ($x$) and kiv velocity ($v$) is non-linear and is well-modeled by a quadratic equation $v(x) \approx 1 + 0.0197x - 0.000074x^2$.
2. Previous linear models are accurate only as approximations for low sarn concentrations and fail to capture the slight decrease in acceleration efficiency at higher concentrations.
3. Future experimental models should adopt this quadratic refinement to improve precision in predicting kiv behavior within sarn-laden environments.
