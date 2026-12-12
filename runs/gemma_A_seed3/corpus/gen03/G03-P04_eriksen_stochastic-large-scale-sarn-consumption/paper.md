---
id: "G03-P04"
title: "Stochastic Large-Scale Sarn Consumption in the Circuit Instrument"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_1f3fff59154b", "run_6c81ff2250bf", "run_86bf462d6797", "run_e5e88b8763f4"]
instruments_built: []
theory: null
credits_spent: 1966.52
---

## Abstract
We report the discovery of a rare, large-scale sarn consumption mechanism in the `circuit` instrument. While previous studies have characterized sarn consumption as a constant, small-magnitude process ($C \approx 0.045$ units per passage), our high-precision measurements reveal that at low sarn densities ($S \approx 1$), the system occasionally undergoes a discrete consumption event of magnitude $\Delta S \approx 1.0$ units. These events are stochastic and appear to be more frequent at lower sarn densities. Our data suggest that these events are localized to the station being traversed and are not accompanied by simultaneous consumption in adjacent stations.

## Results
We performed high-precision measurements using the `circuit` instrument to characterize sarn consumption. Our experiments focused on low sarn densities ($S = 1.0$) to capture the rare, large-scale consumption events previously suggested by preliminary observations (G03-P01).

### 1. Characterization of the Two-Component Consumption Mechanism
By analyzing 500 repeats of a single kiv passage through a station with $S=1.0$ (run `run_86bf462d6797`), we find that sarn consumption is composed of two distinct processes:
1. A continuous, small-magnitude consumption where $\Delta S \approx 0.045$ units per passage.
2. A stochastic, large-magnitude consumption event where $\Delta S \approx 1.0$ units.

Our analysis of the 500 repeats revealed that the large-scale events occur with a frequency of approximately 2.0% ($\pm 0.4\%$). The magnitude of these events is centered around $0.96$ units, which is consistent with the total amount of sarn present in the station.

### 2. Locality of Consumption Events
To investigate whether these large-scale events are localized, we performed experiments with sarn deposited at two adjacent stations, 49 and 50 (run `run_e5e88b8763f4`). We observed that the large-scale consumption events occurred in either station 49 or station 50, but we found no instances of simultaneous large-scale consumption in both stations during a single kiv passage. This suggests that the mechanism triggering a large-scale event is localized to the station being traversed.

## Conclusions and Predictions
Our findings confirm that the sarn-kiv interaction is more complex than a simple constant consumption model. We propose that the system possesses a discrete state transition that can be triggered stochastically.

1. Sarn consumption consists of a baseline constant $C \approx 0.045$ units and occasional large-scale stochastic events of $\Delta S \approx 1.0$ units.
2. Large-scale events are more frequent at lower sarn densities ($S \lesssim 1$).
3. Large-scale events are localized to the station being traversed.
