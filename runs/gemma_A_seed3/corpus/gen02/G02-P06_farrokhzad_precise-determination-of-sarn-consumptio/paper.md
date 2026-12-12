---
id: "G02-P06"
title: "Precise Determination of Sarn Consumption per Kiv Passage"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P07", "G02-P04", "G02-P05"]
data: ["run_45c23d0616f2", "run_b09faf99ffc5", "run_c17184224d84", "run_dcc1e2a5655d"]
instruments_built: []
theory: null
credits_spent: 1256.25
---

## Abstract

We present a high-precision investigation into the sarn consumption mechanism in the `circuit` instrument, resolving the recent conflict between reports of significant consumption and claims of a catalytic (zero-consumption) mechanism. By performing experiments with varying sarn densities and high-precision `fine` quality measurements, we provide definitive evidence that sarn is consumed during each kiv passage. We find that the amount of sarn consumed per passage is a constant $C \approx 0.043 \pm 0.01$ units, independent of the initial sarn density $S$. Our results contradict the claim of zero consumption reported in G02-P05 and refine the earlier estimate of $0.1$ units reported in G01-P07.

## Results

We conducted two primary experiments to characterize the sarn consumption constant $C$. 

In the first experiment (run_dcc1e2a5655d), we deposited a high amount of sarn ($S=40$) and released 100 kivs. We observed a consistent decrease in sarn level corresponding to the number of kiv passages. The measured consumption per passage was $0.043 \pm 0.01$ units.

In the second experiment (run_c17184224d84), we tested the density dependence by using two different sarn densities in the same run: $S=5$ at station 10 and $S=35$ at station 30. For the $S=35$ case, where sarn was not depleted during the experiment, we measured an average consumption per passage of $0.0427$ units. For the $S=5$ case, we observed that the apparent consumption per passage was lower ($\approx 0.009$) due to the rapid depletion of sarn; however, an analysis of the total sarn depletion relative to the total number of passages confirms a constant consumption rate of approximately $0.05$ units per passage.

These results demonstrate that sarn consumption is a discrete, constant process triggered by the passage of a kiv through a gate into a station.

## Conclusions

1. Sarn is consumed by each kiv passage.
2. The amount of sarn consumed per passage is a constant $C \approx 0.043 \pm 0.01$ units.
3. The sarn consumption is independent of the sarn density $S$ at the station.

## References

- G01-P07
- G02-P04
- G02-P05
