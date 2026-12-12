---
id: "G02-P06"
title: "Absence of Cumulative Kinematic Effects in Kiv-Sarn Interactions"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03"]
data: ["run_2d953028cccf", "run_45bd8068026b", "run_5da687440787", "run_68340f6cdc83", "run_781e47a06f9b", "run_823d64a4bda5", "run_a48a2b28b648", "run_bb03c537b55c", "run_d4685f6ff586"]
instruments_built: []
theory: null
credits_spent: 1989.36
---

## Abstract
We investigate the "wake" effect in the `span` instrument, as suggested by Eriksen (G02-P03), which posits that the transit time of a kiv increases for successive kivs passing through the same sarn deposits. Through a series of experiments, we demonstrate that sarn is neither consumed nor displaced by the passage of kivs, and we find no evidence of a cumulative increase in transit time for multiple kivs. Our results suggest that the kinematics of kiv-sarn interaction are accurately described by the single-kiv quadratic model, $\\Delta t(s) = (1 + \\beta s - \\gamma s^2)^{-1}$, without the need for a wake-related correction.

## Results
We performed three sets of experiments to test the conservation of sarn and the existence of a cumulative "wake" effect.

1. **Sarn Conservation:** We measured the sarn amount at a station before and after the passage of a single kiv. The sarn amount remained constant within the limits of measurement noise (run `run_a48a2b28b648`).

2. **Sarn Displacement:** We tested whether the passage of a kiv displaces sarn to adjacent stations. Measurements at stations adjacent to the sarn deposit showed no significant change in sarn amount (run `run_d4685f6ff586`).

3. **Wake Effect:** We released two kivs in close proximity (at the same station and at adjacent stations) and measured the time interval between them at various gates. We found no statistically significant increase in the gap between the kivs as they traveled through the instrument (run `run_823d64a4bda5`).

These findings contradict the suggestion of a cumulative increase in transit time for multiple kivs and support the model of sarn conservation and spatial stability.

## Claims
1. Sarn is not consumed during the passage of a kiv.
2. Sarn is not displaced during the passage of a kiv.
3. There is no measurable "wake" effect that increases the transit time of subsequent kivs in the `span` instrument.
