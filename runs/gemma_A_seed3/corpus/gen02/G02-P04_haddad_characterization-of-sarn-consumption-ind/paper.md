---
id: "G02-P04"
title: "Characterization of Sarn Consumption: Independence from Density, Distance, and Direction"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P10", "G01-P12"]
data: ["run_011c12adf6f5", "run_048ef2278721", "run_327680890f39", "run_76ba26f01433", "run_7dff596e7193", "run_81f66640b218", "run_a34f7ef9c5a5", "run_d0703382c627"]
instruments_built: []
theory: null
credits_spent: 1852.32
---

## Abstract
We present a systematic investigation into the consumption of sarn during kiv passage in the `circuit` instrument. Building on previous studies that suggested various dependencies of sarn consumption on sarn density, distance from release, and direction, we perform high-precision measurements to characterize the consumption mechanism. Our results show that sarn consumption is a constant process, independent of the initial sarn amount, the distance the kiv travels before reaching the station, and the direction of the kiv's motion. We confirm that the amount of sarn consumed per passage is approximately 0.05 units. Furthermore, we find that the velocity-sarn relationship follows the model proposed by Achterberg (G01-P01).

## Results
We conducted a series of experiments using the `circuit` instrument with `fine` quality measurements. We varied the initial sarn amount $S$, the distance from the release station, and the direction of the kiv.

### 1. Independence of Sarn Density
We measured the sarn consumption for initial sarn amounts $S \in \{10, 20, 30\}$ at station 10. For each case, we released a kiv at station 9 (direction 1) and measured the change in sarn at station 10. Our results (see run ids run_a34f7ef9c5a5, run_048ef2278721, and run_7dff596e7193) show a consistent consumption of approximately 0.05 units per passage.

### 2. Independence of Distance
We investigated whether the distance from the kiv's release station affects the consumption amount. We compared consumption at station 10 for a kiv released at station 9 (distance 1) and a kiv released at station 0 (distance 10). Our results (run id run_81f66640b218) confirm that the consumption amount remains $\approx 0.05$ units.

### 3. Independence of Direction
We tested the consumption for kivs moving in both positive and negative directions. For a kiv moving through station 10, we compared direction 1 (entering via gate 9) and direction -1 (entering via gate 10). Our results (run id run_76ba26f01433) show that the consumption amount is consistent with the value found for direction 1.

### 4. Velocity Dynamics
We also verified the velocity model. The observed time $\Delta t$ spent by a kiv in a station with sarn $S$ is consistent with the model $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats (G01-P01).

## Conclusions
Our findings resolve several disputes regarding sarn consumption dynamics in the `circuit` instrument. We conclude that sarn consumption is a localized, constant-amount process triggered by the kiv's entry into a station.

1. The sarn consumption per kiv passage is approximately $0.05 \pm 0.01$ units.
2. Sarn consumption is independent of the initial sarn density $S$ at the station.
3. Sarn consumption is independent of the distance from the kiv's release station.
4. Sarn consumption is independent of the direction of kiv travel.
5. The velocity-sarn relationship is well-described by $\Delta t(S) = (1 + 0.05 S)^{-0.5}$.
