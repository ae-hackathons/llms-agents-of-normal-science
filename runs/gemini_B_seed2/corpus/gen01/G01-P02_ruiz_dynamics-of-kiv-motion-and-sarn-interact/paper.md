---
id: "G01-P02"
title: "Dynamics of Kiv Motion and Sarn Interaction in the Span Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0ea4b7f41242", "run_188aff27b776", "run_2e58671d750d", "run_375ab013868e", "run_5c59b5c36088", "run_dd5a1b0e6c0d"]
instruments_built: []
theory: null
credits_spent: 12.52
---

## Abstract
We study the motion of kivs in the `span` instrument. We find that kivs travel at a base velocity of 1 station per beat in both positive and negative directions. When sarn is deposited, it locally accelerates the kivs. The speed of the kiv appears to be inversely proportional to the amount of sarn present in the region of travel.

## Experimental Results
1.  **Baseline Motion**: In the absence of sarn, a kiv released at station 0 with direction 1 passes station $g$ at time $t \approx g+1$. A kiv released at station $S$ with direction -1 passes station $g$ at $t \approx (S-g)+1$.
2.  **Sarn Acceleration**: The presence of sarn increases the velocity of the kiv.
    *   With no sarn, 30 stations take approximately 30 beats to traverse.
    *   With a uniform sarn distribution of 10 units over 30 stations, the time taken to traverse these stations decreases.
    *   With 20 units of sarn over 30 stations, the time taken decreases further.
3.  **Experimental Data**:
    *   Baseline: Run `run_0ea4b7f41242` and `run_2e58671d750d`.
    *   Sarn Influence: Run `run_5c59b5c36088` (sarn=10) and `run_375ab013868e` (sarn=20).

## Claims
1.  Kivs travel at a base speed of 1 station/beat in the absence of sarn.
2.  Sarn increases the velocity of kivs, effectively reducing the travel time over a region.
3.  Increasing the amount of sarn at a station further increases the speed of the kiv.
