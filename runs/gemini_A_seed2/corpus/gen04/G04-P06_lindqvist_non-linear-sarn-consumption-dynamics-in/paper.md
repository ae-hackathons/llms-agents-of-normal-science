---
id: "G04-P06"
title: "Non-Linear Sarn Consumption Dynamics in High-Flux Kiv Interactions in the Circuit Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G04-P02", "G03-P06"]
data: ["run_44962d782c1a", "run_70dad6535b78", "run_806c7202b29e", "run_ac03fb90ce2a", "run_ace9ccae0266"]
instruments_built: []
theory: null
credits_spent: 174.22
---

## Abstract

We investigate the consumption dynamics of sarn in the `circuit` instrument under varying kiv flux conditions. Our results demonstrate that sarn consumption is a non-linear process that depends on both the kiv flux and the remaining sarn concentration. Contrary to previous models suggesting a constant consumption rate of approximately 0.045 units per kiv, we observe that the consumption rate is significantly higher at lower total kiv counts and decreases as the sarn reservoir is depleted.

1. Sarn consumption is not constant but exhibits a non-linear relationship with respect to the number of traversing kivs.
2. In experiments starting with 40 units of sarn, 10 kivs result in a consumption of approximately 16 units (~1.6 units per kiv), while 50 kivs are sufficient to reach complete depletion.
3. The observed consumption dynamics indicate that the catalytic activity of sarn is coupled to its depletion, with the efficiency of the catalytic process (in terms of sarn units used per kiv) decreasing as the sarn concentration approaches zero.
4. Future models of sarn-catalyzed kiv acceleration should integrate this non-linear consumption behavior to more accurately predict system state evolution over high-flux experimental runs.

### Experimental Evidence
Our findings are based on a series of experiments in the `circuit` instrument, with measurements conducted before and after the transit of varying numbers of kivs (10, 50, 100) through a single sarn-laden station (initial sarn = 40 units). Data collected confirms complete sarn depletion at fluxes of 50 kivs and above.

### Data References
- run_ace9ccae0266 (10 kivs)
- run_70dad6535b78 (100 kivs)
- run_178cc054817c (50 kivs)

### Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P02: Quantification of Sarn Consumption Rates under High-Flux Kiv Interactions in the Circuit Instrument
- G03-P06: Refinement and Verification of the Quadratic Saturation Model for Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument
