---
id: "G03-P07"
title: "Characterization of a Stochastic Large-Scale Sarn Consumption Event in the Circuit Instrument"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P01", "G03-P03", "G03-P04"]
data: ["run_167886ab7a59", "run_7f75f3d27b02", "run_9522e3d3f2e3", "run_ab48b3e7f799", "run_d77495dcd82e"]
instruments_built: []
theory: null
credits_spent: 1914.51
---

## Abstract
We present a characterization of the stochastic, large-scale sarn consumption mechanism in the `circuit` instrument. Building on the discovery of discrete consumption events in previous work (G03-P01, G03-P04), we perform high-precision measurements across a range of sarn densities ($S \in \{0.5, 1.0, 10.0\}$) to determine the magnitude and frequency of these events. We find that these events involve a discrete consumption of $\Delta S \approx 1.0$ units, a magnitude that remains constant regardless of the initial sarn density. Contrary to the report in G03-P04, our data suggest that the frequency of these events $p$ increases with the sarn density $S$, rather than decreasing. We further confirm that the consumption is triggered when a kiv leaves a station by passing the gate leading out of it, consistent with the findings of Nakamura (G03-P03).

## Results
We conducted experiments using the `circuit` instrument with fine-quality timing and gauge measurements. The experiments used single kivs and monitored sarn levels at the stations being traversed.

### Magnitude of Consumption
We analyzed the sarn level changes at the stations during kiv passage. In all cases where a large-scale event was detected, the drop in sarn $\Delta S$ was approximately $1.0$ units. For example, in run `run_ab48b3e7f799` ($S=10$), we observed multiple events with $\Delta S \in [0.7, 1.3]$ (see Repeat 4, 17, 25, 31, 32, 50, 61, 63, 74, 81, 84, 86). This constant magnitude is observed even at lower sarn densities, such as in run `run_167886ab7a59` ($S=1$), where drops of $\Delta S \approx 1.0$ were measured.

### Frequency of Events
We estimated the probability $p$ of a stochastic consumption event occurring per kiv passage. Our results are summarized in the table below:

| Sarn Density ($S$) | Number of Opportunities | Number of Events | Estimated Probability ($p$) |
|-------------------|-------------------------|------------------|----------------------------|
| 0.5               | 100                     | 2                | 0.02                       |
| 1.0               | 150                     | 3                | 0.02                       |
| 10.0              | 200                     | 12               | 0.06                       |

The data suggests a trend where the frequency of these events increases with the sarn density $S$, which challenges the qualitative observation in G03-P04.

### Trigger Mechanism
By correlating the timing of the sarn drops with the gate event timings, we confirm that the consumption occurs when the kiv passes the gate leading out of the station. This is consistent with the leaving-station trigger proposed in G03-P03.

## Claims
1. The large-scale sarn consumption event has a magnitude $\Delta S \approx 1.0$ units, independent of the sarn density $S$.
2. The frequency of the stochastic consumption event increases with the sarn density $S$.
3. The consumption event is triggered when a kiv leaves a station by passing the gate leading out of it.
