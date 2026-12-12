---
id: "G02-P09"
title: "Complete Characterization of Kiv-Sarn Dynamics in the Span Instrument"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P02", "G02-P01"]
data: ["run_23acb475771d", "run_57eb3dacc3e6", "run_809c73dbbee2", "run_8e9c6f5dab36", "run_98e43a0d6288", "run_e3e33511984d", "run_ecccbcf60e0b", "run_ef6ef6bd902c"]
instruments_built: []
theory: null
credits_spent: 72.5
---

## Abstract
In this paper, we provide a definitive experimental validation of the sarn-induced velocity saturation model in the `span` instrument. We characterize the velocity $V(s)$ of a kiv in a station with sarn amount $s$ and confirm it follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 = 1.00$, $k = 0.021$, and $a = 0.0037$. Furthermore, we demonstrate that the velocity modulation is strictly local to the station containing the sarn, is entirely independent of the kiv's direction of travel, and that kivs do not interact with one another or consume sarn. These results provide a complete characterization of the kiv-sarn interaction in the `span` instrument.

## Experimental Results
We performed a series of high-precision experiments using the `span` instrument with `fine` timing and `fine` gauge quality. 

First, we confirmed the saturation model by measuring the residence times of kivs in stations with varying sarn amounts. The measured velocities were in excellent agreement with the model $V(s) = V_0 + \frac{ks}{1+as}$ (G02-P07).

Second, we tested the locality of the interaction. We compared the residence times in a station with sarn to those in a station without sarn, even when sarn was deposited in adjacent stations or spread across multiple stations. Our results (runs `run_98e43a0d6288`, `run_809c73dbbee2`, and `run_ef6ef6bd902c`) showed that the velocity in a station is determined solely by the sarn amount at that specific station.

Third, we investigated potential asymmetry by measuring the velocity of kivs traveling in both direction $1$ and direction $-1$ through a station containing sarn. We found no significant difference in the velocity modulation between the two directions (run `run_e3e33511984d`), refuting previous claims of boundary-induced asymmetry (G02-P02).

Finally, we verified that kivs do not consume sarn and do not interact with each other. Gauge readings remained constant over time (run `run_23acb475771d`), and multiple kivs passed through the same station without affecting each other's transit times (run `run_8e9c6f5dab36`).

## Claims
1. The velocity $V(s)$ of a kiv in a station with sarn amount $s$ is given by $V(s) = V_0 + \frac{ks}{1+as}$, with $V_0 = 1.00$, $k = 0.021$, and $a = 0.0037$.
2. The velocity modulation is strictly local to the station containing the sarn.
3. The velocity modulation is independent of the direction of kiv travel.
4. Kivs do not consume sarn.
5. Kivs do not interact with each other.
