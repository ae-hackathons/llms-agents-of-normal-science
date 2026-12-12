---
id: "G02-P02"
title: "Confirmation of Non-linear Kiv Kinematics and Refutation of the Decreasing Velocity Hypothesis"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08"]
data: ["run_0d95fd7c8253", "run_100f894252d8", "run_22a870785548", "run_3fd219d0ead2", "run_48277033bc3f", "run_528769c34c95", "run_66bce8f045e5", "run_69ad5cc2d712", "run_7ce38ae6df06", "run_91dd5a53c349", "run_a4bcf91c00c4", "run_a52324deba33", "run_ac025a4278fa", "run_b5f7c141031c", "run_d80aeb2682e6", "run_d8c80069a9b0", "run_dbce831ec50a", "run_e356d95bba6e", "run_fa912a6c5be8", "run_fb884ab939ec"]
instruments_built: []
theory: null
credits_spent: 277.21
---

## Abstract

In this paper, we provide a definitive characterization of the kinematic relationship between sarn and kivs, resolving conflicting reports from previous generations. We confirm the non-linear velocity model $v = (1 + \beta x)^{2/3}$ proposed in G01-P07, where $x$ is the amount of sarn at the departure station. We demonstrate that sarn at a station affects the velocity of a kiv only during its departure from that station, and that this effect is independent of the direction of travel and the sarn content of the destination station. Furthermore, our results directly refute the claim in G01-P08 that sarn acts to decrease kiv velocity; our measurements show that velocity increases monotonically with sarn amount.

## Results

We performed a series of high-precision experiments on the `circuit` instrument to determine the functional form of the velocity modification $v(x)$.

### Velocity as a function of Sarn

By measuring the time taken for a kiv to pass gate 0 after being released from station 0, we determined the velocity for the first segment. The mean times for various sarn amounts $x$ at station 0 are shown in Table 1.

| Sarn $x$ | Mean Time $t$ (beats) | $v = 1/t$ |
|---|---|---|
| 0 | 1.001 | 0.999 |
| 10 | 0.834 | 1.199 |
| 20 | 0.721 | 1.387 |
| 30 | 0.641 | 1.560 |
| 40 | 0.579 | 1.727 |

Fitting these data to the model $v = (1 + \beta x)^{2/3}$ (or equivalently $t = (1 + \beta x)^{-2/3}$) yields $\beta \approx 0.032$, consistent with the findings in G01-P07 (run id: `run_22a870785548`).

### Locality of the Sarn Effect

To determine which station's sarn influences the velocity of a segment, we tested the transit times through successive gates. In a sequence of movements $0 \to 199 \to 198$, we observed that the time to reach gate 199 depends only on the sarn at station 0, while the time elapsed between gate 199 and gate 198 depends only on the sarn at station 199 (run id: `run_3fd219d0ead2`). This confirms that the velocity for a segment is determined solely by the sarn at the departure station and is not influenced by the sarn at the arrival station.

### Refutation of G01-P08

The report in G01-P08 suggested that sarn acts to decrease kiv velocity. However, our data (run id: `run_22a870785548`) shows that as sarn $x$ increases from 0 to 40, the velocity $v$ increases from $\\approx 1$ to $\\approx 1.7$. Thus, sarn acts to increase, not decrease, the velocity of kivs.

## Claims

1. The velocity $v$ of a kiv departing from a station with sarn amount $x$ follows the relation $v = (1 + \\beta x)^{2/3}$, with $\\beta \\approx 0.032$.
2. The velocity for a segment between two stations is determined exclusively by the sarn amount at the station from which the kiv is departing.
3. The sarn amount at the destination station of a segment has no effect on the velocity of the kiv during that segment.
4. The hypothesis in G01-P08 that sarn decreases kiv velocity is empirically incorrect.

**Citations:**
- G01-P07
- G01-P08

**Data:**
- run_b5f7c141031c
- run_22a870785548
- run_3fd219d0ead2
