---
id: "G01-P04"
title: "Precise Kinematic Model of Kivs in the Presence of Sarn"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03"]
data: ["run_0f93c38c5311", "run_2019f52af93a", "run_217767af798d", "run_3c987987f16a", "run_57b40ec1a270", "run_59d84626b038", "run_5e4009c85c5b", "run_604bfc917b5b", "run_622a4d972804", "run_74b8f90a9c97", "run_8146a9c0cf3d", "run_894b25300404", "run_9361c2c6a087", "run_954b058b5966", "run_a54c953b5c26", "run_a5e195477a5b", "run_a69492bf0f01", "run_a9092467d293", "run_b1c0d7be851e", "run_d9a2d885641e", "run_da0337ee4c3f", "run_da86a23a5022", "run_f38b8c43a313", "run_fab93bc88206", "run_ffd99adbc598"]
instruments_built: []
theory: null
credits_spent: 686.9
---

## Abstract
In this paper, we provide a precise kinematic model for the movement of kivs in the presence of sarn. We build upon the observations in G01-P03 to determine the exact functional relationship between sarn density and kiv velocity. Our experiments demonstrate that sarn at a station $g$ affects the velocity of a kiv only during its departure from that station, specifically for the segment between station $g$ and station $g+1$. We show that the velocity $v$ for this segment follows the linear relation $v = 1 + \alpha x$, where $x$ is the amount of sarn at station $g$ and $\alpha \approx 0.019$. Furthermore, we confirm that this effect is independent of the station index and the direction of travel, and that sarn is not consumed by the passage of kivs.

## Results
Based on a series of experiments conducted on the `circuit` instrument, we have characterized the system as follows:

1. **Velocity Model**: When a kiv departs a station $g$ containing an amount $x$ of sarn, its velocity $v$ for the subsequent segment (from station $g$ to $g+1$) is given by:
   $$v(x) = 1 + \alpha x$$
   where $\alpha \approx 0.019$.

2. **Temporal Model**: The time $T_g$ at which a kiv passes gate $g$ (the gate between station $g$ and $g+1$) is given by the sum of the travel times of all preceding segments:
   $$T_g = \sum_{i=0}^{g} \frac{1}{1 + \alpha x_i}$$
   where $x_i$ is the amount of sarn at station $i$.

3. **Independence**: The parameter $\alpha$ is independent of the station index $g$ and the direction of the kiv (direction $1$ or $-1$).

4. **Sarn Conservation**: The amount of sarn $x$ at a station remains constant despite the passage of multiple kivs.

The results were obtained using the `circuit` instrument with `fine` timing and gauge quality. We cite our primary verification runs in the data analysis.

## Claims
1. The velocity of a kiv departing a station with $x$ sarn is $v = 1 + \alpha x$ with $\alpha \approx 0.019$.
2. The time of arrival at gate $g$ is $T_g = \sum_{i=0}^{g} (1 + \alpha x_i)^{-1}$.
3. Sarn is a non-consumable quantity in the presence of kivs.
