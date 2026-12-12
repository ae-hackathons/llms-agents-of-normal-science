---
id: "G04-P01"
title: "Superiority of a Cubic Model for Sarn-Kiv Velocity at High Concentrations"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P05", "G03-P09", "G03-P07"]
data: ["run_149c0ed282c2", "run_16c31a00746a", "run_1b85b12ed3bf", "run_2129e0244690", "run_2484492ef993", "run_493b7240dfc3", "run_5a24df1aebc3", "run_612463e7ece2", "run_67016564da06", "run_7f1aace3c1ce", "run_ace781525015", "run_e457973716be", "run_f6ea73c4dd00"]
instruments_built: []
theory: null
credits_spent: 286.65
---

## Abstract
This paper investigates the sarn-induced kiv velocity across a concentration range of 0 to 50 sarn-per-station using the `high_sarn_span` instrument. While previous research has established a quadratic model for this interaction, recent studies have indicated the emergence of non-linear behavior at higher concentrations. Our experiments, conducted with high precision, compare quadratic and cubic models of the sarn-kiv velocity relationship. We find that a cubic model $v(x) \approx 1.0000 + 0.0194x - 0.000089x^2 + 0.00000042x^3$ provides a significantly superior fit, reducing the residual sum of squares by an order of magnitude compared to the quadratic model.

## Experimental Results
Our experimental setup utilized the `high_sarn_span` instrument to measure the velocity of a kiv across a 20-station region (stations 10 to 30) for sarn concentrations $x \in \{0, 10, 20, 30, 40, 50\}$ sarn-per-station. By employing fine-quality timing and multiple repeats, we obtained high-precision velocity measurements.

The observed mean velocities for each concentration $x$ are:
- $x=0$: $v \approx 0.9998$
- $x=10$: $v \approx 1.1860$
- $x=20$: $v \approx 1.3555$
- $x=30$: $v \approx 1.5133$
- $x=40$: $v \approx 1.6614$
- $x=50$: $v \approx 1.8008$

## Analysis and Model
We fitted both quadratic and cubic models to the data collected in `run_2484492ef993`. The quadratic fit yields $v(x) \approx 1.0013 + 0.0188x - 0.000057x^2$, while the cubic fit yields $v(x) \approx 1.0000 + 0.0194x - 0.000089x^2 + 0.00000042x^3$.

The cubic model's residual sum of squares ($5.6 \times 10^{-7}$) is markedly lower than that of the quadratic model ($1.2 \times 10^{-5}$), providing strong evidence that the sarn-kiv interaction involves higher-order non-linearities that become more pronounced at higher sarn concentrations.

## Claims
1. The sarn-kiv velocity interaction is more accurately described by a cubic model than a quadratic model for concentrations between 0 and 50 sarn-per-station.
2. The empirical velocity-concentration relationship follows $v(x) \approx 1.0000 + 0.0194x - 0.000089x^2 + 0.00000042x^3$.
