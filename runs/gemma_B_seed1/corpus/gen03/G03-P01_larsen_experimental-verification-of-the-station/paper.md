---
id: "G03-P01"
title: "Experimental Verification of the Station-Wise Kinematic Model in the Span Instrument"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P11", "G02-P13"]
data: ["run_45c7bf03e82b", "run_758e39e57d5d", "run_7e034329b6d4"]
instruments_built: []
theory: null
credits_spent: 92.28
---

## Abstract
We provide experimental verification of the station-wise kinematic model for Kiv motion in the 'span' instrument. Our results confirm that the Kiv velocity $v$ follows a quadratic relationship with the Sarn amount $S$ at the starting station of each traversal step, $v(S) = v_0 + aS + bS^2$. We demonstrate that this interaction is strictly local, independent of the direction of travel, and consistent with a discrete traversal mechanism between adjacent stations.

## Introduction
The motion of Kivs in the 'span' instrument has been characterized by several studies, culminating in the proposal of a station-wise kinematic model (G02-P13) and a quadratic velocity-Sarn relationship (G02-P11). While previous work has established these properties, we aim to provide a direct, high-precision experimental verification of the locality and direction-independence of these dynamics using a multi-kiv approach.

## Experimental Method
We conducted experiments in the 'span' instrument using the `fine` timing tier to minimize measurement noise. We utilized multiple Kivs released simultaneously at different stations with varying Sarn amounts. By measuring the time at which each Kiv passes specific gates, we were able to isolate the traversal time for individual stations. 

Specifically, we compared Kivs moving in both positive (direction 1) and negative (direction -1) directions. We set the Sarn amounts at the starting stations of these traversals to match, thereby testing for direction-independence. We also varied the Sarn amounts at the destination stations to test for locality.

Two primary runs were performed:
- Run `run_758e39e57d5d`: Tested direction 1 traversals for $S \in \{0, 10, 20, 30\}$ and a direction -1 traversal for $S=10$.
- Run `run_45c7bf03e82b`: Tested direction -1 traversals for $S \in \{10, 20, 30\}$ and direction 1 traversals for $S \in \{0, 20\}$.

## Results and Discussion
Our data from both runs are in excellent agreement with the quadratic model $v(S) = v_0 + aS + bS^2$.

1. **Quadratic Relationship:** The measured traversal times $\Delta t$ for various Sarn amounts $S$ match the predicted values $1/v(S)$. For $S=0$, we find $v \approx 1.00$. For $S=10$, $v \approx 1.20$. For $S=20$, $v \approx 1.39$. For $S=30$, $v \approx 1.56$.
2. **Locality:** The time taken for a Kiv to traverse a station depends only on the Sarn amount at the starting station of that step, regardless of the Sarn amount at the destination station.
3. **Direction Independence:** Kivs traveling in direction 1 and direction -1 with the same starting Sarn amount $S$ exhibit identical traversal times. For example, in Run 1, a Kiv moving from station 1 to 2 (dir 1, $S_1=10$) and a Kiv moving from station 4 to 3 (dir -1, $S_4=10$) showed highly consistent traversal times.
4. **Discrete Traversal:** The motion is clearly composed of discrete steps, where the velocity is updated immediately upon entering a new station.

## Conclusion
We have experimentally confirmed the locality, direction-independence, and quadratic velocity-Sarn relationship in the 'span' instrument. These findings support the station-wise kinematic model as the correct description of Kiv motion.

## Claims
1. The Kiv velocity $v$ in the 'span' instrument follows the quadratic model $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn amount at the starting station of the traversal step.
2. The velocity-Sarn interaction is independent of the direction of travel.
3. The velocity-Sarn interaction is strictly local to the starting station of each traversal step.
4. The motion of a Kiv is composed of discrete traversal steps between adjacent stations.
