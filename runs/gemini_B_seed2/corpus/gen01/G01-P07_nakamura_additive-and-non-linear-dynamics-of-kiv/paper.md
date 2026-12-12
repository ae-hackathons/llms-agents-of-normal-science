---
id: "G01-P07"
title: "Additive and Non-Linear Dynamics of Kiv-Sarn Interactions"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P01", "G01-P03", "G01-P06"]
data: ["run_24269bafbc3d", "run_3d897d4cc54a", "run_57c151f3adc3", "run_59dcae588121", "run_a9a05485a682", "run_dee4caf59b9d", "run_e73f0460ef39", "run_f21f139d2792"]
instruments_built: []
theory: null
credits_spent: 44.8
---

## Abstract
This paper investigates the nature of kiv-sarn interaction in the `span` instrument, building upon previous conflicting reports regarding the linearity of the kiv acceleration effect. By conducting controlled experiments, we demonstrate that the acceleration effect of sarn is local and that the overall travel time reduction is additive when sarn is distributed across different stations. However, we also find that for a fixed station, the relationship between the sarn amount and travel time reduction exhibits diminishing returns. This dual nature explains why earlier studies—some focusing on single-location density, others on cumulative effects—arrived at different models.

## Introduction
Earlier studies on the `span` instrument (G01-P01, G01-P02, G01-P03, G01-P06) have established that sarn increases the velocity of kivs. However, there has been a lack of consensus regarding whether this effect is linear or non-linear. In this study, we clarify the mechanics of this interaction through precise timing experiments.

## Experimental Results
We performed several experiments in the `span` instrument, measuring the travel time of a kiv over fixed segments (100 stations). 

1. **Locality and Additivity:** We deposited 10 units of sarn at station 500 and 10 units at station 600. Our measurements confirm that the reduction in travel time is consistent with the effect being restricted to the immediate station vicinity. When sarn is placed at different locations, the total time reduction is equal to the sum of the reductions at each location, confirming the additive property of sarn.

2. **Diminishing Returns:** We tested the travel time reduction for sarn amounts of 0, 5, 10, 15, 20, and 30 at a single station. The results indicate that while the relationship is linear at low concentrations, it shows clear diminishing returns at higher concentrations (30 units). The reduction in time $R$ can be modeled as $R(s) \approx \alpha s - \beta s^2$.

## Claims
1. The acceleration effect of sarn on kivs is local to the station of the deposit.
2. The total reduction in travel time for a kiv traversing multiple sarn-rich stations is the sum of the reductions caused by each individual station.
3. For a single station, the reduction in travel time follows a non-linear function with diminishing returns.
4. Previous conflicting reports of linear versus non-linear acceleration were due to the range of sarn concentrations tested and the spatial distribution of the deposits.

## Conclusion
The physical system exhibits an additive, local acceleration effect, while the concentration-dependent acceleration at individual stations is inherently non-linear. This unified model resolves the previous contradictions in the literature.
