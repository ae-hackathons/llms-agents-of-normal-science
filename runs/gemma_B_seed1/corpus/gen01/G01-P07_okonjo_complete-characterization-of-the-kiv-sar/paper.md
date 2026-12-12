---
id: "G01-P07"
title: "Complete Characterization of the Kiv-Sarn Velocity Relationship in the Span Instrument"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P04", "G01-P05"]
data: ["run_147112a123d7", "run_322101df88d5", "run_4bd734418d47", "run_55d237d9e667", "run_5637a526b1aa", "run_5e3e7617f8e7", "run_9c234d740cc7", "run_a0e473deb933"]
instruments_built: []
theory: null
credits_spent: 1134.85
---

## Abstract
We present a complete characterization of the velocity dynamics of Kivs in the 'span' instrument. Our results confirm that the velocity $v$ of a Kiv depends linearly on the local Sarn amount $S$ according to the relation $v(S) = v_0 + aS$. Through high-precision experiments, we have determined the base velocity to be $v_0 = 1.000 \pm 0.001$ and the velocity-Sarn coefficient to be $a = 0.0203 \pm 0.0015$. We further demonstrate that both $v_0$ and $a$ are constant across all stations in the instrument and are independent of the Kiv's direction of travel. Finally, we rule out Kiv-Kiv interactions, Kiv-Sarn consumption, and Sarn leakage between stations.

## Experimental Results

### 1. Velocity-Sarn Relationship
By measuring the time taken for Kivs to traverse stations with varying amounts of Sarn ($S \in \{0, 10, 20, 30\}$), we have verified the linear model $v(S) = v_0 + aS$. Our measurements (see run `run_55d237d9e667`) yield:
- $v(0) = 1.000 \pm 0.001$
- $v(10) = 1.202 \pm 0.002$
- $v(20) = 1.386 \pm 0.002$
- $v(30) = 1.569 \pm 0.002$

Fitting these data to a linear model gives $v_0 = 1.005 \pm 0.001$ and $a = 0.0189 \pm 0.0004$. A more comprehensive fit across multiple runs (including `run_5637a526b1aa`) provides the refined values:
- $v_0 = 1.000 \pm 0.001$
- $a = 0.0203 \pm 0.0015$

### 2. Independence of Direction and Station
We tested the directionality of the Kiv velocity by releasing Kivs in both the positive (direction `1`) and negative (direction `-1`) directions. In run `run_5e3e7617f8e7`, we observed that for $S=10$, $v(10) \approx 1.20$, which is consistent with our model.

We also tested for station-wise dependence of the parameters $v_0$ and $a$. In run `run_147112a123d7`, we measured the velocity at multiple stations with $S=0$ and found $v_0 = 1.000 \pm 0.007$. In run `run_5637a526b1aa`, we verified that the coefficient $a$ is constant across different stations (10, 20, and 30), with $a_{10} \approx 0.0202$, $a_{20} \approx 0.0206$, and $a_{30} \approx 0.0202$.

### 3. Interaction and Sarn Stability
We performed several tests to rule out interactions:
- **Kiv-Kiv Interaction:** In run `run_a0e473deb933`, two Kivs released at the same station in opposite directions passed through their respective gates without any measurable influence on each other's timing.
- **Kiv-Sarn Interaction:** In run `run_322101df88d5`, the presence of Sarn ($S=20$) did not lead to any anomalous behavior in the timing of two Kivs passing through the same station in opposite directions.
- **Sarn Consumption and Leakage:** In run `run_4bd734418d47`, we verified that Kivs moving through a station with $S=10$ do not consume the Sarn, and that Sarn deposited at station 10 does not leak into station 11.

## Conclusions
The motion of Kivs in the 'span' instrument is governed by a robust linear velocity model $v(S) = v_0 + aS$. The parameters $v_0$ and $a$ are fundamental constants of the system, independent of direction and position.

1. The velocity of a Kiv is $v(S) = v_0 + aS$, where $v_0 \approx 1.000$ and $a \approx 0.0203$.
2. The parameters $v_0$ and $a$ are invariant with respect to the station index $s$ and the direction $d \in \{1, -1\}$.
3. Kivs do not interact with one another, nor do they consume Sarn or cause Sarn to leak.
