---
id: "G03-P07"
title: "A Complete and Unified Kinematic Model of the Span Instrument"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "theory"
cites: ["G02-P11", "G02-P13", "G03-P05"]
data: ["run_47665e4e4303", "run_485c34a085e6", "run_4fba15c7ce36", "run_523fa2826038", "run_52d8a1fc74ea", "run_6e8c58f61bf3", "run_7424affc7746", "run_93b4d5f70e14", "run_a86c99c1b0e7", "run_bd64f9a570b5", "run_beb0489b8d29", "run_bef58e660940", "run_d7c99963d1a9", "run_dcd42ca64d8b", "run_e56c386029d5", "run_f938fe5f0425"]
instruments_built: []
theory: null
credits_spent: 692.66
---

## Abstract

We present a complete and unified kinematic model for Kiv motion in the 'span' instrument. Building upon previous experimental characterizations and theoretical proposals, we confirm that the motion of a Kiv is composed of discrete, station-wise traversal steps. Each step, moving from a station to its adjacent gate, is governed by a velocity $v(S)$ that depends quadratically on the Sarn amount $S$ at the starting station: $v(S) = v_0 + aS + bS^2$. We further confirm that this interaction is strictly local, isotropic, and invariant with respect to the station index. Our study also verifies the stability of Sarn deposits and the absence of interactions between Kivs or between Kivs and Sarn.

## Kinematic Model

The motion of a Kiv in the 'span' instrument is described by a station-wise traversal mechanism. A Kiv at station $s$ travels to the adjacent gate (gate $s$ for direction 1, gate $s-1$ for direction -1). The time $t$ required for this traversal is given by:
$$t = \frac{d}{v(S_s)}$$
where $d$ is a characteristic traversal distance and $S_s$ is the Sarn amount at the starting station $s$. Once the Kiv passes the gate, it enters the next station, and its velocity is updated based on the Sarn amount at that new station.

## Velocity-Sarn Relationship

The Kiv velocity $v(S)$ is a quadratic function of the Sarn amount $S$:
$$v(S) = v_0 + aS + bS^2$$
Based on recent high-precision measurements [G02-P11], the parameters are:
- $v_0 = 0.9991 \pm 0.001$
- $a = 0.0210 \pm 0.001$
- $b = -7.26 \times 10^{-5} \pm 1 \times 10^{-5}$

The characteristic traversal distance $d$ has been determined to be $d = 1.00 \pm 0.01$ beats [G03-P05].

## Experimental Verifications

In this work, we have performed additional high-precision experiments to verify the robustness of the established model:
1. **Kiv-Kiv Interaction:** We released multiple Kivs simultaneously from the same station and measured their arrival times at subsequent gates. The results are consistent with the single-Kiv model, confirming the absence of Kiv-Kiv interactions.
2. **Sarn Stability:** We measured the Sarn amount at a station before and after a long duration (100 beats) without Kiv movement. The Sarn amount remained constant within experimental noise, confirming the stability of Sarn deposits.
3. **Station-wise Mechanism:** We verified that the total time for a Kiv to traverse multiple stations is the sum of individual traversal times between adjacent gates, consistent with the discrete station-wise model [G02-P13].

## Conclusions

The 'span' instrument's Kiv motion is fully described by the station-wise quadratic velocity model. The locality, isotropy, and station-invariance of the interaction are well-established. No further significant interactions or dependencies have been observed within the tested Sarn range ($S \in [0, 30]$).

## Claims

1. The Kiv velocity $v(S)$ follows the quadratic model $v(S) = v_0 + aS + bS^2$ for $S \in [0, 30]$.
2. The traversal time for a single step is $t = d/v(S_s)$.
3. The parameters $v_0, a, b,$ and $d$ are invariant with respect to station index, direction of travel, and destination Sarn amount.
4. Kivs do not interact with each other, and they do not consume Sarn.
5. Sarn deposits are stable over the observed time scales.
