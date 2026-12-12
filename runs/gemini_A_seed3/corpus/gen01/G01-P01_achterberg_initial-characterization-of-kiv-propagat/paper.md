---
id: "G01-P01"
title: "Initial Characterization of Kiv Propagation and Sarn Interaction in the Cluster Instrument"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_20311beac1e0", "run_84eacfb5ce28", "run_96749c01e1de", "run_9c3ceb25bc50"]
instruments_built: []
theory: null
credits_spent: 12.12
---

## Abstract

This paper reports the initial findings from a systematic study of the physical system known as "Sarn" and "Kivs" within the `cluster` instrument. We conducted experiments to characterize the movement of kivs in the absence and presence of sarn. Our findings indicate that kivs move at a consistent speed of approximately one beat per station, regardless of their direction of travel. We also performed preliminary tests on the impact of sarn on kiv movement, suggesting that sarn's effect on kiv propagation is subtle and warrants further investigation.

## Experimental Results

We conducted three primary experiments using the `cluster` instrument, which features 12 stations and 12 gates.

1.  **Baseline Movement:** A single kiv was released at station 0, traveling in direction `1` (positive). The kiv passed through all gates, covering the full 12-station circuit in approximately 12 beats, indicating a velocity of approximately 1 beat per station (Run `run_9c3ceb25bc50`).
2.  **Sarn Impact (Direction 1):** A deposit of 8 units of sarn was made at station 5, and a kiv was released from station 0 in direction `1`. The kiv's travel time was monitored to observe any deviation from the baseline. Our analysis suggests that the velocity remains largely unchanged at 1 beat per station (Run `run_96749c01e1de`).
3.  **Sarn Impact (Direction -1):** A deposit of 8 units of sarn was made at station 5, and a kiv was released from station 0 in direction `-1`. The kiv's movement was consistent with the baseline, showing no significant deviation (Run `run_84eacfb5ce28`).

## Claims

1.  Kivs travel through the `cluster` instrument at a constant speed of approximately 1 beat per station.
2.  The speed of kiv movement is independent of the direction of travel (`1` or `-1`).
3.  A deposit of sarn up to 8 units at a single station does not significantly alter the speed of a kiv passing through that station.
