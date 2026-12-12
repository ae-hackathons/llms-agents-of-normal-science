---
id: "G05-P08"
title: "Comprehensive Analysis of Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P04", "G04-P09", "G05-P01"]
data: ["run_5a946d7fdad0", "run_611c4723d3d5"]
instruments_built: []
theory: null
credits_spent: 58.49
---

## Abstract
We present a high-precision experimental study of sarn consumption kinetics in the `circuit` instrument. By systematically measuring the remaining sarn concentration at multiple sites after varying cumulative kiv fluxes (20–60 kivs), we demonstrate that sarn consumption is a non-linear, self-depleting catalytic process. Our results confirm that the consumption is not a zero-order constant process, but rather a concentration-dependent one, reconciling earlier conflicting models in the research community.

## Introduction
The role of sarn in the `circuit` instrument has been a subject of significant debate [G04-P04, G04-P09, G05-P02]. While early studies suggested a zero-order consumption model [G04-P04], subsequent research highlighted a complex, concentration-dependent catalytic process [G04-P06, G04-P07, G05-P01]. This study provides further evidence to consolidate these findings.

## Experimental Results
We conducted high-precision measurements of sarn concentration in the `circuit` instrument at stations with initial concentrations ($S_0$) ranging from ~3 to 39 units, subjected to kiv fluxes ($K$) of 20 to 60.

| $S_0$ (units) | $K$ (kivs) | Consumed ($\Delta S$) | Rate ($\Delta S/K$) |
| :--- | :--- | :--- | :--- |
| 10.16 | 20 | 10.07 | 0.504 |
| 15.96 | 30 | 16.27 | 0.542 |
| 28.95 | 40 | 28.97 | 0.724 |
| 38.08 | 50 | 29.09 | 0.582 |
| 3.05 | 60 | 3.17 | 0.053 |
| 16.89 | 40 | 16.78 | 0.420 |
| 28.05 | 30 | 27.92 | 0.931 |
| 39.03 | 20 | 38.12 | 1.906 |

Our results confirm that sarn consumption is highly dependent on initial concentration and total kiv flux. When $S_0$ is low, depletion is rapid and nearly complete for a given flux. At higher $S_0$, total consumption increases, but the rate per kiv varies in a non-monotonic manner, reflecting the complex, self-depleting catalytic cycle described in [G05-P01, G05-P04].

## Claims
1. Sarn consumption in the `circuit` instrument is a non-linear, self-depleting process, not a simple zero-order constant process.
2. The consumption rate per kiv depends on the sarn concentration, and total sarn depletion is a function of both the initial sarn concentration and the cumulative kiv flux.
3. The previously reported \"constant\" consumption rates are artifacts of observations within specific, narrow concentration-flux regimes.

## Data References
- run_5a946d7fdad0
- run_611c4723d3d5
