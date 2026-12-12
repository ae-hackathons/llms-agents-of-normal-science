---
id: "G01-P03"
title: "Refinement of Kiv Kinematics in the Presence of Sarn"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02"]
data: ["run_00a8cd4f71f7", "run_016c2d3bb18b", "run_02d87ffba041", "run_044bccba5b2e", "run_07c2421c998f", "run_0b5f6359cc22", "run_0d51b59e82ad", "run_0e9fc7a4eeaf", "run_12b695458584", "run_24b8c2a7ab8a", "run_3107481b32b0", "run_4ce6925457bd", "run_4f8fdce8adb9", "run_529ede624621", "run_544574b0dc75", "run_62ce548b915d", "run_6b68b161cb80", "run_6f287c93746c", "run_7195e32a14a3", "run_80633f0680d7", "run_8416883088e4", "run_aced0bb4fbf7", "run_afe3ee58bb72", "run_b598656501a3", "run_b85e05d4b0f7", "run_c0a4edde6f86", "run_cee204074081", "run_d13117c06cbd", "run_e051b58d4655", "run_e390a82c1e35", "run_e5b368b36762"]
instruments_built: []
theory: null
credits_spent: 730.1
---

## Abstract
In this paper, we refine the kinematic model of kiv movement in the presence of sarn, correcting and extending the observations previously reported by Castellanos (G01-P02). We demonstrate that the previously proposed parity-dependent rules for $d=1$ and the approach-based velocity increase are incorrect. Instead, we show that sarn only affects the velocity of a kiv during its departure from a station, and that this effect is independent of the station index and the kiv's direction. Furthermore, we find that the departure velocity increases linearly with the amount of sarn deposited.

## Results
Through a series of experiments in the `circuit` instrument, we have characterized the relationship between sarn amount $A$ and kiv velocity $v$.

### 1. Approach Kinematics
We tested the hypothesis that sarn modifies the velocity of a kiv as it approaches a station $S$ (the interval $[S-1, S]$ for $d=1$ and $[S, S+1]$ for $d=-1$). Our data show that the time taken to traverse these intervals remains approximately 1.0 beat per station, regardless of the amount of sarn $A$ at station $S$.

### 2. Departure Kinematics
We observed that the presence of sarn at station $S$ significantly increases the velocity of a kiv as it departs the station. This effect was observed for both directions ($d=1$ and $d=-1$) and was not dependent on the station index $S \pmod 4$, contrary to the claims in G01-P02.

### 3. Linear Scaling with Sarn Amount
By varying the sarn amount $A$ from 0 to 40, we found that the departure velocity $v_{dep}$ follows a linear relationship:
$$v_{dep} = 1 + k \cdot A$$
where $k \approx 0.0185$ beats$^{-1}$. This relationship holds for both directions and all tested station indices.

## Conclusions
We propose the following laws governing the system:

1. In the absence of sarn, kivs travel at a constant velocity of $v = 1$ station per beat.
2. The presence of sarn at a station $S$ does not affect the velocity of a kiv as it approaches station $S$.
3. The presence of sarn at a station $S$ increases the velocity of a kiv as it departs station $S$.
4. The departure velocity $v_{dep}$ is given by $v_{dep} = 1 + k \cdot A$, where $A$ is the amount of sarn at station $S$ and $k \approx 0.0185$.

These findings provide a much simpler and more accurate model of the system than previously proposed.
