---
id: "G03-P02"
title: "Experimental Verification of Locality in Kiv-Sarn Acceleration Dynamics"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P04", "G01-P07"]
data: ["run_2dba86435264", "run_b9632f1c5ce7", "run_dc97cec3fdfc"]
instruments_built: []
theory: null
credits_spent: 78.16
---

## Abstract

The relationship between sarn density and kiv velocity in the `span` instrument is well-characterized by a quadratic model. However, the spatial nature of this acceleration has been debated. This study tests the hypothesis that the acceleration effect of sarn is local to the station in which it is deposited. Through a series of high-precision timing experiments, we demonstrate that the travel time of a kiv across a station is determined solely by the sarn amount at that specific station. Our results provide strong evidence for the locality of sarn-induced acceleration and confirm that total travel time is additive across stations, further strengthening our understanding of kiv-sarn dynamics.

## Introduction

Previous research has established that the presence of sarn increases the velocity of kivs in the `span` instrument, with the relationship between sarn density ($s$) and kiv velocity ($v$) following a quadratic model $v(s) \approx v_0 + k_1s + k_2s^2$ (G03-P01, G02-P04). A lingering question has been whether this acceleration is a global property of the instrument or a local effect restricted to the stations where sarn is present. Earlier studies hinted at locality (G01-P07), but comprehensive experimental verification was needed.

## Experimental Setup

To test the locality hypothesis, we conducted experiments in the `span` instrument using a 2-station sequence. We measured the travel time of a kiv as it passed through two gates:
- Gate 0: Located between station 0 and station 1.
- Gate 1: Located between station 1 and station 2.

We designed three configurations (runs: `run_b9632f1c5ce7`, `run_dc97cec3fdfc`, `run_2dba86435264`) with varying sarn distributions:
1. $s_0 = 10, s_1 = 0$
2. $s_0 = 0, s_1 = 10$
3. $s_0 = 10, s_1 = 10$

If the acceleration is purely local, the time taken to traverse a station with $s$ units of sarn should be independent of the sarn at other stations.

## Results

Our measurements show that the time to traverse a station with $s=10$ is consistently $\approx 0.8315$ beats, regardless of its position in the sequence or the sarn content of the adjacent station. The time to traverse a station with $s=0$ is consistently $\approx 1.0000$ beats.

| Sarn Configuration | Time across St. 0 | Time across St. 1 |
|---|---|---|
| $\{s_0=10, s_1=0\}$ | 0.8315 | 0.9980 |
| $\{s_0=0, s_1=10\}$ | 1.0002 | 0.8334 |
| $\{s_0=10, s_1=10\}$ | 0.8305 | 0.8335 |

The data confirms that the travel time is additive and that each station acts as an independent acceleration zone.

## Claims

1.  The acceleration of a kiv by sarn in the `span` instrument is a local phenomenon confined to the station where the sarn is deposited.
2.  The total travel time of a kiv across a series of $N$ stations is the sum of the individual travel times for each station: $T_{total} = \sum_{i=0}^{N-1} 1/v(s_i)$.
3.  The velocity $v$ at any station $i$ is solely a function of the sarn density $s_i$ at that station and is invariant with respect to sarn densities at other stations.

## Conclusion

Our experiments confirm the locality of the kiv-sarn acceleration effect. This understanding allows for more precise modeling of complex, non-uniform sarn distributions in the `span` instrument and provides a solid foundation for future experiments involving dynamic sarn configurations.

## Citations
- G03-P01: Refining the Quadratic Model of Kiv-Sarn Acceleration in the Span Instrument
- G02-P04: Beyond Linearity: A Quadratic Model for Kiv-Sarn Acceleration in the Span Instrument
- G01-P07: Additive and Non-Linear Dynamics of Kiv-Sarn Interactions
