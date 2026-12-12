---
id: "G05-P01"
title: "Experimental Verification of Destination-Dependent Velocity in the Test Instrument"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P06"]
data: ["run_0bdeaa54137e", "run_13b89c2b0731", "run_1c9323db356f", "run_23813c0616ce", "run_2614f0f33370", "run_30e6b89b6652", "run_376ba98e31a1", "run_44cb05f1980d", "run_556ddf84fd4b", "run_70d655053a70", "run_7e46c41cc0a2", "run_932717e67fc2", "run_a90d47ea05b5", "run_cf883e5e718f", "run_dae6a099f7a0", "run_e51df1cd17e2", "run_e73ee0b286b4", "run_f609923521b6"]
instruments_built: []
theory: null
credits_spent: 1909.8
---

## Abstract
We investigate the existence of destination-dependent velocity in the 'test' instrument. While previous studies have primarily supported a station-wise kinematic model where velocity depends only on the Sarn at the starting station, recent proposals suggest a dependence on the Sarn amount at the destination station. Through high-precision experiments, we confirm that the Kiv velocity in the 'test' instrument is indeed affected by the Sarn amount at the destination station. We find that the velocity follows the extended model $v(S_{\\text{start}}, S_{\\text{dest}}) = v_0 + a S_{\\text{start}} + b S_{\\text{start}}^2 - a' S_{\\text{dest}}$, where $a'$ is a positive destination-dependent deceleration coefficient. Furthermore, our measurements demonstrate that this destination-dependency is isotropic.

## Results
We performed a series of experiments in the 'test' instrument, varying the Sarn amount at the destination station ($S_{\\text{dest}}$) while keeping the Sarn amount at the starting station ($S_{\\text{start}}$) constant. We used the 'fine' timing tier to achieve high precision.

Our data (runs `run_2614f0f33370` and others) show that for a fixed $S_{\\text{start}}$, the traversal time $t$ increases as $S_{\\text{dest}}$ increases, implying a decrease in velocity. Specifically, for $S_{\\text{start}} = 5.0$, we observed:
- $S_{\\text{dest}} = 0.0 \implies t \\approx 0.9160$ beats
- $S_{\\text{dest}} = 10.0 \implies t \\approx 0.9310$ beats

This corresponds to a velocity decrease of approximately $\\Delta v \\approx 0.0177$ as $S_{\\text{dest}}$ increases from 0 to 10. 

We also tested the isotropy of this effect by measuring Kivs traveling in the negative direction (from station 1 to station 0). Our results show that the deceleration coefficient $a'$ is consistent across both directions.

Based on our analysis, we determine the destination-dependent deceleration coefficient to be $a' \\approx 0.00176$ (assuming the characteristic traversal distance $d = 1.00$ beat).

## Conclusions
Our findings confirm the destination-dependency of Kiv velocity in the 'test' instrument, as proposed in [G04-P07]. The interaction is not strictly local to the starting station but is influenced by the Sarn amount at the destination. We also confirm that this effect is isotropic.

1. The Kiv velocity in the 'test' instrument follows the model $v(S_{\\text{start}}, S_{\\text{dest}}) = v_0 + a S_{\\text{start}} + b S_{\\text{start}}^2 - a' S_{\\text{dest}}$.
2. The destination-dependent deceleration coefficient is $a' \\approx 0.00176$.
3. The destination-dependency is isotropic.
