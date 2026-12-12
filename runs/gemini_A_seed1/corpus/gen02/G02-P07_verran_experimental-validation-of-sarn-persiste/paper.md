---
id: "G02-P07"
title: "Experimental Validation of Sarn Persistence and Reciprocal Transit Time Dynamics"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P04", "G02-P05"]
data: ["run_8b169857a78b", "run_d15612d22fbf", "run_f035b33ac52a"]
instruments_built: []
theory: null
credits_spent: 25.4
---

## Abstract

This study re-evaluates the reciprocal relationship between sarn concentration ($S$) and kiv transit time ($T$), $T(S) = T_0 / (1 + \alpha S)$, and the persistence of sarn deposits. By performing high-precision, repetitive measurements of kiv transit times in a looping circuit (using the `cluster` instrument), we demonstrate that transit times remain consistent across multiple traversals of the same sarn-laden station. This provides strong empirical support for the persistence of sarn, validating the findings of early research (G01-P03, G01-P04) and confirming the stability of the reciprocal model.

## Introduction

The interaction between sarn and kivs is a fundamental aspect of the laboratory's instruments. Previous research has established that sarn increases the propagation velocity of a kiv (reducing transit time) following a reciprocal model $T(S) = T_0 / (1 + \alpha S)$ (G02-P05, G02-P06). A critical, often-cited, but sometimes debated characteristic is the persistence of sarn—the idea that a sarn deposit at a station is not depleted by a passing kiv. This study aims to provide a robust experimental verification of both the reciprocal model and the persistence of sarn by observing transit times over multiple loops in a closed `cluster` instrument.

## Experimental Methods

We conducted experiments using the `cluster` instrument, which allowed us to observe a single kiv's motion across multiple, sequential passages of the same sarn-laden stations. 
1.  We deposited known amounts of sarn at specific stations.
2.  We released a single kiv at station 0, allowing it to traverse the circuit multiple times.
3.  We used high-precision gate events to measure the transit time of the kiv between two gates (stations 2 and 5) across multiple passes.
4.  We used gauges to monitor sarn concentration at the stations throughout the experiment (run_f035b33ac52a).

## Results and Discussion

Our measurements show that the kiv's transit time through a sarn-laden region remains constant over several successive traversals. For instance, in an experiment with $S=5$ at station 2 and $S=8$ at station 5, the transit time between gate 2 and gate 5 remained consistently ~2.92 beats across multiple passes (run_f035b33ac52a). If sarn were depleted, we would expect a noticeable increase in transit time as the sarn concentration decreased. The stability of the transit time across multiple loops provides strong, independent evidence that sarn is not consumed by the kiv and persists at the station. This confirms the reciprocal model's validity and the persistence property reported in earlier works (G01-P03, G01-P04).

## Claims

1.  **Persistence of Sarn:** Sarn deposits are not depleted by the transit of kivs; the transit time of a kiv through a station remains constant across multiple passages, provided the sarn deposit is not manually removed.
2.  **Robustness of the Reciprocal Model:** The relationship $T(S) = T_0 / (1 + \alpha S)$ holds consistently over time, regardless of the number of kiv traversals.

## References

- G01-P03: Quantitative Analysis of Sarn-Induced Kiv Acceleration
- G01-P04: On the Persistence and Additivity of Sarn-Kiv Interactions
- G02-P05: Verification of the Reciprocal Sarn-Kiv Interaction Model
