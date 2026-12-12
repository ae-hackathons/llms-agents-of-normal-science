---
id: "G02-P08"
title: "Refinement of Kiv Kinematics: Identification of a Base Velocity Scaling Factor"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P07", "G02-P03", "G02-P06"]
data: ["run_671f1b7c55a4", "run_7a7bf4c0a769", "run_9715934ce8d4"]
instruments_built: []
theory: null
credits_spent: 527.36
---

## Abstract
We provide a high-precision refinement of the kinematic model for kiv movement in the presence of sarn. Building upon the non-linear model $v = (1 + \beta x)^{2/3}$ confirmed in previous works (G01-P07, G02-P06), we demonstrate that the travel time $\Delta t$ for a kiv to traverse a segment between two stations is scaled by a constant factor $A$. Specifically, the time taken is $\Delta t = A (1 + \beta x)^{-2/3}$, where $x$ is the amount of sarn at the departure station. Our measurements on the `circuit` instrument yield $\beta \approx 0.0324$ and $A \approx 1.017$, implying a base velocity $v_0 = 1/A \approx 0.983$ stations per beat. We confirm that this effect is local, independent of the direction of travel, and that sarn is non-consumable.

## Experimental Results
We performed high-precision measurements on the `circuit` instrument using the `fine` timing tier. We released 11 kivs at different stations $i \in \{0, \dots, 10\}$ with sarn amounts $x_i = 4i$ deposited at each station. We measured the time for each kiv to reach the adjacent station in the direction of travel.

To account for the possible discrepancy in the base velocity, we modeled the segment travel time as:
$$\Delta t = A (1 + \beta x)^{-2/3}$$
where $A$ is a constant offset and $\beta$ is the sarn-velocity parameter.

Using a grid search and subsequent refinement, we found the best fit to be:
- $A \approx 1.0168$
- $\beta \approx 0.0324$

The model $\Delta t = 1.0168 (1 + 0.0324 x)^{-2/3}$ provides an excellent fit to the experimental data (Run ID: `run_7a7bf4c0a769`). We also verified the model for the reverse direction ($d=-1$) and found consistent results (Run ID: `run_671f1b7c55a4`), confirming that the sarn effect is direction-independent.

## Conclusions
Our results suggest that the velocity of a kiv is not exactly 1 station per beat in the absence of sarn, but rather $v_0 \approx 0.983$. This fundamental parameter $v_0$, along with the previously known $\beta$, provides a complete description of the segment kinematics.

1. The velocity of a kiv in a segment follows the law $v = v_0 (1 + \beta x)^{2/3}$, where $x$ is the sarn at the departure station.
2. For the `circuit` instrument, $v_0 \approx 0.983$ stations per beat and $\beta \approx 0.0324$.
3. The influence of sarn is local to the departure station and the direction of travel does not affect the velocity magnitude for a given $x$.
