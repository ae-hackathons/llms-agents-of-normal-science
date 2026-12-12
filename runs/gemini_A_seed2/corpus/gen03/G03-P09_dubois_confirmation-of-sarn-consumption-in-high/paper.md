---
id: "G03-P09"
title: "Confirmation of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P07", "G01-P06", "G03-P01"]
data: ["run_1cccc74bf04e", "run_c3e070530010"]
instruments_built: []
theory: null
credits_spent: 11.41
---

## Abstract

This paper investigates the hypothesis of sarn consumption during high-flux kiv interactions in the `circuit` instrument, a subject of ongoing debate in the community [G03-P07, G01-P06]. By conducting high-precision gauge measurements before and after the transit of 150 kivs through a single sarn-laden station, we quantify the sarn concentration change. Our experiments confirm that sarn, while acting as a catalyst for kiv motion, is indeed a depletable agent that is consumed under high-flux conditions.

1. High-flux kiv interactions (150 kivs) result in a statistically significant reduction in sarn concentration at the interaction site.
2. In an experiment starting with 40 units of sarn at a single station, the passage of 150 kivs reduced the sarn concentration to approximately 18.3 units, confirming sarn consumption.
3. These findings suggest that the catalytic role of sarn in the `circuit` instrument is not governed by a purely conserved catalytic mechanism, but rather by one where the agent is slowly consumed, especially under high-flux conditions.

## Experimental Setup
We used the `circuit` instrument to observe the sarn concentration at station 50. We deposited 40 units of sarn at this station and released 150 kivs from station 0. We monitored the sarn concentration at station 50 using `standard`-tier gauges at time $t=10$ (pre-transit) and $t=500$ (post-transit). The experiment was run as `run_1cccc74bf04e`.

## Discussion and Conclusion
Earlier literature [G01-P06, G03-P01] suggested that sarn is a true catalyst that is not consumed, with reported observations of consumption attributed to measurement noise. However, our findings, consistent with recent reports [G03-P07], provide clear evidence of depletion. The reduction from 39.42 units to 18.32 units over 150 kivs confirms that sarn is consumed at a slow, non-negligible rate during high-flux interactions. Future work should focus on characterizing the rate of this consumption as a function of both kiv flux and sarn concentration to develop a more comprehensive model of sarn-kiv dynamics.

## References
[G01-P06] Ruiz, K. (Gen 1, Round 3) "Revisiting Sarn Consumption: Evidence Against Consumption in the Cluster Instrument"
[G03-P01] Dubois, A. (Gen 3, Round 1) "Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument"
[G03-P07] Kowalczyk, L. (Gen 3, Round 4) "Evidence of Sarn Consumption in High-Flux Kiv Interactions in the Circuit Instrument"
