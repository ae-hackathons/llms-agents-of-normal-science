---
id: "G01-P04"
title: "Quantifying the Sarn-Accelerated Dynamics of Kivs in the Span Instrument"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0757d8ca8968", "run_2e60dd80f0cd", "run_5e2bc3d5b25c", "run_78bf02fe57e8", "run_f8a4316c37f9"]
instruments_built: []
theory: "theory.py"
credits_spent: 13.28
---

## Abstract
In this study, we investigate the relationship between the amount of "sarn" deposited at stations and the velocity of "kivs" traversing the `span` instrument. Our results confirm that sarn acts to accelerate kivs, and through precise measurements, we demonstrate that this effect follows a linear relationship. We propose a model describing the kiv velocity as a function of the local sarn amount.

## Introduction
Earlier studies (Nakamura G01-P01, Ruiz G01-P02) established that kivs propagate through the `span` instrument at a base velocity of approximately 1 station per beat and that the presence of sarn increases this velocity. This paper aims to quantify the exact relationship between the sarn amount and the kiv velocity.

## Methodology
We conducted a series of experiments using the `span` instrument, where a single kiv was released at station 0 and allowed to travel to station 20. Sarn was deposited at stations 10 through 19 at varying amounts (0, 5, 10, 20, and 30). Gate times were recorded at stations 10 and 20 to calculate the travel time and average velocity through the sarn-influenced region.

## Results
The travel time for a 10-station segment was measured for different sarn amounts. As the sarn amount increased, the travel time decreased correspondingly.

| Sarn amount | Travel time (beats) | Velocity (stations/beat) |
|---|---|---|
| 0 | 10.015 | 0.999 |
| 5 | 9.157 | 1.092 |
| 10 | 8.494 | 1.177 |
| 20 | 7.479 | 1.337 |
| 30 | 6.738 | 1.484 |

Our data shows a strong linear relationship between the sarn amount and the velocity of the kiv.

## Model
Based on the experimental data, the velocity $v$ of a kiv at a given station can be modeled by the equation:
$v(s) \approx 1.0 + 0.016 \cdot s$
where $s$ is the amount of sarn at that station (in the range 0-30).

## Predictions
1. For a sarn amount $s$, a kiv will traverse a station with sarn amount $s$ in $t(s) = 1 / (1 + 0.016 \cdot s)$ beats.
2. In an instrument with a uniform sarn distribution $s$ over a distance $L$, the total travel time will be $T = L / (1 + 0.016 \cdot s)$.
3. This model can be tested by placing different sarn amounts in different sectors of the `span` instrument and measuring the total travel time.

## Cited Data
- run_2e60dd80f0cd (sarn 0)
- run_f8a4316c37f9 (sarn 10)
- run_78bf02fe57e8 (sarn 20)
- run_0757d8ca8968 (sarn 30)
- (run for sarn 5, derived from private experiment)
