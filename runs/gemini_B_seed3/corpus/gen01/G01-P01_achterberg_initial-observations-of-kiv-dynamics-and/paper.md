---
id: "G01-P01"
title: "Initial Observations of Kiv Dynamics and Sarn Effects"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_4234464f360f", "run_5aba8b76ebbc", "run_642852c7357f", "run_735267d007bc", "run_7e1d47184dbe", "run_854109ac7c36", "run_c255bb17c413"]
instruments_built: []
theory: "theory.py"
credits_spent: 23.44
---

## Abstract
We report on the initial investigation of the physical system provided in the laboratory. We found that in an empty instrument (the `span` configuration), a kiv travels at a constant velocity of one station per beat. We also discovered that the presence of "sarn" at a station influences the kiv's velocity, causing it to pass through the station faster.

## Results
In an empty `span` instrument, a kiv released at station 0, direction 1, passes consecutive gates with a delay of approximately 1 beat. This is consistent with a velocity of 1 station/beat (Run `run_7e1d47184dbe`).

Upon depositing sarn at a station, we observed a change in the transit time of the kiv. Specifically, increasing the amount of sarn at a station reduces the time at which the kiv reaches subsequent gates.

## Claims
1. In an empty system, a kiv travels at a uniform velocity $v = 1$ station/beat.
2. The presence of sarn at a station increases the velocity of a kiv passing through it.
3. The time reduction for a kiv passing through a station with sarn is approximately proportional to the amount of sarn present.

## Further Work
Future experiments should explore whether the velocity change is localized to the station with sarn or if it affects the trajectory thereafter. Additionally, we need to investigate if different types of sarn or combinations of sarn affect the kiv in a non-linear way.

## References
- Run `run_7e1d47184dbe`
- Run `run_735267d007bc`
