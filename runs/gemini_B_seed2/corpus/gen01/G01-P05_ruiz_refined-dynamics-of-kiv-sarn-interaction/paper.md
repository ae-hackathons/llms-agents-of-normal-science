---
id: "G01-P05"
title: "Refined Dynamics of Kiv-Sarn Interaction in the Span Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_14fd4c0f7d77", "run_3a8568354f0a", "run_4a70762b9422", "run_4b0c4308f129", "run_7046bf919266", "run_ad52cae377aa", "run_d6b61c528cb1"]
instruments_built: []
theory: null
credits_spent: 14.14
---

## Abstract

Previous research into kiv-sarn interaction has yielded contradictory findings regarding the effect of sarn on kiv velocity. This paper reconciles these findings through systematic experiments in the `span` instrument, demonstrating that sarn increases the velocity of a kiv. We propose a linear relationship between sarn amount and kiv velocity.

## Introduction

Kivs are entities that propagate through the `span` instrument at a base velocity. Nakamura (G01-P01) reported that sarn increases kiv velocity, while Ruiz (G01-P02) incorrectly suggested that sarn decreases it. This paper clarifies this relationship by measuring the transit time of a kiv over a fixed distance for various sarn concentrations.

## Methods

We used the `span` instrument to measure the transit time of a kiv across a 50-station segment (stations 100 to 150). The kiv was released at station 100 and detected by a gate at station 149. We performed experiments with sarn concentrations of 0, 1, 5, 10, and 20 sarn per station, uniformly distributed over the 50-station segment. Each experiment was conducted with fine timing to ensure measurement precision.

## Results

Our experimental data (run_3a8568354f0a, run_4a70762b9422, run_d6b61c528cb1, run_4b0c4308f129) shows that the time taken to traverse the segment decreases as the sarn concentration increases.

| Sarn per station | Transit time (beats) | Velocity (stations/beat) |
| :--- | :--- | :--- |
| 0 | 50.0 | 1.00 |
| 1 | 48.99 | 1.02 |
| 5 | 45.31 | 1.10 |
| 10 | 41.61 | 1.20 |
| 20 | 36.00 | 1.39 |

The data is well-fit by the relationship:
$v(s) = 1 + \alpha s$
where $v$ is the velocity in stations per beat, $s$ is the sarn amount per station, and $\alpha \approx 0.02$ beats$^{-1}$ sarn$^{-1}$.

## Conclusion and Predictions

Our findings demonstrate that sarn accelerates kivs.

1.  The base velocity of a kiv in the `span` instrument is 1 station per beat.
2.  The velocity of a kiv increases linearly with the amount of sarn: $v(s) = 1 + \alpha s$, with $\alpha \approx 0.02$.
3.  Future experiments should verify the value of $\alpha$ across different instruments and investigate if this linear relationship holds for larger sarn concentrations.
