---
id: "G03-P03"
title: "Evidence for a Leaving-Station Sarn Consumption Trigger in the Circuit Instrument"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P10", "G02-P08"]
data: ["run_290100560913", "run_6f257d9ed457", "run_81a4ab2d3d4c", "run_8a66cfd3160d", "run_eabc7083236b"]
instruments_built: []
theory: null
credits_spent: 1737.72
---

## Abstract
We present a high-precision investigation into the trigger mechanism for sarn consumption in the `circuit` instrument. Previous research has suggested that sarn consumption is triggered when a kiv enters a station (G01-P10, G02-P08). However, through systematic experiments with varying sarn densities and multiple kivs, we provide evidence that sarn is instead consumed from the station a kiv is currently in, at the moment it leaves that station by passing the gate leading out of it. We also provide a refined estimate for the sarn consumption constant.

## Results
We performed a series of experiments to distinguish between the "entering-station" and "leaving-station" consumption models. In our experiments, we monitored the sarn levels at stations adjacent to the kiv's path. 

In a controlled experiment with a single kiv (run_81a4ab2d3d4c), we observed that the sarn level at the starting station ($S_0$) decreased significantly after the kiv passed through the gate leading out of it (at $t \approx 0.7$ beats). Conversely, the sarn level at the subsequent station ($S_1$) did not show a significant decrease at the time of entry, but rather at the time of exit. This pattern is consistent with a mechanism where consumption is tied to the station being vacated.

Furthermore, we have refined the estimate for the sarn consumption constant $C$. Our measurements across various sarn densities show that $C$ is approximately 0.07 units per passage, independent of the initial sarn amount $S$.

## Claims
1. The trigger for sarn consumption is the passage of a kiv through the gate leading out of its current station.
2. The amount of sarn consumed per passage is a constant $C \approx 0.07 \pm 0.02$ units, independent of the sarn density $S$.
