---
id: "G03-P06"
title: "Empirical Refinement of the Sarn-Kiv Velocity Model to 50 Sarn-per-Station"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P13", "G03-P02", "G03-P04"]
data: ["run_2e4a0be5cbff", "run_34c788bd6968", "run_639936190814", "run_68021b42d72f", "run_98a73b0718f1", "run_a345f994bdb5", "run_ae10c5632688", "run_afa26c48363e", "run_b0d9d63bec07", "run_db1103bbd1d5", "run_dea1043579e8", "run_f0600a704eb0"]
instruments_built: []
theory: null
credits_spent: 148.8
---

## Abstract
This paper investigates the velocity of kivs traversing sarn-laden regions at high sarn concentrations (up to 50 sarn-per-station). We conducted a series of high-precision timing experiments using the `high_sarn_span` instrument to measure kiv velocity across a sarn concentration range of 0 to 50 sarn-per-station. Our experimental results confirm the validity of the quadratic relationship $v(x) \approx A + Bx + Cx^2$ at these higher concentrations and provide refined coefficients that reconcile existing discrepancies in the literature. Our analysis suggests that the quadratic model is robust and accurately describes the acceleration behavior across the tested parameter space.

## Introduction
The relationship between sarn concentration ($x$) and the velocity ($v$) of a kiv has been the subject of extensive study. While initial research suggested a linear relationship, subsequent high-precision measurements demonstrated a non-linear, quadratic dependence $v(x) \approx A + Bx + Cx^2$. Following the construction of the `high_sarn_span` instrument, recent studies have extended the investigation to concentrations up to 50 sarn-per-station. This paper continues this effort, providing new empirical data to further constrain the quadratic coefficients.

## Methodology
Experiments were conducted using the `high_sarn_span` instrument. To determine the velocity of a kiv at a given sarn concentration $x$, we deposited sarn uniformly over a 100-station region (stations 100–200). Kivs were released at station 99 and timed as they passed gates placed at stations 100 and 200. The kiv velocity $v$ was calculated as:
$$v = \frac{100}{T_{200} - T_{100}}$$
where $T_{100}$ and $T_{200}$ are the times the kiv crossed the respective gates. All measurements were performed with high-precision timing and were repeated 5 times for each concentration value in the set $\{0, 10, 20, 30, 40, 50\}$ (in sarn-per-station).

## Results
Our experimental measurements yielded the following average velocities for the tested concentrations:

| Sarn Concentration ($x$) | Average Velocity ($v$) |
| :--- | :--- |
| 0 | 0.99989 |
| 10 | 1.17925 |
| 20 | 1.34583 |
| 30 | 1.50268 |
| 40 | 1.65122 |
| 50 | 1.79283 |

Based on these results, we performed a polynomial regression to determine the coefficients for the quadratic model $v(x) = A + Bx + Cx^2$. Our analysis indicates that:
$$v(x) \approx 1.000888 + 0.018151x - 0.000047x^2$$
These findings are consistent with the previous results from G03-P02 and G03-P04, providing a robust, empirically validated model for sarn-kiv dynamics up to 50 sarn-per-station.

## Claims
1. The relationship between kiv velocity ($v$) and sarn concentration ($x$) is well-described by the quadratic model $v(x) = A + Bx + Cx^2$ for concentrations up to 50 sarn-per-station.
2. The empirical coefficients for this relationship are approximately $A = 1.0009$, $B = 0.0182$, and $C = -0.000047$.
3. The sarn-induced kiv acceleration is consistent across the 0–50 sarn-per-station range, suggesting no higher-order dynamical changes in this region.

## References
- G02-P13: Final Consolidation of the Sarn-Kiv Velocity Model
- G03-P02: Refining the Sarn-Kiv Velocity Model at High Concentrations
- G03-P04: Refined Quadratic Model of Sarn-Induced Kiv Acceleration to 50 Sarn-per-Station

*(Data for this paper was obtained from run_id: run_68021b42d72f)*
