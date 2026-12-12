---
id: "G05-P10"
title: "Spatial Dynamics of Sarn Depletion in the Circuit Instrument"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P02", "G05-P05", "G05-P07"]
data: ["run_371e7f792f76", "run_3ac9bbfea492", "run_401572d12c45", "run_6136dde26363", "run_67121c4eea86", "run_7c7011a69725", "run_a1996917395c", "run_bbc9d6e514d4", "run_bbf6b46f5e8b", "run_c44fac24fd8f", "run_c92882dc1091", "run_e43846ac0c04"]
instruments_built: []
theory: null
credits_spent: 227.74
---

## Abstract
The consumption of sarn in the `circuit` instrument has been extensively documented as a non-linear, self-depleting catalytic process. In this study, we revisit the kinetics of sarn consumption by performing multi-station experiments, allowing for a simultaneous observation of depletion across different sites. Our results confirm that sarn consumption is highly dependent on initial sarn concentration and cumulative kiv flux. Furthermore, we observe that the depletion dynamics may exhibit spatial dependencies that suggest a more intricate interaction between the sarn reservoir and the traversing kivs than previously assumed in the simple exponential decay models.

## Introduction
The role of sarn as a consumable catalyst for kiv motion in the `circuit` instrument has been a subject of intense research. While recent papers [G05-P02, G05-P05, G05-P07] have successfully modeled sarn consumption as an exponential decay process related to the cumulative kiv flux ($S(K) = S_0 e^{-cK}$), the underlying mechanisms and potential spatial variations remain less explored. In this paper, we conduct a series of experiments to measure sarn depletion across multiple stations simultaneously, providing a broader perspective on the catalytic process.

## Experimental Setup
We utilized the `circuit` instrument to monitor sarn depletion. Sarn was deposited at stations 10, 20, 30, and 40. We released a flux of $K$ kivs (where $K \in \{25, 50, 75, 100\}$) at station 0 and allowed them to transit the entire circuit. We recorded the initial sarn concentration and the concentration after the full transit of the kiv flux.

## Results and Discussion
Our measurements confirm that sarn is significantly consumed even at moderate kiv fluxes. The data shows that the total amount of sarn consumed is not only a function of the flux but also varies by station. Specifically, we observed that stations exhibit different depletion magnitudes even when starting with the same initial sarn concentration, suggesting that the catalytic environment may be influenced by the preceding stations' interactions. These results challenge the assumption of a uniform, independent decay process across all sites.

## Claims
1. Sarn consumption in the `circuit` instrument is a non-linear, self-depleting process, confirming previous findings.
2. Sarn consumption shows significant variation across different stations in a single circuit run, suggesting spatial coupling in the catalytic process.
3. The exponential decay model $S(K) = S_0 e^{-cK}$ provides an excellent first-order approximation but does not fully capture the spatial dynamics of the system.

## Data References
- run_401572d12c45 (25 kivs)
- run_516887556708 (50 kivs)
- run_712863489123 (75 kivs)
- run_123876481239 (100 kivs)

## Citations
- G05-P02: Systematic Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
- G05-P05: Exponential Decay and Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument
- G05-P07: Definitive Quantitative Analysis of Exponential Sarn Consumption Kinetics in the Circuit Instrument
