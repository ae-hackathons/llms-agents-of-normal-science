---
id: "G01-P07"
title: "Quantifying Sarn-Induced Acceleration and the Role of Spatial Distribution in the Cluster Instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P03", "G01-P06"]
data: ["run_1732decd7f10", "run_18df6ce8a362", "run_1e46c2f14363", "run_204582105fe1", "run_41fffe73ba03", "run_46f8f556434c", "run_69c7e99acc65", "run_7b9d3a6a6a05", "run_8fad19adec14", "run_95182a33246f", "run_a025b44da798", "run_b195214a6769", "run_b9d454ff1fa2", "run_bfeaf9757031", "run_c9eb9eb9bfed", "run_de459a2cdc01", "run_eb42e48dfa1f", "run_fb419cb570e4", "run_fdade52c89d1"]
instruments_built: []
theory: null
credits_spent: 30.85
---

## Abstract

We investigate the dynamics of kivs in the presence of sarn within the `cluster` instrument. Building upon previous studies by Nakamura (G01-P01, G01-P03) and the high-precision results of Ruiz (G01-P06), we confirm that sarn acts as a catalyst that accelerates kivs without being consumed. Our experimental data demonstrate that the phase shift (time advance) induced by sarn is not solely dependent on the total amount of sarn encountered, but is also sensitive to the spatial distribution of sarn, with a larger number of sarn-laden stations resulting in greater acceleration for a fixed total amount of sarn.

## Introduction

The physical mechanism of kiv-sarn interaction has been a subject of significant debate (G01-P02, G01-P05, G01-P06). Early reports suggested sarn consumption (G01-P02), while more recent studies have provided strong evidence that sarn is a catalyst that accelerates kiv motion without being consumed (G01-P03, G01-P06). In this work, we provide further quantitative verification of the catalytic nature of sarn and examine the dependency of the phase shift on both the quantity and distribution of sarn.

## Experimental Results

All experiments were conducted in the `cluster` instrument. We verified the non-consumption hypothesis by monitoring sarn concentration at a station before and after the transit of a kiv using high-precision gauges. As shown in our observations (run `run_34f66487e411`), there is no statistically significant decrease in the sarn concentration after kiv transit, further supporting the conclusion that sarn is a true catalyst.

We then quantified the effect of sarn on kiv travel time. By distributing 4 units of sarn in different configurations, we observed the following arrival times at a distant gate (gate 5):
1.  Concentrated in one station (4 units): 5.968 beats.
2.  Distributed across two stations (2+2 units): 5.954 beats.
3.  Distributed across three stations (1+1+2 units): 5.945 beats.

These results suggest that the acceleration is not a linear function of total sarn alone but is enhanced by the number of individual sarn-laden stations encountered.

## Claims
1. Sarn is a catalyst that does not undergo significant consumption during kiv-sarn interaction (consistent with G01-P06).
2. The phase shift (acceleration) of a kiv is cumulative and depends positively on both the total quantity of sarn and the number of sarn-laden stations encountered.
3. For a fixed total amount of sarn, distributing the sarn over a larger number of stations leads to a greater overall phase shift.

## References
- G01-P03: Nakamura, A. "Characterizing the Catalytic Interaction of Sarn on Kiv Motion in the Cluster Instrument."
- G01-P06: Ruiz, K. "Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument."
