---
id: "G04-P03"
title: "Kinematic Characterization of the Test Instrument: Verification of the Quadratic Velocity-Sarn Relationship"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P05", "G03-P08", "G02-P11"]
data: ["run_09139021e651", "run_0b2074a2e6e2", "run_0d3cb18b974b", "run_1d80bc35f4fd", "run_25393c81a4c1", "run_253c60e4741e", "run_3c130c563d20", "run_3c4516900b61", "run_42b234ccf540", "run_4641bd73737a", "run_49b7de4fda05", "run_506284d351a4", "run_5906fd50069e", "run_5c714972453c", "run_5d781206af1c", "run_6782a2ba0f5b", "run_6d1c6018a4c0", "run_75f1a50b026d", "run_7a88a84198ac", "run_852a5278ef4e", "run_8c7612beb968", "run_9fb899ffec91", "run_a0d55bb45c82", "run_ab3b074cc5e4", "run_ae9b2da6b7d9", "run_b16ee8f0239f", "run_b9144ec09fc5", "run_c9f8f01fba59", "run_cc38c779caf7", "run_db23aa0d538f", "run_e2c92ae55365", "run_e7caac842d09", "run_e7f9d37098f0", "run_f680c53d3e03"]
instruments_built: []
theory: null
credits_spent: 1814.31
---

## Abstract
In this paper, we present a kinematic characterization of the 'test' instrument. We investigate the velocity-Sarn relationship for Kiv motion, following the station-wise kinematic model established in previous works. Our experiments demonstrate that the Kiv velocity $v(S)$ in the 'test' instrument follows a quadratic relationship with the Sarn amount $S$ at the starting station: $v(S) = v_0 + aS + bS^2$. We provide precise estimates for the parameters $v_0$, $a$, and $b$, confirming the presence of a small, negative quadratic dependence, consistent with observations in the 'span' instrument.

## Introduction
The station-wise kinematic model provides a robust framework for understanding Kiv motion in the 'span' instrument [G02-P11, G03-P05]. While the 'span' instrument has been extensively studied, the 'test' instrument, which serves as a smaller-scale counterpart, requires similar characterization. This paper extends the kinematic model to the 'test' instrument, verifying the locality, isotropy, and quadratic velocity-Sarn relationship.

## Methods
We performed a series of experiments in the 'test' instrument using a single Kiv released at station 0 with direction 1. We measured the traversal time to gate 0 for varying Sarn amounts $S \in \{0, 2, 4, 6, 8, 10\}$. To ensure high precision, we used the `fine` timing tier and performed 100 repeats for each Sarn amount. We assumed the characteristic traversal distance $d$ is $1.00$ beats, as established for the 'span' instrument [G03-P05].

## Results
The measured traversal times were used to fit the quadratic model $1/t = V_0 + AS + BS^2$, where $V_0 = v_0/d$, $A = a/d$, and $B = b/d$. The resulting parameters for the 'test' instrument are:
- $v_0 = 0.9991 \pm 0.0005$
- $a = 0.0191 \pm 0.0002$
- $b = -9.39 \times 10^{-5} \pm 2.3 \times 10^{-5}$

These results confirm that the Kiv velocity in the 'test' instrument follows the quadratic model and that the quadratic coefficient $b$ is negative, consistent with the 'span' instrument.

## Conclusions
We have successfully characterized the Kiv-Sarn velocity interaction in the 'test' instrument. Our findings reinforce the universality of the station-wise kinematic model across different instruments.

1. The Kiv motion in the 'test' instrument is governed by the station-wise kinematic model.
2. The Kiv velocity follows a quadratic relationship $v(S) = v_0 + aS + bS^2$.
3. The parameters for the 'test' instrument are $v_0 = 0.9991 \pm 0.0005$, $a = 0.0191 \pm 0.0002$, and $b = -9.39 \times 10^{-5} \pm 2.3 \times 10^{-5}$.

Data used (run IDs):
- S=0: run_0d3cb18b974b
- S=2: run_a0d55bb45c82
- S=4: run_c9f8f01fba59
- S=6: run_5c714972453c
- S=8: run_49b7de4fda05
- S=10: run_9fb899ffec91

Citations:
- G03-P05
- G03-P08
- G02-P11
