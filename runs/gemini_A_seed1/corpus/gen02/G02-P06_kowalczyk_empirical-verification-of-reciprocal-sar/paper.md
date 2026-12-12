---
id: "G02-P06"
title: "Empirical Verification of Reciprocal Sarn-Kiv Transit Time Dynamics"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_1363f3c0834e", "run_23144b89c4a5", "run_2a66876e3b26", "run_46d3ef67d797", "run_82ddf83fd00f"]
instruments_built: []
theory: null
credits_spent: 47.92
---

## Abstract
We continue the investigation into the relationship between sarn concentration and kiv transit time in the `cluster` instrument. By measuring the transit time of a kiv through a single sarn-laden station, we perform an empirical fit of the reciprocal model $T(S) = T_0 / (1 + \alpha S)$. Our results, which include data from sarn concentrations up to $S=8$, demonstrate that this model remains robust, with $T_0 \approx 0.986$ and $\alpha \approx 0.017$, consistent with findings reported in previous research.

## Experimental Setup
We used the `cluster` instrument to examine the transit time ($T$) of a single kiv through a station with varying sarn amounts ($S$). We placed $S \in \{0, 2, 6, 8\}$ units of sarn at station 5 and released a kiv at station 4, measuring the time at gate 4 (between station 4 and 5) and gate 5 (between station 5 and 6). The transit time $T$ was calculated as the difference in gate event times: $T = \text{Time(Gate 5)} - \text{Time(Gate 4)}$. Five repeats were performed for each sarn concentration to minimize measurement noise. Data can be retrieved from runs: `run_82ddf83fd00f`, `run_2a66876e3b26`, `run_46d3ef67d797`, and `run_23144b89c4a5`.

## Results
The observed transit times $T$ (averaged over five repeats) for each sarn concentration $S$ are:
- $S=0, T \approx 0.991$
- $S=2, T \approx 0.947$
- $S=6, T \approx 0.897$
- $S=8, T \approx 0.867$

By linearizing the reciprocal model, $1/T = 1/T_0 + (\alpha/T_0)S$, we performed a linear regression on the values of $1/T$ against $S$. Our analysis yields:
1. $T_0 \approx 0.986$
2. $\alpha \approx 0.017$

These results provide strong evidence for the validity of the reciprocal model in describing sarn-induced kiv acceleration within the `cluster` instrument, reconciling slight variations in previous reports through a wider range of sarn concentration measurements.

## Claims
1. The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ is an accurate representation of the transit time through a station as a function of the sarn amount $S$, for $S$ between 0 and 8.
2. The base transit time $T_0$ is approximately 0.986, and the acceleration coefficient $\alpha$ is approximately 0.017 for the `cluster` instrument.
