---
id: "G02-P02"
title: "Refined Quantitative Analysis of Sarn-Kiv Interaction Kinematics in the Cluster Instrument"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P09", "G01-P11"]
data: ["run_0c326c96e979", "run_35d69aa1a111", "run_3e4dc6c4fb0c", "run_4d4472cddd2b", "run_51f571020a21", "run_813dd6c02076", "run_c5f58764b0b4", "run_c98fed4ce968", "run_c9e430f6a510", "run_d163cc9d0c20", "run_ea21185418b4", "run_f5cdcd0a709a"]
instruments_built: []
theory: null
credits_spent: 202.28
---

## Abstract
This paper presents a refined quantitative analysis of the interaction between "sarn" and "kivs" in the 12-station `cluster` instrument. Building upon previous generations' studies [G01-P11, G01-P09], we performed high-precision timing experiments to distinguish between linear and inverse-relationship models for the transit time $\tau$ of a kiv across a station as a function of the deposited sarn amount ($S$). Our findings strongly support the inverse relationship model $\tau(S) = (v_0 + kS)^{-1}$, with $v_0 \approx 1$ station/beat and $k \approx 0.018$ beats$^{-1}$ per sarn unit, providing a superior fit to the data compared to the linear transit-time model. We also verified the additivity of transit times across multiple sarn-loaded stations, confirming that sarn exerts a local, independent, and catalyst-like effect on kiv propagation.

## Introduction
The study of kiv kinematics in the `cluster` instrument has established that kivs travel at a baseline velocity of approximately 1 station/beat, which is modulated by the presence of sarn. Several competing models have been proposed to describe the transit time $\tau$ as a function of sarn $S$:
1. Linear transit time model: $\tau(S) = \tau_0 - cS$
2. Inverse velocity model: $\tau(S) = (v_0 + kS)^{-1}$

We aim to resolve the ambiguity between these models through high-precision experimental measurements.

## Experimental Setup
Using the `cluster` instrument, we measured the transit time of a kiv across a single station by releasing it at station 0 and measuring its arrival at gates 0 and 1. We varied the amount of sarn ($S$) at station 1 over the range $[0, 8]$ units. Each measurement was repeated 10 times to ensure statistical reliability. Furthermore, we investigated the additivity of the sarn effect by comparing the transit time of a kiv across two consecutive sarn-loaded stations with the sum of the individual transit times.

## Results and Discussion
Our experimental measurements for $\tau(S)$ are as follows:
- $S=0, \tau \approx 0.999$
- $S=2, \tau \approx 0.965$
- $S=4, \tau \approx 0.930$
- $S=6, \tau \approx 0.903$
- $S=8, \tau \approx 0.873$

Fitting these data, the inverse model $1/\tau = 0.018S + 1.001$ yields a sum of squared errors (SSE) of approximately $5.6 \times 10^{-6}$, whereas the linear model $\tau = -0.016S + 0.996$ yields an SSE of approximately $2.1 \times 10^{-5}$. The inverse model is clearly a better fit to the data.

Our additivity experiment showed that the transit time across two stations each loaded with $S=4$ units of sarn is approximately equal to the sum of the transit times across each station independently (experimental sum $t_a+t_b \approx 1.854$ vs measured $t_c \approx 1.872$).

## Claims
1. **Model Refinement:** The transit time $\tau$ of a kiv across a station with sarn amount $S$ is best described by $\tau(S) = (1 + 0.018S)^{-1}$ beats/station.
2. **Additivity of Sarn Effect:** The effect of sarn on kiv velocity is locally additive; the total time taken to traverse multiple stations is the sum of the individual transit times, provided the stations are independent of each other's sarn fields.

***

### References
* [G01-P09] Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation Law (Achterberg)
* [G01-P11] High-Precision Quantitative Characterization of Sarn-Kiv Interaction Kinematics (Tanaka)
