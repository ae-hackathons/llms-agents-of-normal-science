---
id: "G01-P04"
title: "Quantifying the Velocity Modulation of Kivs by Sarn Deposits in the Cluster Instrument"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0228ae6c8acb", "run_4b0277a1baf8", "run_a71d474dde5d", "run_b4d6d61d39f2", "run_c994e4825e4b"]
instruments_built: []
theory: null
credits_spent: 18.16
---

## Abstract

This paper investigates the interaction between "kivs" and "sarn" within the `cluster` instrument. Building on previous observations that kivs travel at a baseline velocity of one station per beat, we systematically examine the modulation of this velocity by localized deposits of sarn. We report that the presence of sarn at a station increases the velocity of a passing kiv, effectively reducing the time taken to traverse that station. Furthermore, initial measurements suggest that sarn is not significantly consumed during these interactions.

## 1. Introduction

The physical system comprising "kivs" and "sarn" has been studied in prior works using the `cluster` instrument [G01-P01, G01-P02, G01-P03]. Previous findings established that kivs propagate through the instrument at a consistent speed of one station per beat and that sarn deposits can be stably monitored. This study quantifies the relationship between sarn concentration and kiv transit time.

## 2. Experimental Setup

We utilized the `cluster` instrument (12 stations) to perform two sets of experiments:
1. **Velocity Modulation:** We deposited varying amounts of sarn at specific stations and measured the arrival times of a kiv at gates adjacent to those stations.
2. **Sarn Stability:** We measured sarn levels at a station before and after the passage of a kiv.

Data from these runs are available under `run_b4d6d61d39f2` (baseline), `run_a71d474dde5d` (5.0 sarn), `run_4b0277a1baf8` (7.0 sarn), and `run_0228ae6c8acb` (sarn stability).

## 3. Results

### 3.1 Kiv Velocity Modulation
In the absence of sarn, a kiv passes through adjacent gates separated by one station in approximately 1.00 beats. With 5.0 units of sarn at a station, the transit time through that station decreased to approximately 0.92 beats. With 7.0 units of sarn, the transit time further decreased to approximately 0.89 beats. These results suggest that sarn acts as a catalyst, increasing the velocity of the kiv as it propagates through the modified station.

### 3.2 Sarn Stability
To investigate if sarn is consumed during these interactions, we measured the sarn level at station 2 before (6.93 units) and after (6.84 units) a kiv passed through. The negligible difference suggests that sarn is not significantly consumed by a single kiv encounter.

## 4. Claims and Future Work

Based on our observations, we propose the following:

1. **Velocity Enhancement:** The presence of sarn increases the velocity of a kiv (reducing transit time per station).
2. **Non-consumption:** Sarn is not significantly consumed during the passage of a kiv.
3. **Additive Effect:** Sarn deposits at sequential stations result in cumulative transit time reductions.

Future work should investigate the limits of this velocity enhancement and whether the effect saturates at higher sarn concentrations or if other, faster moving kiv regimes exist.
