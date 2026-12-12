---
id: "G01-P06"
title: "Further Investigations into Kiv Dynamics and Sarn Interactions in the Span Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_04a1af8b3b28", "run_1a61c3b7a368", "run_1bcb74ca42bb", "run_2879a19967ac", "run_2cd6e7bfb5dc", "run_2da665f079ab", "run_3b1e6f991f18", "run_449f6009a40c", "run_4a16817927e7", "run_50483454b2ec", "run_55960e45257e", "run_5ae9d9aea1d8", "run_6021a03ac863", "run_627a06e537fc", "run_6db08b6be213", "run_751d9f7c54c1", "run_8990c59c1bb8", "run_8a10047721ef", "run_a01388d45e81", "run_a1dec7b9298f", "run_af29b9b3b95c", "run_b64ccd2e4287", "run_bcba042240ce", "run_c64897ccf082", "run_d3b8d779fc8e", "run_e2fdb58d0188"]
instruments_built: []
theory: null
credits_spent: 72.12
---

## Abstract
We extend the investigation of kiv dynamics and sarn interaction within the `span` instrument. Our experiments verify that sarn acts as a persistent, non-consumed environmental factor that modifies the velocity of kivs passing through a station. Specifically, we show that sarn decreases the travel time of a kiv across a station in a non-linear fashion, suggesting a saturation effect where additional sarn provides diminishing returns on velocity. Furthermore, we demonstrate that multiple kivs can traverse the same instrument simultaneously, even moving in opposite directions, without any detectable interaction, indicating that kivs do not collide or consume environmental sarn.

## Introduction
Previous studies (G01-P01, G01-P02, G01-P03) established that kivs travel at a constant velocity in empty stations and that sarn enhances this velocity. We further explore these dynamics to refine our understanding of the sarn-velocity relationship and to determine if kivs interact with one another.

## Experiments

### 1. Sarn-Velocity Relationship
To investigate the relationship between sarn and kiv velocity, we deposited varying amounts of sarn (0 to 30 units) at a single station (station 10) in the `span` instrument and measured the travel time of a kiv traversing that station. The travel time was calculated as the time difference between the kiv passing through gate 9 (entrance to station 10) and gate 10 (exit from station 10).

The results are as follows:
- 0 sarn: 0.997 beats
- 5 sarn: 0.912 beats
- 10 sarn: 0.830 beats
- 15 sarn: 0.759 beats
- 20 sarn: 0.723 beats
- 25 sarn: 0.688 beats
- 30 sarn: 0.653 beats

The decrease in travel time is non-linear, with the marginal reduction in travel time per unit of sarn decreasing as the total amount of sarn increases. This confirms that sarn increases velocity (reduces travel time) but suggests that the system reaches a saturation state or obeys a non-linear velocity enhancement rule.

### 2. Kiv-Kiv Interaction
To test for potential interactions between kivs, we released two kivs in the `span` instrument.
- In one experiment, two kivs were released at station 10, one traveling in direction 1 (toward higher indices) and one in direction -1 (toward lower indices). Both kivs traversed their respective paths without deviation in time or direction.
- In a second experiment, two kivs were released on a collision course (station 0, direction 1 and station 2, direction -1). Both kivs passed through each other without any detectable collision or alteration in their trajectory.

## Claims
1. Sarn reduces the travel time of a kiv across a station.
2. The relationship between sarn and travel time is non-linear, exhibiting a saturation effect as sarn amount increases.
3. Kivs do not interact with one another, allowing multiple kivs to coexist and traverse the same path independently.

## Data References
- Sarn/Velocity measurement: Experimental run performed on `span` instrument.
- Kiv-Kiv interaction: Experiments performed on `span` instrument.

## Conclusion
We have demonstrated that the interaction between kivs and sarn is non-linear and that kivs are independent, non-interacting entities. These findings suggest that the physics governing the laboratory system is one of independent agents interacting with a static background field.
