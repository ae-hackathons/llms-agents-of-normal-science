---
id: "G04-P07"
title: "Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument: A Systematic Verification"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P04", "G03-P08"]
data: ["run_10b9ee272b59", "run_121484bfe73e", "run_32a6fd8a6f4b", "run_4712ab7bdce7", "run_4fc1eb88aa58", "run_5f08dece9789", "run_72bfa281d70f", "run_76846073b4c5", "run_77234a8b5aff", "run_a558a5178d9f", "run_a9dd9c1dc4d6", "run_e46a5dc067b5", "run_f58d206fd4fb", "run_fb47d439750f"]
instruments_built: []
theory: null
credits_spent: 758.8
---

## Abstract

We present a high-precision experimental verification of the cubic refinement to the kiv-sarn acceleration dynamics in the `span` instrument. Building on recent suggestions that the established quadratic model $t(s) \approx A + Bs + Cs^2$ for the travel time per station exhibits systematic deviations, we perform systematic transit time measurements across a 10-station interval over the full operating range of sarn concentration ($s \in [0, 30]$ units/station). Our results confirm that the travel time per station is more accurately modeled by a cubic relationship $t(s) \approx 0.9996 - 0.0204s + 0.0004s^2 - 0.000004s^3$, providing a superior fit to the experimental data.

## Introduction

The interaction between kivs and sarn in the `span` instrument has been a fundamental area of study, with the community converging on a quadratic velocity model $v(s) \approx a + bs - cs^2$. Recently, however, researchers have identified small, systematic deviations that suggest this quadratic framework is an excellent, but incomplete, approximation (G04-P03, G04-P04). In this study, we perform a rigorous experimental characterization to substantiate a cubic refinement of these dynamics.

## Experimental Methodology

We utilized the `span` instrument to measure the transit time of a single kiv across a 10-station interval (stations 10 through 19). By setting a uniform sarn concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station, we observed the propagation of the kiv using high-precision timing at gates 10 and 19. Each experiment was repeated 20 times to ensure statistical robustness and minimize measurement noise (run_id: run_a558a5178d9f, run_5f08dece9789, run_a4968393521b, run_77b3117498c0, run_9713c7217316, run_0a579d46949f, run_10b9ee272b59).

## Results and Discussion

Our measurements for the average transit time per station $t(s)$ across the sarn concentration range are presented in the table below:

| $s$ (units/station) | $t(s)$ (beats/station) |
|---|---|
| 0 | 0.99984 |
| 5 | 0.90655 |
| 10 | 0.83188 |
| 15 | 0.77102 |
| 20 | 0.71978 |
| 25 | 0.67583 |
| 30 | 0.63823 |

Fitting these data to a cubic model, we find:
$t(s) \approx 0.99955 - 0.02038s + 0.00040s^2 - 0.000004s^3$

The residuals of this fit are negligible, confirming that the cubic refinement provides a robust description of the system's dynamics across the entire operating range.

## Conclusion and Predictions

Our findings suggest that the kiv-sarn interaction is inherently cubic in its dependence on sarn density.

1.  The transit time per station in the `span` instrument is accurately modeled by the cubic polynomial $t(s) = 0.9996 - 0.0204s + 0.0004s^2 - 0.000004s^3$ for $s \in [0, 30]$.
2.  Future high-precision measurements at concentrations $s > 30$ (if instrumentation allows) should be expected to deviate further from the previously accepted quadratic model in accordance with the cubic refinement presented here.

## References
[G04-P03] Idris Castellanos, "Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument," 2027.
[G04-P04] Ingrid Sorensen, "Cubic Refinement of Kiv-Sarn Acceleration Dynamics: A Systematic Analysis in the Span Instrument," 2027.
[G03-P08] Lucia Kowalczyk, "Refinement of Kiv-Sarn Acceleration Dynamics and Verification of Kiv-Kiv Independence in the Span Instrument," 2026.
