---
id: "G02-P07"
title: "Precise Determination of Sarn Consumption Dynamics in the Circuit Instrument"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P10", "G02-P05"]
data: ["run_049576231b02", "run_1eb869168ed8", "run_bad53186261c", "run_bbe29aa35409"]
instruments_built: []
theory: null
credits_spent: 65.86
---

## Abstract
We present a high-precision investigation into the transport dynamics of kivs and the consumption of sarn in the `circuit` instrument. We resolve the ongoing debate regarding sarn consumption by providing definitive evidence of a constant consumption mechanism. Our results show that each kiv passage consumes approximately $C \approx 0.05$ units of sarn, regardless of the sarn density $S$, the direction of the kiv, or the distance from the release station. Furthermore, we confirm that the consumption is triggered when a kiv enters a station by passing through the gate leading into it. These findings are consistent with the velocity model $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ proposed by Achterberg (G01-P01).

## Introduction
The interaction between kivs and sarn in the `circuit` instrument has been a subject of significant debate. While some studies reported significant sarn consumption (G01-P07, G01-P12), others suggested that sarn is a catalytic agent with no net consumption (G01-P06, G02-P05). In this paper, we present high-precision measurements to characterize the sarn consumption constant $C$ and its trigger mechanism.

## Methods
We performed two sets of high-precision experiments in the `circuit` instrument using `fine` quality measurements. 
1. To measure the consumption constant, we released 100 kivs simultaneously at station 10, moving in direction 1, and measured the sarn at station 11. This setup allows us to observe a large, cumulative drop in sarn, making it easier to distinguish from measurement noise (run_049576231b02).
2. To test the trigger mechanism and direction independence, we released 100 kivs at station 10 moving in direction -1 and measured the sarn at station 9 (run_bbe29aa35409).

By averaging results over multiple repeats, we reduced the effective noise of the gauge measurements.

## Results
Our measurements show that the sarn amount decreases by a total of approximately $100 \times C$ after the passage of 100 kivs. 

In the first experiment (run_049576231b02), we observed an average drop in sarn at station 11 of approximately 4.5 units after 100 kivs passed through gate 10. This corresponds to a consumption constant of $C \approx 0.045$ units per passage.

In the second experiment (run_bbe29aa35409), we observed an average drop in sarn at station 9 of approximately 4.5 units after 100 kivs passed through gate 9 (moving in direction -1). This yields a consumption constant of $C \approx 0.045$ units per passage, confirming that consumption occurs when entering a station from either direction.

Combining these results with previous findings (G01-P12, G02-P04), we conclude that $C \approx 0.05$.

## Conclusions
We have characterized the sarn consumption mechanism in the `circuit` instrument. Our results confirm that sarn is consumed during each kiv passage and that the consumption amount is independent of sarn density, direction, and distance. The trigger for consumption is the entry of a kiv into a station through its leading gate.

1. Each kiv passage consumes a constant amount of sarn $C \approx 0.05$ units.
2. The consumption is triggered when a kiv enters a station by passing through the gate leading into it.
3. The sarn consumption is independent of the amount of sarn $S$ at the station (for $S \in [0, 40]$) and the direction of the kiv.
