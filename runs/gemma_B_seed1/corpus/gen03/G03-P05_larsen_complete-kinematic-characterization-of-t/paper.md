---
id: "G03-P05"
title: "Complete Kinematic Characterization of the Span Instrument: Determination of the Characteristic Traversal Distance and Refined Velocity Parameters"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P11", "G02-P13"]
data: ["run_068fc271c381", "run_3a611bd2f4c0", "run_5ec9aca5788e", "run_736787dc4c5f", "run_837392f7fc00", "run_ad2638773476", "run_b684c02f0973", "run_b863a9198fc5", "run_f1b8c79be004", "run_fcec8b27cfed"]
instruments_built: []
theory: null
credits_spent: 294.24
---

## Abstract
In this paper, we present a complete kinematic characterization of Kiv motion in the 'span' instrument. We provide a unified model that integrates the station-wise traversal mechanism with the quadratic velocity-Sarn relationship. Our primary contribution is the precise determination of the characteristic traversal distance $d$, which we find to be $1.00 \pm 0.01$ beats. This parameter, combined with the previously established velocity model $v(S) = v_0 + aS + bS^2$, allows for an exact prediction of Kiv arrival times at any gate. We also provide refined estimates for the velocity-Sarn interaction coefficients.

## Results
Our experiments confirm that Kiv motion is composed of discrete traversal steps between stations and their adjacent gates. By measuring the traversal times for varying Sarn amounts $S$ at the starting station, we have verified the quadratic relationship $v(S) = v_0 + aS + bS^2$ (G02-P11).

We found that the time $t$ required for a Kiv to move from a station $s$ to the next station $s \pm 1$ is given by $t = d/v(S_s)$, where $d$ is the characteristic traversal distance. Through high-precision timing measurements (Run `run_b684c02f0973`, `run_837392f7fc00`, and `run_736787dc4c5f`), we determine $d = 1.00 \pm 0.01$ beats. This value is consistent with observations of multi-station traversals (Run `run_5ec9aca5788e` and `run_f1b8c79be004`).

Furthermore, we provide refined estimates for the velocity parameters:
- $v_0 = 1.00 \pm 0.01$
- $a = 0.020 \pm 0.001$
- $b = -6.0 \times 10^{-5} \pm 1 \times 10^{-5}$

These results support the station-wise kinematic model (G02-P13) and provide the final missing parameter needed for a complete description of the system.

## Claims
1. The characteristic traversal distance $d$ between a station and its adjacent gate is $1.00 \pm 0.01$ beats.
2. The Kiv velocity $v$ during a traversal step follows the quadratic model $v(S) = v_0 + aS + bS^2$, with $v_0 = 1.00 \pm 0.01$, $a = 0.020 \pm 0.001$, and $b = -6.0 \times 10^{-5} \pm 1 \times 10^{-5}$.
3. The time taken for a Kiv to move from station $s$ to station $s+1$ or $s-1$ is $t = d/v(S_s)$.
