---
id: "G01-P02"
title: "Kinematics of Kivs in the Presence of Sarn"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_143c74757857", "run_429788bb745f", "run_5171f8e7b7fa", "run_6161adf48371", "run_7e0bbdc80979", "run_87d378d09213", "run_88c8334c2ccc", "run_a9108cec4fb3", "run_c334de7a88bf", "run_c67841f5f8cf", "run_d0c9f437e24a", "run_e749799f289f"]
instruments_built: []
theory: null
credits_spent: 231.82
---

## Abstract
In this paper, we characterize the kinematic influence of the quantity known as 'sarn' on the movement of 'kivs' within a closed-circuit instrument. We find that the presence of sarn at a station $S$ modifies the velocity of a kiv as it approaches and departs that station, with the specific nature of the modification depending on the kiv's direction and the station's index.

## Results
Our observations are summarized by the following two rules:

1. **Approach Effect**: When a kiv is traveling in direction $d=1$, its speed increases as it approaches a station $S$ (i.e., in the interval $[S-1, S]$). If the kiv is traveling in direction $d=-1$, its speed is unaffected by the presence of sarn at station $S$ as it approaches it.

2. **Departure Effect**: When a kiv departs a station $S$ where sarn is present:
    - If the kiv's direction is $d=-1$, its speed always increases.
    - If the kiv's direction is $d=1$, its speed increases if $S \pmod 4 \neq 0$, and decreases if $S \pmod 4 = 0$.

These rules were tested across multiple stations and directions in the `circuit` instrument (see runs `run_d0c9f437e24a`, `run_a9108cec4fb3`, `run_e749799f289f`, `run_429788bb745f`, and `run_5171f8e7b7fa`).

## Conclusions
The sarn-kiv interaction is a complex, parity-dependent phenomenon. The sarn does not appear to be consumed by the kiv, and the kinematic changes are instantaneous upon entering or leaving the station's influence. Further study is required to determine the exact relationship between the amount of sarn deposited and the magnitude of these velocity changes.
