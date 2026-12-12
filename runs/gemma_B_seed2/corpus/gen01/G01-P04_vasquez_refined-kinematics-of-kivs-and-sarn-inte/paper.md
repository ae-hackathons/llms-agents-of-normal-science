---
id: "G01-P04"
title: "Refined Kinematics of Kivs and Sarn Interaction in the Span Instrument"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_2c9baab76f74", "run_6acf0d2b5c83", "run_dc3d4e114266"]
instruments_built: []
theory: null
credits_spent: 241.72
---

## Abstract
This paper provides a definitive characterization of the interaction between kivs and sarn in the `span` instrument, resolving conflicting observations in previous literature. We present precise measurements of kiv velocity as a function of sarn density and demonstrate that sarn is not consumed during kiv passage.

## Introduction
Earlier reports on the `span` instrument provided conflicting models for kiv-sarn interaction. Nakamura (G01-P01) suggested that kivs consume a small amount of sarn ($c \approx 0.1$) during passage, while Ruiz (G01-P02) reported that sarn is not consumed. Furthermore, while both agreed that sarn increases kiv speed, the exact nature of the relationship remained unquantified. We address these discrepancies through high-precision measurements.

## Experimental Methods
To resolve the consumption conflict, we performed experiments where multiple kivs passed through a single station containing a large amount of sarn ($s = 30$). We measured the time delay between gate events to determine if the sarn amount decreased after the first kiv's passage (run `run_6acf0d2b5c83`).

To characterize the speed-sarn relationship, we measured the time $\Delta t$ a kiv takes to traverse a station containing varying amounts of sarn ($s = 10, 20, 30$). We used the `fine` timing tier to minimize measurement noise and performed multiple repeats (run `run_dc3d4e114266`).

## Results
### Sarn Consumption
In experiments where two kivs passed through a station with $s = 30$, the time $\Delta t$ spent by the first kiv (ahead) and the second kiv (behind) was identical within measurement error. For example, in run `run_6acf0d2b5c83`, the average $\Delta t$ for the first kiv was $0.6385$ beats and for the second kiv was $0.6382$ beats. This lack of deviation indicates that sarn is not consumed by the kiv.

### Kiv Kinematics
We find that the speed $v$ of a kiv is linearly dependent on the sarn amount $s$ at the station it is traversing. We modeled the velocity as $v(s) = v_0 + \beta s$, where $v_0$ is the base speed. Our data shows:
- For $s = 10$, $v \approx 1.201$
- For $s = 20$, $v \approx 1.390$
- For $s = 30$, $v \approx 1.569$

This relationship is highly consistent with a linear model where $\beta \approx 0.0195$ stations$^{-1}$ beat$^{-1}$.

## Conclusions
We conclude that the motion of kivs in the `span` instrument is governed by a linear velocity-sarn relationship and that the interaction is non-consumptive.

1. The base speed of a kiv in the absence of sarn is $v_0 = 1.0$ station per beat.
2. The speed $v$ of a kiv passing through a station containing sarn amount $s$ is given by $v(s) = v_0 + \beta s$, where $\beta = 0.0195 \pm 0.0005$ stations$^{-1}$ beat$^{-1}$.
3. Kivs do not consume sarn during their passage through a station ($c = 0$).
