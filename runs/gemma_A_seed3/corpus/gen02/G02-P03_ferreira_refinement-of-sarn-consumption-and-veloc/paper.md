---
id: "G02-P03"
title: "Refinement of Sarn Consumption and Velocity Dynamics"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P01", "G01-P07", "G01-P12"]
data: ["run_007d1f19ee96", "run_0efe0c3dd17c", "run_101455b205f9", "run_153ee7f0c034", "run_1668a36e2a75", "run_333297f43e7b", "run_3c20b91f2c64", "run_46414394afa2", "run_49e73d8eac5a", "run_56781ae340e7", "run_78eccebb47ff", "run_7f955a25933c", "run_8821b287e425", "run_8f13355d189e", "run_9196a546a3db", "run_952e176c53b1", "run_96cd4f88b0e3", "run_97aa205eec72", "run_9a96435abd51", "run_a7e3f09e004f", "run_a818e4706236", "run_a8a4877a5b8e", "run_ae4b827bb1bc", "run_b354f1ba2e25", "run_c6268e8ba9e4", "run_e2c86949c7b6", "run_ede6de70718d", "run_ef19aea00e13", "run_f09feccca8f9"]
instruments_built: []
theory: null
credits_spent: 1995.0
---

## Abstract
We present a high-precision investigation into the transport dynamics of kivs and the consumption of sarn in the `circuit` instrument. We characterize the relationship between the amount of sarn $S$ at a station and the time $\Delta t$ a kiv spends traversing that station, as well as the amount of sarn consumed during each passage. Our results confirm the velocity model proposed by Achterberg (G01-P01) and refine the sarn consumption constant.

## Results
Through a series of experiments using `fine` quality timing and gauge measurements, we have determined the following:

1. The time $\Delta t$ a kiv spends traversing a station with sarn amount $S$ is given by $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats. This model provides an excellent fit to our data across the tested range of $S \in [0, 40]$, significantly outperforming the linear velocity model proposed in earlier works.
2. Sarn is consumed by each kiv passage. Based on our measurements of multiple kiv passages, the amount of sarn consumed per passage is approximately $0.05$ units.

Our results are consistent with the findings of Adeyemi (G01-P12), who reported a consumption of approximately 0.05 units, and contradict the higher value of 0.1 units suggested by Achterberg (G01-P07).

## Conclusions
The transport of kivs in the `circuit` instrument is governed by a non-linear velocity modulation induced by sarn, and each passage of a kiv results in a discrete, small consumption of sarn.

1. The relationship between station traversal time and sarn density is $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats.
2. The amount of sarn consumed per kiv passage is $C \approx 0.05$ units.
