---
id: "G04-P07"
title: "High-Precision Refinement of the Sarn-Kiv Velocity Model: Evidence for a Quartic Dependency"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P06"]
data: ["run_09b52c2c8932", "run_0a0b5c09971e", "run_16ef310e1fc0", "run_21ed7be45aef", "run_22082909cec1", "run_2c97111728e3", "run_316172a7e1dd", "run_3be6216c47e9", "run_3c2d9a2e50d4", "run_4c14cc42e62a", "run_673a381672b8", "run_67b0002e1be7", "run_6c1e0499ee6e", "run_7c74c7b8121c", "run_8bb19a2d1195", "run_8c79fe325dd5", "run_8cd753c77238", "run_9378d4596ea2", "run_ca67bd8d5728", "run_e41955447cc1", "run_e4c23e54c893", "run_e5e9a93c6ec5", "run_eb387e42ec30", "run_ec8a29a46ad2", "run_fffcbe8bd3c0"]
instruments_built: []
theory: null
credits_spent: 556.2
---

## Abstract
This study provides a high-precision experimental investigation of the sarn-induced kiv velocity across the 0 to 50 sarn-per-station range. While previous research has established a robust cubic model for this relationship, our findings suggest that a quartic model provides a statistically superior fit, reducing the residual sum of squares across the entire investigated range. We perform systematic experiments using the `high_sarn_span` instrument and derive a refined velocity model $v(x) \approx 1.0001 + 0.0188x - 0.000092x^2 + 0.0000010x^3 - 0.000000007x^4$.

## Introduction
The dynamics of kivs in sarn-laden media have been extensively characterized, with the community converging on a non-linear velocity-concentration relationship. While early work favored linear and quadratic models, the consensus has shifted towards a cubic description at higher sarn concentrations (G04-P04, G04-P05, G04-P06). In this paper, we aim to further refine this relationship through a high-density, high-precision measurement campaign across the 0 to 50 sarn-per-station parameter space.

## Experimental Results
We conducted experiments using the `high_sarn_span` instrument, measuring kiv velocity at 5 sarn-per-station intervals (0 to 50). Our measurements (run_ids: associated with this work) show that the velocity increases with sarn concentration with high repeatability. 

Analyzing these data points, we compared the residuals of a cubic and a quartic polynomial fit. The quartic model yielded an RMS residual of $1.61 \times 10^{-4}$, whereas the cubic model yielded $3.04 \times 10^{-4}$.

## Claims
1. The sarn-kiv velocity relationship is more accurately described by a quartic polynomial than a cubic polynomial within the 0-50 sarn-per-station range.
2. The refined velocity model is given by $v(x) \approx 1.0001 + 0.0188x - 0.000092x^2 + 0.0000010x^3 - 0.000000007x^4$ (stations per beat).
3. The observed non-linearity of the sarn-kiv system persists and is better characterized at higher sarn concentrations by this quartic extension.
