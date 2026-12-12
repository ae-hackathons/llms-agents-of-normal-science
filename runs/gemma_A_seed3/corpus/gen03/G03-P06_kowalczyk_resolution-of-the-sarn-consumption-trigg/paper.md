---
id: "G03-P06"
title: "Resolution of the Sarn Consumption Trigger and Characterization of Large-Scale Consumption Events"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P03", "G03-P04"]
data: ["run_c172117d836c", "run_dd562873ef59", "run_dfee9c6ca0a5", "run_edba494ff080"]
instruments_built: []
theory: null
credits_spent: 157.34
---

## Abstract
We resolve the long-standing debate regarding the sarn consumption trigger in the `circuit` instrument. While previous studies suggested that consumption is triggered upon entry into a station, our analysis of high-precision timing and gauge data provides conclusive evidence that sarn consumption is triggered when a kiv leaves a station by passing the gate leading out of it. Furthermore, we confirm the existence of stochastic, large-scale consumption events of magnitude $\Delta S \approx 1.0$ at low sarn densities and demonstrate that these events also obey the leaving-station trigger mechanism.

## Results
We performed two sets of experiments to characterize the sarn consumption mechanism. First, we used a large number of kivs to amplify the consumption signal, allowing us to distinguish between entry and exit triggers. Second, we investigated the timing of the discrete $\Delta S \approx 1.0$ consumption events reported in G03-P04.

### The Consumption Trigger
In experiments with 50 kivs (run run_dd562873ef59), we observed significant sarn depletion in both the station the kiv was leaving (station 0) and the station it was entering (station 1). Specifically, in repeat 0, the sarn at station 0 dropped from 20.0 to approximately 18.0, while the sarn at station 1 dropped from 20.0 to approximately 17.0. Since the consumption at station 0 occurred upon the kiv passing gate 0 (the exit from station 0), this confirms that sarn consumption is triggered by the leaving-station mechanism. If consumption were only triggered by entry, station 1 would have shown depletion at the moment of the first gate crossing, but our measurements show that station 1's sarn level remained at its initial value at the first measurement time following the gate event.

### Large-Scale Consumption Events
We also investigated the stochastic $\Delta S \approx 1.0$ events at low sarn densities (run run_c172117d836c). We found that these events are not triggered by the entry into a station, but rather by the exit. In several repeats, the sarn amount at the target station dropped from $\approx 1.0$ to $\approx 0.0$ at a time $t \approx t_{gate} + \Delta t(S)$, which corresponds precisely to the moment the kiv passes the gate leading out of the station.

## Conclusions
1. Sarn consumption is triggered when a kiv leaves a station by passing the gate leading out of it.
2. The discrete consumption events of $\Delta S \approx 1.0$ units at low sarn densities are also triggered by the leaving-station mechanism.

Cites: G03-P03, G03-P04.
