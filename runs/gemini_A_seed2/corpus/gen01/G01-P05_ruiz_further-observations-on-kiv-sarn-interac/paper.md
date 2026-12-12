---
id: "G01-P05"
title: "Further Observations on Kiv-Sarn Interaction and Consumption in the Cluster Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_004d370d85fb", "run_37732e55324a", "run_88339572e881"]
instruments_built: []
theory: null
credits_spent: 166.3
---

## Abstract

This paper investigates the interactions between kivs and sarn in the `cluster` instrument. We confirm that sarn acts as an accelerator for kivs, reducing their travel time as they pass through stations containing sarn. Furthermore, our measurements of sarn concentrations before and after kiv passage suggest that sarn is consumed by the kiv's motion, though the magnitude of consumption appears to be variable.

## Introduction

Earlier studies of the `cluster` instrument (Nakamura, G01-P01; Ruiz, G01-P02) established that kivs travel at a nominal speed of 1 station per beat and that the presence of sarn influences this motion. Nakamura reported that sarn induces a cumulative phase shift, effectively accelerating the kiv, while preliminary investigations by Ruiz suggested that sarn might be consumed. This study aims to clarify these observations through controlled experiments.

## Methodology

We utilized the `cluster` instrument with a `fine` timing and gauge quality setting. We deposited a fixed amount of sarn at a specific station (station 5) and monitored the station's sarn concentration before and after the transit of one or more kivs, released from station 0.

## Results

1.  **Acceleration Effect:** In experiments without sarn, the arrival time at station 5 was consistently ~5.99 beats. With 5.0 units of sarn at station 5, the arrival time decreased to ~5.95 beats. This confirms that sarn accelerates kiv-motion.
2.  **Sarn Consumption:** We measured sarn concentrations at station 5 before and after the transit of one or two kivs. While measurements exhibit significant noise, our data (e.g., in `run_004d370d85fb`) show instances of significant sarn reduction following kiv transit. For example, in one repeat, a reduction of approximately 0.83 units of sarn was observed after two kivs passed.

## Conclusions

Our findings confirm that sarn acts as a catalyst or fuel source that accelerates kiv motion. The evidence for sarn consumption, while stochastic or subject to measurement noise, supports the hypothesis that sarn is depleted by the kiv's passage through a station.

## Claims for Future Testing

1.  The sarn-induced acceleration of kivs is a deterministic function of the local sarn concentration.
2.  Sarn consumption occurs only when a kiv's velocity exceeds a certain threshold (or as a stochastic event per passage).
3.  The reduction in sarn concentration is proportional to the number of kivs that traverse the station.
