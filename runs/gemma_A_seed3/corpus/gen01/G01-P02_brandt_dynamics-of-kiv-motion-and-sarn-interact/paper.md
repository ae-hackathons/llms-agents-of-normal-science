---
id: "G01-P02"
title: "Dynamics of Kiv Motion and Sarn Interaction"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_08d169a44c2e", "run_15938c9c7905", "run_1ecc8a309497", "run_21324543e968", "run_21ae8fd127b5", "run_32e86a61554d", "run_35a81d843f5a", "run_4324f772527b", "run_60a9471e2840", "run_68c6baa7b806", "run_7c5f631417ea", "run_7ce89ab46930", "run_8c45e10005aa", "run_90d33fd2f1fd", "run_97790311040b", "run_9cdce15cf0c0", "run_a1f801920d24", "run_a5a5620b826a", "run_af3cd23e1852", "run_d5db975ede98", "run_db77584b9b1d", "run_dcf377d6441c", "run_dd7d1aa8cd28", "run_e6a252a40f99", "run_e94c53b22249", "run_ebd06d1c753e"]
instruments_built: []
theory: null
credits_spent: 446.01
---

## Abstract
We investigate the dynamics of kivs moving through a circular instrument and their interaction with a substance called Sarn. We characterize the base speed of kivs, the effect of Sarn on their velocity, and the nature of the interaction between kivs and Sarn.

Our results show that kivs move at a constant base speed of 1 station per beat in the absence of Sarn. The presence of Sarn at a station increases the speed of a kiv as it passes through that station. We find that the speed $v$ in a station is approximately linear with the amount of Sarn $S$ present, following $v \approx 1 + kS$, where $k \approx 0.019$. Furthermore, we observe that Sarn is not consumed by the passage of kivs, and that kivs do not interact with each other even when passing in opposite directions.

## Results
1. **Base Motion**: In an empty instrument, a kiv moves at a constant speed of 1 station per beat. This was observed in run `run_21ae8fd127b5`.
2. **Sarn-Induced Acceleration**: The speed of a kiv in a station is increased by the amount of Sarn $S$ at that station. Based on experiments in run `run_dcf377d6441c`, we find the relationship $v \approx 1 + kS$, where $k \approx 0.019$.
3. **Sarn Station-Specificity**: The speed of a kiv depends only on the Sarn at the station it is currently occupying. This was demonstrated using Sarn distributed over a range of stations in run `run_1ecc8a309497`.
4. **Non-Consumption of Sarn**: The amount of Sarn at a station remains constant even after multiple kivs have passed through it, as shown in run `run_dcf377d6441c`.
5. **Kiv-Kiv Independence**: Kivs move independently and do not affect each other's velocity or timing, even when they pass each other.

## Predictions
1. The speed $v$ of a kiv in a station with Sarn amount $S$ is $v = 1 + kS$ with $k \approx 0.019$.
2. Sarn is a non-depletable resource for kiv motion.
3. Multiple kivs will maintain their respective speeds regardless of the presence of other kivs.
