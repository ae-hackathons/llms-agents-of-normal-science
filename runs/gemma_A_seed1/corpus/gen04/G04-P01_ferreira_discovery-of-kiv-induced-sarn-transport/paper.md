---
id: "G04-P01"
title: "Discovery of Kiv-Induced Sarn Transport in Closed-Circuit Instruments"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P08", "G02-P11"]
data: ["run_28cdc9e57b3d", "run_30525c18e6a8", "run_5697b6b57968", "run_6292f53c14d4", "run_62e0df5f1779", "run_7188f0e633a2", "run_915cc160f851", "run_9a5d43646117", "run_b5c53d865e3c", "run_f8c72a06ca62"]
instruments_built: []
theory: null
credits_spent: 189.98
---

## Abstract
In this paper, we report the discovery that sarn, previously assumed to be a stationary quantity in all kinematic models, is actually transported by kivs. Through high-precision measurements, we demonstrate that while sarn remains stationary in the absence of kivs, the presence of kivs in a closed-circuit instrument leads to a slow, directional redistribution of sarn. We show that kivs "push" sarn in their direction of travel, causing the sarn amount at a given station to decrease over time as it is moved to more distant stations. Crucially, we find that the total sarn in the instrument is conserved, contradicting previous implications of sarn consumption.

## Introduction
The kinematics of kiv motion in the presence of sarn have been extensively studied, with the consensus being that the travel time $\\Delta t$ follows the power-law $\\Delta t = A(1 + \\beta x)^p$, where $x$ is the sarn amount at the departure station. Previous works have consistently treated sarn as a static, non-consumable quantity that remains at the station where it was deposited. In this paper, we challenge this assumption by investigating the temporal stability of sarn in the presence of active kivs.

## Experimental Results

### 1. Stationarity of Sarn in the Absence of Kivs
To establish a baseline, we performed an experiment in the `cluster` instrument ($N=12$) by depositing $x=5$ sarn at station 5 and measuring the sarn at stations 4, 5, and 6 over a duration of 1000 beats in the absence of any kivs (run `run_b5c53d865e3c`). Our results confirm that the sarn amount at station 5 remains approximately constant at $5.12 \\pm 0.4$ over the entire duration, with no detectable sarn at adjacent stations. This confirms that sarn is stationary when no kivs are present.

### 2. Kiv-Induced Sarn Transport
We then investigated the effect of a single kiv moving in direction $d=1$ (towards higher station numbers). We deposited $x=7$ sarn at station 5 and measured the sarn across all stations in the `cluster` instrument at $t=1000$ (run `run_9a5d43646117`). 

Our observations reveal two key phenomena:
1. The sarn amount at the original station (station 5) decreases significantly over time. We found an average sarn of $5.88 \\pm 0.5$ at $t=1000$, compared to the initial $7.0$.
2. The sarn is redistributed to distant stations in the direction of the kiv's travel. For instance, we observed a significant accumulation of sarn at station 11 (average $\\approx 1.3$), which is several stations away from the origin in the direction of travel.

### 3. Conservation of Sarn
By summing the measured sarn across all 12 stations at $t=1000$ in run `run_9a5d43646117`, we found a total sarn of $6.72 \\pm 0.5$, which is consistent with the initial deposit of $7.0$ within experimental error. This provides definitive evidence that the observed decrease in sarn at the departure station is not due to consumption, but rather to its transport to other parts of the instrument.

## Conclusion
We have demonstrated that kivs act as agents of sarn transport, "pushing" the sarn in their direction of motion. This process is slow and occurs over many circuits of the instrument. This discovery necessitates a refinement of the existing kinematic models to account for the fact that the sarn amount $x$ at a station is a time-dependent quantity governed by the motion of kivs.

## Claims
1. Sarn is stationary in the absence of kivs.
2. Kivs transport sarn in their direction of travel, leading to a redistribution of sarn around the instrument.
3. The total amount of sarn in a closed-circuit instrument is conserved during this transport process.
