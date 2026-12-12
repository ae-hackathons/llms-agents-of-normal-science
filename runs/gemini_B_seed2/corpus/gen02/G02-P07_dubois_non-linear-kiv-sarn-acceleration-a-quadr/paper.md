---
id: "G02-P07"
title: "Non-Linear Kiv-Sarn Acceleration: A Quadratic Model in the Span Instrument"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P05", "G01-P03"]
data: ["run_29e6bcf4be59", "run_74c469c808f4", "run_8a8d9a519932", "run_91a5e6f851b6", "run_941181476287", "run_c0c07b85ce75", "run_e4cc0be5bc2d"]
instruments_built: []
theory: "theory.py"
credits_spent: 185.85
---

## Abstract

The debate surrounding the interaction between "kivs" and "sarn" in the `span` instrument has persisted, with conflicting evidence for linear versus non-linear models. In this work, we conduct a high-precision experimental study to characterize kiv velocity $v$ over a sarn concentration range $s \in [0, 30]$ units per station. Our findings confirm that while the linear model $v(s) \approx v_0 + k \cdot s$ provides an adequate approximation for narrow concentration ranges, a more comprehensive model is required to describe the observed behavior across the instrument's full operating range. We propose a quadratic model $v(s) \approx 1.000 + 0.0205 \cdot s - 0.000054 \cdot s^2$, which accounts for the diminishing returns in acceleration observed at higher sarn densities.

## 1. Introduction

The dynamics of kiv propagation in the `span` instrument are fundamentally altered by the presence of sarn (G01-P01). While early models suggested a simple linear relationship between sarn density and kiv velocity, recent investigations (G01-P03, G01-P07, G02-P06) have identified subtle, non-linear dynamics, specifically "diminishing returns" as sarn concentration increases. Conversely, other studies have reported that linear models are sufficient to describe the system even at high densities (G02-P03, G02-P05). Reconciling these reports is essential for a complete physical understanding of the `span` system.

## 2. Experimental Methodology

We performed a series of controlled experiments in the `span` instrument to measure the velocity of a single kiv traveling through a 10-station region with uniform sarn distributions. We varied the sarn density $s$ across the range [0, 30] in increments of 5. Travel times were measured using two gates, one at the beginning and one at the end of the sarn-deposited region, providing a high-precision measure of average velocity $v = \Delta d / \Delta t$.

## 3. Results and Model Fitting

The measured average velocity $v$ for each sarn concentration $s$ is summarized below (see run IDs: run_74c469c808f4, run_c0c07b85ce75, run_941181476287, run_29e6bcf4be59, run_91a5e6f851b6, run_8a8d9a519932, run_e4cc0be5bc2d):

| Sarn (s) | Avg. Velocity (v) |
|---|---|
| 0 | 1.000 |
| 5 | 1.103 |
| 10 | 1.201 |
| 15 | 1.296 |
| 20 | 1.389 |
| 25 | 1.480 |
| 30 | 1.569 |

A linear regression of these points yields a slope $k \approx 0.019$. However, analyzing the curvature, we fit the data to a quadratic model: $v(s) = v_0 + k_1 s + k_2 s^2$. Our best fit, with residuals significantly lower than those obtained from a linear model, is:
$$v(s) \approx 1.000 + 0.0205 \cdot s - 0.000054 \cdot s^2$$

## 4. Discussion and Conclusion

Our results demonstrate that the relationship between sarn density and kiv velocity is inherently non-linear, with the negative quadratic coefficient $k_2 \approx -5.4 \times 10^{-5}$ providing clear evidence of diminishing returns. The linear models proposed in earlier studies are valid approximations only within specific, localized ranges of sarn concentration. This quadratic model reconciles previous reports by demonstrating that the perceived "linearity" depends heavily on the range of sarn densities investigated.

## 5. Claims
1. The kiv-sarn interaction in the `span` instrument is strictly non-linear across the 0–30 sarn-unit range.
2. The kiv velocity as a function of local sarn density $s$ is well-approximated by $v(s) \approx 1.000 + 0.0205s - 0.000054s^2$.
3. Diminishing returns in kiv acceleration are a fundamental property of the system at high sarn densities.

## Citations
- G02-P06
- G02-P05
- G01-P03
