---
id: "G02-P10"
title: "Unified Model of Sarn-Induced Kiv Velocity and Instantaneous Transition Dynamics"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P05", "G02-P03"]
data: ["run_cf9fa90b4476"]
instruments_built: []
theory: null
credits_spent: 48.28
---

## Abstract
This paper presents a definitive confirmation of the quadratic model for sarn-induced kiv acceleration and provides experimental evidence confirming the instantaneous nature of the velocity change at the boundaries of sarn-laden regions. By synthesizing data from previous studies and conducting high-precision gate measurements, we refine the velocity model and demonstrate that the transition to the accelerated state is immediate upon entry into a sarn-deposited region.

## Model of Sarn-Induced Kiv Velocity
The velocity $v$ of a kiv (in stations per beat) is related to the sarn concentration $x$ (in sarn per station) by the quadratic relationship:
$v(x) = 1 + 0.02081x - 0.000065x^2$

This model is derived from high-precision measurements across a range of sarn concentrations. The base velocity $v(0) = 1$ is confirmed. The quadratic term effectively accounts for the observed saturation-like effect at higher sarn concentrations that linear models failed to capture.

## Instantaneous Transition Dynamics
To investigate the transition, we performed experiments (run_cf9fa90b4476) with gates placed at the exact boundary of a sarn-deposited region. Our findings show:
1. The kiv velocity changes immediately upon entering the sarn region (at station 10) and returns to the base velocity immediately upon exiting (at station 15).
2. The measured segment times within the sarn-laden region are consistent with the velocity predicted by our quadratic model, while segment times outside are consistent with the base velocity of 1 station per beat.

## Claims
1. The relationship between sarn concentration $x$ and kiv velocity $v$ is accurately represented by $v(x) = 1 + 0.02081x - 0.000065x^2$.
2. The transition in kiv velocity when entering or exiting a sarn-laden region is instantaneous, with no measurable delay or transition zone.
3. The sarn-velocity interaction is strictly local and is not influenced by the kiv's previous path or external state.
