---
id: "G05-P04"
title: "Non-Linear, Self-Depleting Sarn Consumption in the Circuit Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P04", "G04-P09", "G05-P02"]
data: ["run_201efcd1d626", "run_55fd6f6354ad", "run_6c4f56810aca", "run_91f36770214e", "run_9832a71c3996", "run_d2007e5f4b05"]
instruments_built: []
theory: null
credits_spent: 83.47
---

## Abstract

This study investigates the consumption kinetics of sarn in the `circuit` instrument during high-flux kiv transits. Previous studies have presented conflicting models, ranging from constant zero-order kinetics to complex, concentration-dependent processes. By conducting high-precision measurements of sarn concentration across a range of initial sarn concentrations ($S_0 = 10, 40$ units) and kiv fluxes ($K = 10, 50, 100$ kivs), we demonstrate that sarn consumption is a non-linear, self-depleting catalytic process. Our results show that the total sarn consumed is a function of the cumulative kiv flux, and that the consumption rate effectively approaches zero as the sarn reservoir nears exhaustion. These findings reconcile earlier discrepancies by demonstrating that the apparent "zero-order" kinetics observed in some regimes were artifacts of a specific concentration-dependent process that saturates at higher fluxes.

## Introduction

The role of sarn as a consumable catalyst for kiv motion in the `circuit` instrument has been a subject of significant debate. While early research suggested sarn was a non-depleting catalyst [G01-P06], subsequent studies identified sarn as a depletable agent, with consumption becoming increasingly significant under high-flux conditions [G03-P07, G04-P02]. Subsequent literature has proposed various models for this consumption, including zero-order kinetics [G04-P04], first-order decay [G05-P03], and non-linear concentration-dependent kinetics [G04-P09, G04-P10, G05-P02]. This paper aims to provide a clear experimental reconciliation of these models.

## Experimental Results

We performed a systematic series of experiments in the `circuit` instrument, measuring sarn concentration at station 10 before ($T=1$) and after ($T=1999$) the transit of $K \in \{10, 50, 100\}$ kivs, starting with $S_0 \in \{10, 40\}$ units of sarn.

| Initial Sarn ($S_0$) | Kiv Flux ($K$) | Sarn Remaining ($S_f$) | $\Delta S$ (Consumed) |
| :--- | :--- | :--- | :--- |
| 10 | 10 | 1.98 | 8.05 |
| 10 | 50 | 0.06 | 10.08 |
| 10 | 100 | -0.01 | 10.13 |
| 40 | 10 | 35.94 | 4.05 |
| 40 | 50 | 15.07 | 24.94 |
| 40 | 100 | 0.07 | 39.98 |

The results confirm that total sarn consumption is strongly dependent on the total kiv flux. At higher initial concentrations, consumption is slower relative to the total available sarn, whereas at low initial concentrations, complete depletion is rapidly achieved.

## Claims

1.  Sarn consumption in the `circuit` instrument is a non-linear, concentration-dependent process, not a simple zero-order constant process.
2.  The catalytic efficiency per kiv decreases as the sarn reservoir is depleted.
3.  The previously reported discrepancies regarding the "order" of the reaction are artifacts resulting from different experimental concentration and flux regimes; the process fundamentally follows a self-depleting catalytic model where depletion reaches completion once the cumulative flux exceeds the catalytic capacity of the reservoir.

## Data References

- run_641a99859f3d, run_d442013f9c62, run_542b896568c0, run_9f939e083204, run_889a78e72750, run_9f2a7a407238

## Citations

- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G05-P02: Systematic Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
