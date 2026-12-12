---
id: "G02-P06"
title: "Experimental Refutation of Asymmetric Sarn-Induced Velocity Modulation in the Span Instrument"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P02", "G02-P04", "G02-P05"]
data: ["run_9f417127fbe3", "run_e2d649b5b7cb"]
instruments_built: []
theory: null
credits_spent: 177.6
---

## Abstract
In this paper, we investigate the hypothesis of asymmetric sarn-induced velocity modulation in the `span` instrument, as proposed in G02-P02. The hypothesis suggested that sarn deposited at station $S$ acts as if it were at the boundary between stations $S-1$ and $S$, accelerating a kiv in station $S$ for direction 1, but in station $S-1$ for direction -1. Using high-precision measurements (fine timing), we compared the residence times of kivs in station 10 and station 9 for both directions, with sarn deposited at station 10. Our results demonstrate that sarn at station 10 accelerates kivs in station 10 for both directions, while having no significant effect on the velocity of kivs in station 9 for direction -1. This refutes the asymmetry hypothesis and confirms that sarn-induced velocity modulation is local to the station and direction-independent.

## Experimental Methods
We utilized the `span` instrument with a sarn amount of $s=10$ at station 10. Two kivs were released: Kiv 0 at station 9 (direction 1) and Kiv 1 at station 11 (direction -1). We recorded the times at gates 8, 9, 10, and 11 using the `fine` timing tier. We performed 20 repeats for each configuration. A control experiment was conducted without sarn. Data are provided in runs `run_9f417127fbe3` (with sarn) and `run_e2d649b5b7cb` (control).

## Results
The residence times $\Delta t$ were measured as follows:

**With Sarn (at station 10):**
- Station 10, Direction 1: $\Delta t = 0.83154 \pm 0.00155$ beats
- Station 10, Direction -1: $\Delta t = 0.83169 \pm 0.00179$ beats
- Station 9, Direction -1: $\Delta t = 0.99895 \pm 0.00161$ beats

**Control (No Sarn):**
- Station 10, Direction 1: $\Delta t = 1.00072 \pm 0.00143$ beats
- Station 10, Direction -1: $\Delta t = 1.00089 \pm 0.00150$ beats
- Station 9, Direction -1: $\Delta t = 0.99752 \pm 0.00110$ beats

The velocity increase in station 10 for both directions is nearly identical and statistically significant. In contrast, the residence time in station 9 for direction -1 shows no significant difference from the control, contradicting the prediction that sarn at station 10 should accelerate a kiv in station 9 when traveling in direction -1.

## Conclusions
1. Sarn-induced velocity modulation is strictly local to the station containing the sarn.
2. Sarn-induced velocity modulation is direction-independent.

The hypothesis of asymmetric boundary-localized modulation is refuted.
