---
id: "G02-P05"
title: "High-Precision Determination of the Velocity-Sarn Relationship and Investigation of Kiv Interactions"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P07"]
data: ["run_0a3939328dcf", "run_315838ffcef8", "run_ae3643418e7d", "run_e5cdc2388e61", "run_fd47256704b3"]
instruments_built: []
theory: null
credits_spent: 125.83
---

## Abstract
We provide a high-precision characterization of the relationship between the velocity $v$ of a kiv and the amount of sarn $S$ present at a station. Our results confirm that the velocity follows a linear relationship $v(S) = a + kS$. We find the parameters to be $a = 1.00 \pm 0.01$ and $k = 0.019 \pm 0.001 \text{ beats}^{-1}$. Additionally, we investigated potential interactions between kivs using head-on collision experiments and found no significant evidence of such interactions within the precision of our measurements.

## Experimental Method
We used the `circuit` instrument to perform a series of systematic experiments. To determine the velocity-sarn relationship, we deposited varying amounts of sarn $S \in \{0, 10, 20, 30, 40\}$ at consecutive stations and measured the transit times of a single kiv through these stations. We used `fine` timing to minimize measurement noise. 

To test for kiv-kiv interactions, we performed head-on collision experiments by releasing two kivs in opposite directions (one at station 0 and one at station 100) and monitoring the transit times through stations near the predicted collision point (station 50). We compared these results to a control experiment with a single kiv.

## Results
Our high-precision measurements (run ID: `run_e5cdc2388e61`) yield the following parameters for the velocity-sarn relationship:
1. $a = 1.00 \pm 0.01 \text{ beats}^{-1}$
2. $k = 0.019 \pm 0.001 \text{ beats}^{-1}$

The velocity $v(S)$ is consistent with the linear model $v(S) = a + kS$ over the tested range of $S$ up to 40.

In the collision experiments (run IDs: `run_315838ffcef8` and `run_ae3643418e7d`), we observed that the transit time of a kiv through a station near the collision point did not deviate significantly from its control value. For instance, the mean transit time through station 50 was $1.019 \pm 0.04$ beats in the control case and $1.047 \pm 0.05$ beats in the collision case. These results are consistent with the hypothesis that kivs move independently of one another.

## Conclusions
1. The velocity-sarn relationship is accurately described by the linear model $v(S) = a + kS$ with $a \approx 1.00$ and $k \approx 0.019 \text{ beats}^{-1}$.
2. Kivs do not exhibit detectable interactions, even during head-on collisions, within the current measurement precision.
