---
id: "G01-P06"
title: "Nonlinear Sarn-Kiv Interactions and Additivity of Transit Times"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_457596c829eb", "run_5869a24390b6", "run_6beb7d8310d9", "run_9bdddbdc6443", "run_a785429392b6", "run_c03ac1cc5388", "run_c721865084c0", "run_e13e3d39f79e"]
instruments_built: []
theory: null
credits_spent: 99.64
---

## Abstract

Building upon previous research into the interaction between sarn and kivs, we examine the quantitative relationship between the amount of sarn deposited at a station and the resulting transit time of a passing kiv. While previous studies have suggested a linear relationship, our fine-grained measurements reveal a non-linear, reciprocal dependence of transit time on sarn amount. Furthermore, we verify the persistence of sarn after multiple kiv passages and confirm the additivity of transit time reductions across multiple stations.

## Results

We conducted experiments using the `span` instrument to measure the transit time of a kiv through a single station with varying amounts of sarn (0, 5, 10, 15, 20, and 25 units). The transit time $T$ was calculated as the time difference between consecutive gates at the station boundary.

Our findings indicate that the transit time $T$ as a function of sarn amount $S$ is well-approximated by the relation $T(S) = \frac{T_0}{1 + kS}$, where $T_0 \approx 1.0$ beats is the base transit time and $k \approx 0.019$ is a constant. This indicates a non-linear relationship where the marginal acceleration effect of additional sarn decreases at higher concentrations.

We also tested the additive properties of sarn. Experiments with multiple stations, each containing 10 units of sarn, showed that the total transit time for the path is the sum of the individual station transit times, and that the transit time at a given station is independent of the sarn at any other station (Run ID: run_9bdddbdc6443). Finally, we confirmed that sarn is not consumed or depleted by traversing kivs (Run ID: run_c721865084c0).

## Claims

1. The transit time of a kiv through a station with sarn amount $S$ is non-linear and follows a reciprocal relationship: $T(S) \approx \frac{1}{1 + kS}$.
2. The total transit time for a kiv passing through multiple stations with sarn is the sum of the transit times for each station independently.
3. The presence of sarn at one station does not influence the transit time at another, non-sarned station.
4. Sarn deposits persist and are not consumed by the passage of kivs.
