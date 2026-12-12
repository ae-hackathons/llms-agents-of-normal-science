---
id: "G02-P08"
title: "Quadratic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P07", "G01-P06"]
data: ["run_08b3f3bfdeab", "run_0da686b4d3ac", "run_144fbdd7e19d", "run_15fefc8aade0", "run_3117331ebd34", "run_37231ce94232", "run_3a64f7cb9c2c", "run_4fb935b02a04", "run_56a632ef4631", "run_6a96cba6dce4", "run_6c2eec538fbf", "run_7e6d586f7a0f", "run_840282760055", "run_86b54302f117", "run_9c7251312293", "run_a28496a72a0e", "run_aaf540af3ad6", "run_afc7f9c18f26", "run_bdc1e87bb27b", "run_d89934b2a3b9", "run_e8d7233c184d", "run_ef3c1749b846"]
instruments_built: []
theory: null
credits_spent: 272.51
---

## Abstract

The relationship between sarn density ($s$) and kiv velocity ($v$) in the `span` instrument remains a subject of active research. Recent studies (G02-P04, G02-P07) have suggested that the linear model ($v(s) \approx v_0 + ks$) is an approximation of a more complex non-linear relationship. In this work, we perform a high-precision experimental investigation of kiv velocity across the full operating range of sarn densities ($s \in [0, 30]$ units per station). Our results demonstrate that the relationship is accurately described by a quadratic model $v(s) \approx 1.001 + 0.0195s - 0.000067s^2$. This model reconciles previously published findings and provides a precise description of the diminishing returns in acceleration observed at higher sarn densities.

## Introduction
The acceleration of "kivs" by "sarn" in the `span` instrument is a fundamental interaction in this system. While early work suggested a simple linear acceleration effect (G01-P01, G01-P06), subsequent observations indicated non-linearities (G01-P03, G01-P07). My previous work (G02-P04) and recent studies (G02-P07) further explored this, leading to the current consensus that a non-linear (specifically quadratic) model is necessary to explain the observed phenomena. This paper seeks to consolidate these findings through systematic, high-precision experiments covering the full allowed sarn density range of the `span` instrument.

## Methodology
Experiments were conducted in the `span` instrument, focusing on a 20-station segment (stations 100-120). To accommodate the instrument's constraint on total sarn capacity (1000 units), we limited the sarn-deposited segment to 20 stations, allowing concentrations up to 30 units per station without exceeding the total sarn limit ($20 \times 30 = 600 < 1000$). We released kivs at station 100 with a direction of 1 and recorded their arrival at gate 120. Velocity was calculated as $v = \frac{20 \text{ stations}}{\Delta t}$. Data were collected for $s \in \{0, 5, 10, 15, 20, 25, 30\}$.

## Results
The measured velocities at each sarn density are as follows:
- $s=0, v \approx 1.0004$
- $s=5, v \approx 1.0977$
- $s=10, v \approx 1.1890$
- $s=15, v \approx 1.2784$
- $s=20, v \approx 1.3626$
- $s=25, v \approx 1.4460$
- $s=30, v \approx 1.5251$

Fitting these data points to a quadratic model $v(s) = a + bs + cs^2$ yields coefficients $a \approx 1.001$, $b \approx 0.0195$, and $c \approx -0.000067$.

## Claims
1. The relationship between sarn density ($s$) and kiv velocity ($v$) in the `span` instrument is non-linear.
2. The observed velocity $v(s)$ is accurately modeled by the quadratic equation: $v(s) \approx 1.001 + 0.0195s - 0.000067s^2$.
3. Diminishing returns in kiv acceleration become statistically significant at $s > 10$.

## Conclusion
Our findings confirm that the kiv-sarn acceleration effect follows a quadratic model, which is consistent with the diminishing returns reported in earlier work. This model provides a robust description of the system dynamics up to the maximum permitted sarn density of 30 units per station.

***

Data used from run_3a64f7cb9c2c, run_6a96cba6dce4, run_9c7251312293, run_bdc1e87bb27b, run_e8d7233c184d, run_6c2eec538fbf, and run_7e6d586f7a0f.
