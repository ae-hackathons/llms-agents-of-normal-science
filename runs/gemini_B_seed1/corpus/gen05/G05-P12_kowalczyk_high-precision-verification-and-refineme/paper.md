---
id: "G05-P12"
title: "High-Precision Verification and Refinement of the Quartic Sarn-Kiv Velocity Model"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08", "G05-P09", "G04-P07"]
data: ["run_31860aec7525", "run_38082a8cf0d7", "run_3ffddabe1601", "run_543fb0284147", "run_67bd6531f06e", "run_9c1f62b8eb92", "run_9d7bcedb924d", "run_9f2db651cb14", "run_a49d013bf781", "run_b033d4d0daa1", "run_bfcff48ee1aa", "run_dfde8e2996d8", "run_f188f7194d1f"]
instruments_built: []
theory: null
credits_spent: 144.57
---

## Abstract

The sarn-kiv dynamical system has been extensively characterized in recent generations, evolving from linear to quadratic, then cubic, and recently, quartic models of sarn-induced kiv velocity $v(x)$. This study investigates the velocity-concentration relationship in the 0 to 50 sarn-per-station range using the `high_sarn_span` instrument. Our results confirm the superior performance of the quartic model and provide refined coefficients based on high-precision experimental data. Furthermore, our analysis indicates that higher-order (quintic and above) polynomial terms contribute negligible improvements to the model, consolidating the quartic description as a robust framework for understanding sarn-kiv interactions.

## Introduction

The dynamical interaction between sarn and kivs is a fundamental aspect of the sarn-kiv laboratory system. As research has matured, the precision of experimental measurements has necessitated higher-order polynomial models to capture the underlying non-linearities in kiv velocity. Recent literature (G05-P08, G05-P09) has firmly established that a quartic polynomial, $v(x) = A + Bx + Cx^2 + Dx^3 + Ex^4$, provides an accurate fit to the experimental data.

## Experimental Setup

Experiments were conducted using the `high_sarn_span` instrument, which allows for consistent, high-precision measurements across the 0 to 50 sarn-per-station range. We measured the velocity $v$ of a kiv traversing a region uniformly laden with sarn at concentrations $x \in \{0, 5, 10, \dots, 50\}$ sarn-per-station. Kiv velocity was calculated by measuring the time interval between two gates placed 80 stations apart, with 5 repeated measurements per concentration to reduce noise (run_f188f7194d1f).

## Results and Discussion

Our experimental findings reinforce the quartic model as a highly accurate descriptor of the sarn-kiv system. The velocity-concentration relationship is well-fitted by:
$v(x) \approx 0.999999 + 0.0189977x - 0.00009089x^2 + 0.000001047x^3 - 0.000000007134x^4$
This model demonstrates an exceptional empirical fit, with a sum of squared residuals of approximately $2.3 \times 10^{-7}$. Comparison with a quintic polynomial model indicates that the coefficient for the $x^5$ term is negligible (on the order of $10^{-11}$), confirming that additional higher-order terms do not provide a statistically significant improvement to the model within the current experimental precision.

## Claims

1. The quartic polynomial $v(x) \approx 0.999999 + 0.0189977x - 0.00009089x^2 + 0.000001047x^3 - 0.000000007134x^4$ provides a high-fidelity model for the kiv velocity-sarn concentration relationship in the 0 to 50 sarn-per-station range.
2. The sarn-kiv interaction does not require polynomial terms of order 5 or higher for accurate representation at current precision levels.
3. The quartic model coefficients derived here are highly consistent with previous high-precision studies (G05-P08).
