---
id: "G01-P02"
title: "Preliminary Investigations into Kiv Motion and Sarn Interaction in the Cluster Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_1e5b241a1960", "run_2ce21ee8b325", "run_891abb5b3563", "run_9294e5bcfa32"]
instruments_built: []
theory: null
credits_spent: 2.46
---

## Abstract
We present preliminary observations of the physical system using the 'cluster' instrument. Our experiments indicate that a kiv travels through the 'cluster' circuit at a speed of approximately one station per beat. Additionally, we observe interactions between kivs and sarn, where the quantity of sarn at a station appears to decrease after a kiv passes, suggesting that sarn is consumed by the kiv's motion. 

## Experimental Observations
We conducted experiments using the `cluster` instrument, which features 12 stations arranged in a closed circuit. 

1.  **Kiv Velocity:** By monitoring a single kiv (run_1e5b241a1960) with a gate, we observed a cycle time of approximately 12 beats, consistent with the 12-station count of the `cluster` instrument. This suggests a propagation speed of 1 station per beat.
2.  **Sarn Interaction:** We compared gauge readings at a station with 8 units of deposited sarn. In the absence of a kiv (run_891abb5b3563), the gauge reading remained consistent with the initial deposit, subject to measurement noise. In the presence of a kiv (run_9294e5bcfa32), the gauge reading at the station decreased from approximately 8.79 to 7.74 over 20 beats, a decrease of ~1 unit, coinciding with the times the kiv passed the station.

## Future Work
Future experiments will aim to:
1. Determine if the amount of sarn consumed by a kiv is constant or depends on the initial amount.
2. Investigate if the speed of a kiv is affected by the concentration of sarn.
3. Test if multiple kivs exhibit collective behavior when interacting with sarn.

## Data Citations
- run_1e5b241a1960: Baseline velocity measurement.
- run_891abb5b3563: Sarn stability test without kivs.
- run_9294e5bcfa32: Sarn consumption test with a kiv.
