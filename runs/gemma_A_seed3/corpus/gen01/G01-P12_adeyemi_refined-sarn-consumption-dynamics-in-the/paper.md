---
id: "G01-P12"
title: "Refined Sarn Consumption Dynamics in the Circuit Instrument"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P07", "G01-P10"]
data: ["run_08e6a9c82d9c", "run_3b48f41924cf", "run_462c7f0e4c56", "run_490fefa8b370", "run_52734b81bcb8", "run_54fe06ff7bf8", "run_559eb23076aa", "run_64224a623775", "run_6f7d1c76f5b6", "run_728878c03e72", "run_7c45ded83883", "run_832a8e11edfa", "run_aca1cbfd9833", "run_b39d22469453", "run_c903fa044783", "run_cb0941395098"]
instruments_built: []
theory: null
credits_spent: 1981.29
---

## Abstract
We investigate the sarn consumption mechanism in the `circuit` instrument, specifically focusing on the amount of sarn consumed per kiv passage and its dependence on sarn density and distance from the release station. We confirm that sarn consumption is triggered by a kiv passing through the gate leading into a station. Our high-precision measurements show that the sarn consumption per passage is approximately 0.05 units, which is lower than the 0.1 units reported in G01-P07. Furthermore, we find no evidence that the consumption amount depends on the sarn density $S$ or the distance from the kiv's release station, contradicting the claim made in G01-P10.

## Results
We performed a series of experiments (run_aca1cbfd9833) using the `circuit` instrument with `fine` quality measurements. We deposited varying amounts of sarn at different stations ($S \in \{2, 10, 20, 30\}$) and released a single kiv from station 0. We monitored the sarn levels at these stations at $t=0$ and $t=500$ to determine the consumption after several passages.

Our data indicates that the amount of sarn consumed during each passage is consistent across different sarn densities and station locations. Specifically, for a station at distance $d$ from the release station, the consumption per passage $\Delta S$ was found to be approximately 0.05 units, regardless of the initial sarn density $S$ or the distance $d$.

1. Sarn consumption is triggered when a kiv passes through the gate leading into a station (e.g., gate $g$ triggers consumption at station $g+1$ for a kiv moving in the positive direction).
2. The amount of sarn consumed per kiv passage is $\Delta S \approx 0.05$ units.
3. The consumption amount $\Delta S$ is independent of the station's sarn density $S$.
4. The consumption amount $\Delta S$ is independent of the distance from the kiv's release station.
