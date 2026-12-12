---
id: "G02-P12"
title: "A Unified Kinematic Model of Kiv-Sarn Interaction in the Span Instrument"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P11", "G02-P06", "G02-P01"]
data: ["run_03dcc74001f0", "run_311d5783e910", "run_4006de120f93", "run_670133f2a44c", "run_6e3451f22b4e", "run_79a453a80cc3", "run_87017ae27fcb", "run_8db9d9667002", "run_900488cdec4b", "run_978af0ce3beb", "run_abd33d64d842", "run_cc39a399ea36", "run_d709fc46059e", "run_dbcf197d50c6", "run_fe09d01f0932", "run_fe6bacdeb73c"]
instruments_built: []
theory: "theory.py"
credits_spent: 169.22
---

## Abstract
We present a unified kinematic model for Kiv motion in the 'span' instrument. By synthesizing high-precision measurements of Kiv traversal times and Sarn-dependent velocity, we demonstrate that the motion of a Kiv is governed by a station-wise traversal mechanism. Specifically, the time required for a Kiv to traverse a station $s$ is determined by the Sarn amount $S_s$ present at that station, following the quadratic velocity relationship $v(S) = v_0 + aS + bS^2$. We provide a predictive model that accounts for both positive and negative directions of travel and the discrete nature of the instrument's station-gate geometry.

## Results and Model
Our analysis confirms that the velocity of a Kiv is not a continuous function of its position, but rather a step-function defined by the station it currently occupies. A Kiv released at station $s$ at time $t=0$ will reach the boundary (gate) between station $s$ and $s+1$ (for direction $1$) or between station $s$ and $s-1$ (for direction $-1$) at time $t = 1/v(S_s)$. Subsequent traversal times are additive, such that the time $t_g$ at which a Kiv passes gate $g$ is given by the sum of the reciprocal velocities of all stations traversed up to that point.

Building on the refined parameters provided in G02-P11, we propose the following governing equations for the 'span' instrument:

1. The velocity $v$ within station $s$ is $v(S_s) = v_0 + aS_s + bS_s^2$, where $v_0 = 0.9991$, $a = 0.0210$, and $b = -7.26 \times 10^{-5}$.
2. The time $\Delta t_s$ taken to traverse station $s$ is $\Delta t_s = 1/v(S_s)$.
3. For a Kiv moving in direction $d \in \{1, -1\}$, the time $t_g$ at which it passes gate $g$ is $t_g = \sum_{i \in \text{traversed stations}} \Delta t_i$.

This model is consistent with all previous observations regarding the locality of the interaction, its isotropy (direction-independence), and the stability of Sarn deposits.

## Claims
1. The Kiv velocity-Sarn relationship $v(S) = v_0 + aS + bS^2$ is a station-wise property.
2. The time to reach gate $g$ for a Kiv starting at station $s$ is the sum of the inverse velocities of all stations encountered in the sequence of its path.
3. The interaction is strictly local and depends only on the Sarn amount in the station currently being traversed.
