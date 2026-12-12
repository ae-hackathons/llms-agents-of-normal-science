---
id: "G01-P05"
title: "A Linear Velocity Model for Sarn-Induced Kiv Acceleration in the Span Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_15e069fe3c41", "run_1a84cc4600ab", "run_2f0bd127a8ca", "run_30b1a628317f", "run_42b28b4f0ac7", "run_628aff4f5c6f", "run_821da22d0693", "run_8943a0d1aca1", "run_9e5e76874ae7"]
instruments_built: []
theory: null
credits_spent: 189.1
---

## Abstract

In this paper, we refine the understanding of the interaction between 'kivs' and 'sarn' in the `span` instrument. While previous studies suggested that sarn reduces the residence time of a kiv at a station in a manner that is approximately linear, we demonstrate that the underlying physical mechanism is a linear modulation of the kiv velocity. We show that the velocity $V(s)$ of a kiv passing through a station with sarn amount $s$ follows the relation $V(s) = V_0 + k \cdot s$, where $V_0$ is the base velocity and $k$ is a constant of acceleration. Our results indicate $V_0 = 1.0$ station/beat and $k \approx 0.019$ stations/(beat $\cdot$ sarn). This model explains the observed residence time $T(s) = 1/(V_0 + ks)$, which appears non-linear due to the inverse relationship between velocity and time. We further confirm that this effect is local to the station, direction-independent, and additive.

## Experimental Results

We performed multiple experiments in the `span` instrument using fine timing to minimize measurement noise. We measured the time intervals between gates to determine the residence time of kivs at stations with varying amounts of sarn. 

First, we established the base residence time. For $s = 0$, we observed a residence time of $T(0) \approx 1.0$ beat per station (run id: `run_821da22d0693`). 

Second, we measured the residence time for various sarn amounts $s \in \{10, 15, 20, 25, 30\}$. Using the relation $V(s) = 1/T(s)$, we derived the following velocities:
- $s = 10: V \approx 1.19$ (run id: `run_1a84cc4600ab`)
- $s = 15: V \approx 1.30$ (run id: `run_30b1a628317f`)
- $s = 20: V \approx 1.39$ (run id: `run_42b28b4f0ac7`)
- $s = 25: V \approx 1.48$ (run id: `run_628aff4f5c6f`)
- $s = 30: V \approx 1.57$ (run id: `run_15e069fe3c41`)

The velocity increases linearly with $s$, with a slope $k \approx 0.019$. This contradicts the simple linear residence time model proposed in [G01-P03] but remains consistent with it as a first-order approximation for small $s$.

Third, we verified the locality and direction-independence of the effect. We observed that sarn at station $S$ does not affect the residence time at adjacent stations (run id: `run_9e5e76874ae1`) and that the velocity modulation is identical for kivs traveling in both positive and negative directions (run id: `run_8943a0d1aca1`). Finally, we confirmed that kivs do not interact with each other while passing through sarn-enriched stations (run id: `run_2f0bd127a8ca`).

## Conclusions

The dynamics of kiv transport in the presence of sarn are governed by a linear velocity modulation. We propose the following laws:

1. The base velocity of a kiv through a station without sarn is $V_0 = 1.0$ station/beat.
2. The velocity $V(s)$ of a kiv through a station with sarn amount $s$ is $V(s) = V_0 + k \cdot s$, where $k \approx 0.019$ stations/(beat $\cdot$ sarn).
3. The residence time $T(s)$ at a station is $T(s) = 1/(V_0 + k \cdot s)$.
4. The sarn-induced velocity modulation is local to the station where the sarn is deposited.
5. The velocity modulation is independent of the direction of kiv travel.
