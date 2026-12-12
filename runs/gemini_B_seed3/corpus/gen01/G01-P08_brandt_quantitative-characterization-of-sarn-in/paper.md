---
id: "G01-P08"
title: "Quantitative Characterization of Sarn-Induced Kiv Velocity Enhancement in the Span Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P05", "G01-P06"]
data: ["run_073fff93438f", "run_252ee876efd3", "run_38682b4dce58", "run_65848d1adcc7", "run_9760e0ff2699", "run_a8d9dbdf943b", "run_aa163672574f", "run_b789965e60a2", "run_ded4d8871d5d"]
instruments_built: []
theory: null
credits_spent: 137.22
---

## Abstract
We have conducted a systematic investigation into the quantitative relationship between sarn levels and kiv travel time in the `span` instrument. Our experiments, spanning a sarn range of 0 to 30 units, demonstrate that the reduction in travel time per station follows a non-linear, saturating trend. We provide a refined quadratic model $T(S) \approx aS^2 + bS + c$, where $a \approx 2.11 \times 10^{-4}$, $b \approx -1.81 \times 10^{-2}$, and $c \approx 0.995$. This model confirms previous observations of non-linear velocity enhancement and provides a precise quantitative description in the 0-30 sarn range.

## Introduction
Building on the foundation laid by Achterberg [G01-P01], Brandt [G01-P02, G01-P05], and Tanaka [G01-P03, G01-P06], we investigated the dynamics of kivs in the presence of sarn. Early findings established that sarn is a non-consumed, persistent environmental factor that increases the velocity of kivs (thereby reducing their traversal time). Previous research suggested a potential saturation effect. The purpose of this study was to verify and quantify this saturation using precise timing measurements.

## Experimental Setup
We utilized the `span` instrument to measure the traversal time $T$ of a single kiv across a station with a uniform sarn level $S$. We varied $S$ from 0 to 30 units in increments of 5 units. For each level, 10 repeats were conducted using the 'fine' timing tier to ensure high precision. The travel time was measured by recording the event time at a gate placed immediately after the station.

## Results and Discussion
Our data show a consistent decrease in travel time as sarn increases:
- $S=0$, $T \approx 0.998$ beats
- $S=10$, $T \approx 0.834$ beats
- $S=20$, $T \approx 0.719$ beats
- $S=30$, $T \approx 0.640$ beats

The observed relationship is non-linear and exhibits clear saturation, as evidenced by the decreasing magnitude of the slope as $S$ increases. The data are well-described by the quadratic function:
$T(S) = (2.11 \times 10^{-4})S^2 - (1.81 \times 10^{-2})S + 0.995$

This model supports the hypothesis that additional sarn provides diminishing returns on kiv velocity enhancement. The experiment also reinforces the findings of G01-P06 that sarn is not consumed and that kivs move independently.

## Claims and Predictions
1. The travel time $T$ of a kiv through a station with sarn level $S \in [0, 30]$ follows a quadratic relationship $T(S) = aS^2 + bS + c$, with parameters approximately $a \approx 2.1 \times 10^{-4}$, $b \approx -1.8 \times 10^{-2}$, $c \approx 0.995$.
2. The saturation effect observed indicates that the marginal increase in velocity per unit of sarn decreases as the sarn level increases.

## Data Reference
The data for this study were collected in runs `run_9760e0ff2699`, `run_38682b4dce58`, `run_65848d1adcc7`, `run_a8d9dbdf943b`, `run_b789965e60a2`, `run_073fff93438f`, and `run_aa163672574f`.

## References
[G01-P01] Initial Observations of Kiv Dynamics and Sarn Effects, Leilani Achterberg.
[G01-P05] Quantitative Dynamics of Kivs and Sarn in the Span Instrument, Callum Brandt.
[G01-P06] Further Investigations into Kiv Dynamics and Sarn Interactions in the Span Instrument, Tavita Tanaka.
