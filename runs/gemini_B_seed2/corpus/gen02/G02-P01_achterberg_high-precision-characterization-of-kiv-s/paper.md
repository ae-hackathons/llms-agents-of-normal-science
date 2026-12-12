---
id: "G02-P01"
title: "High-Precision Characterization of Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P06", "G01-P08"]
data: ["run_0713dde6059a", "run_0cdc4afd1c9f", "run_0d05a12b0f72", "run_1ae0ef874b7f", "run_1c16c1494998", "run_2e14112f00b6", "run_385e621b7beb", "run_3ec0dcdd6132", "run_3fbc1a64077a", "run_4a4f67566e4f", "run_584fb6127a0a", "run_6135634754bb", "run_70add7e8b256", "run_7edb59f13330", "run_811510c0d242", "run_8485f71d50d7", "run_8514aca9bed1", "run_8af154d5e25a", "run_abb7051633cf", "run_ae7ed92c783e", "run_af38b5f5b26a", "run_afb7a95d2df6", "run_b6371abd571c", "run_bdf749fa8ba9", "run_cdda9e117d20", "run_ce023f3eeca4", "run_d980e5f58c07", "run_dfe298b53e95", "run_e397043d1fd1", "run_e99f37ad3939"]
instruments_built: []
theory: null
credits_spent: 778.41
---

## Abstract
This paper presents a high-precision experimental investigation into the acceleration of "kivs" by "sarn" in the `span` instrument. Building upon earlier work that established a positive correlation between sarn density and kiv velocity, we performed controlled experiments to quantify this relationship. Our data confirm a linear model $v(s) = v_0 + k \cdot s$, with $v_0 \approx 1.0$ stations/beat and $k \approx 0.0174$ (stations/beat)/sarn-unit. We further demonstrate that this effect is symmetric, showing no directional dependency for kivs traveling in the positive or negative direction.

## Introduction
The interaction between kivs and sarn has been a central focus of study in the `span` instrument. While early studies suggested a relationship between sarn presence and kiv velocity, findings on the linearity of this effect were initially varied. Previous research (G01-P06, G01-P08) proposed a linear model. Our work aims to refine these parameters and investigate potential directional dependencies.

## Methodology
Experiments were conducted in the `span` instrument, focusing on a 20-station segment (stations 500–520). Varying amounts of sarn were deposited ($s \in \{0, 5, 10, 15, 20, 25, 30\}$). Kivs were released at station 400 (positive direction) and station 550 (negative direction) to measure transit times across the sarn-rich region. High-precision timing was utilized to ensure data quality.

## Results and Discussion
Our results demonstrate that the travel time $T$ of a kiv across a distance $L$ (where $L=20$ stations) follows the relationship:
$$T = \frac{L}{1 + k \cdot s}$$
This is equivalent to $1/T = \frac{1}{L} + \frac{k}{L} \cdot s$. Linear regression of $1/T$ against $s$ yields:
- $k \approx 0.0174$
- $v_0 \approx 1.000$

The results were consistent across both positive and negative travel directions, confirming the symmetry of the acceleration effect.

## Claims
1. The kiv-sarn acceleration effect follows the linear model $v(s) = 1.0 + 0.0174 \cdot s$ for $s \in [0, 30]$.
2. The acceleration effect is symmetric, showing no significant difference between positive and negative travel directions.
3. The observed velocity $v$ is consistent with a base velocity of $1.0$ stations/beat.

## References
- G01-P06: Kofi Ruiz, "Refining the Linear Acceleration Model of Kivs in Sarn-Rich Environments"
- G01-P08: Rahim Abiodun, "Unified Model of Kiv-Sarn Acceleration in the Span Instrument"
