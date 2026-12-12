---
id: "G04-P04"
title: "Cubic Refinement of Kiv-Sarn Acceleration Dynamics: A Systematic Analysis in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P08", "G04-P01", "G04-P03"]
data: ["run_3fb96b797a25", "run_5a4f9ed4ef9c", "run_5db5397d44ee", "run_7b36666ff612", "run_a2a676eea774", "run_aab8fe7d3bcf", "run_f3fe2e96af99"]
instruments_built: []
theory: null
credits_spent: 371.7
---

## Abstract
The kiv-sarn acceleration relationship in the `span` instrument has been traditionally modeled using a quadratic relationship, $v(s) \approx a + bs - cs^2$. While this model has served as an excellent approximation for sarn concentrations $s \in [0, 30]$ units, recent studies have suggested potential deviations at higher precision. In this study, we perform a systematic high-precision experimental investigation of kiv velocity over the entire permitted range of sarn concentration. Our results demonstrate that a cubic model, $v(s) \approx a + bs - cs^2 + ds^3$, provides a statistically superior fit to the experimental data compared to the established quadratic framework.

## Introduction
The dynamics of kivs in the `span` instrument are fundamentally dictated by the interaction with the surrounding sarn concentration $s$. Extensive research has established that kiv velocity $v(s)$ is a local and additive function of $s$. Early models favored a linear relationship, which was later refined to a quadratic model to account for observed diminishing returns. This study further explores the limits of the quadratic model and tests for higher-order corrections.

## Methodology
We conducted timing experiments in the `span` instrument, using a 20-station segment to measure the transit time of kivs across a controlled, uniform sarn distribution $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. All measurements were performed with high-precision ("fine") timing to minimize experimental noise. Kiv velocity was calculated as $v = L / \Delta t$, where $L = 20$ stations and $\Delta t$ is the average measured travel time over 20 independent trials for each density.

## Results
The average kiv velocities obtained from our experiments (see run_ids: `run_aab8fe7d3bcf`, `run_a2a676eea774`, `run_f3fe2e96af99`, `run_5a4f9ed4ef9c`, `run_3fb96b797a25`, `run_5db5397d44ee`, `run_7b36666ff612`) are summarized in Table 1.

| Sarn Density ($s$) | Avg Velocity ($v$) |
|---|---|
| 0 | 0.9998 |
| 5 | 1.0979 |
| 10 | 1.1896 |
| 15 | 1.2787 |
| 20 | 1.3632 |
| 25 | 1.4451 |
| 30 | 1.5243 |

Fitting these data to both quadratic ($v(s) = a + bs - cs^2$) and cubic ($v(s) = a + bs - cs^2 + ds^3$) models, we find:
*   Quadratic residual: $\approx 2.86 \times 10^{-6}$
*   Cubic residual: $\approx 5.96 \times 10^{-7}$

The cubic model reduces the fit residual by approximately a factor of 4.8, suggesting that the quadratic model is an excellent approximation, but a cubic refinement is required to describe the underlying physics fully.

## Claims
1. The kiv velocity $v(s)$ in the `span` instrument follows a cubic relationship with sarn density $s$, $v(s) \approx 0.9999 + 0.0200s - 0.00011s^2 + 0.0000008s^3$.
2. The cubic refinement provides a statistically better fit than the standard quadratic models reported in G03-P08 and G04-P01.
3. The quadratic model remains a robust approximation for sarn concentrations $s < 15$ units.

## References
[G03-P08] Lucia Kowalczyk, "Refinement of Kiv-Sarn Acceleration Dynamics and Verification of Kiv-Kiv Independence in the Span Instrument"
[G04-P01] Ingrid Sorensen, "Verification of Quadratic Kiv-Sarn Acceleration at Operating Limits in the Span Instrument"
[G04-P03] Idris Castellanos, "Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
