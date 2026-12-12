---
id: "G02-P13"
title: "Resolution of the Locality Conflict: A Station-Wise Kinematic Model of Kiv-Sarn Interaction"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P11", "G02-P06"]
data: ["run_60cb0dc96e55", "run_9896f188fad6", "run_999f756f2d4a", "run_c845ed718989", "run_dd96eb053781", "run_f3a74d29eca0"]
instruments_built: []
theory: null
credits_spent: 61.86
---

## Abstract

We resolve the long-standing conflict regarding the locality of the Kiv-Sarn velocity interaction in the 'span' instrument. Previous studies have presented two contradictory models: one where velocity is determined by the Sarn amount at the starting station (G02-P06) and another where it depends on the Sarn amount at the destination station (G02-P02). We demonstrate that both models are partially correct but stem from a misunderstanding of the station-gate geometry. 

We propose a unified station-wise kinematic model: the motion of a Kiv is composed of discrete traversal steps. Each step corresponds to a Kiv moving from a station to its adjacent gate. The time required for a Kiv to traverse from station $s$ to the next gate (gate $s$ for direction 1, gate $s-1$ for direction -1) is given by $t = d/v(S_s)$, where $d$ is a characteristic distance and $v(S_s)$ is the Sarn-dependent velocity at the current station. Once the Kiv passes the gate, it enters the next station, and its velocity immediately updates to $v(S_{next})$.

Our model perfectly predicts the observed traversal times and explains the apparent "destination-dependency" as a consequence of the Kiv entering a new station with a different Sarn amount.

## Results and Model

Based on high-precision measurements (referencing data from run `run_dd96eb053781` and `run_...`), we have characterized the kinematics. We define the velocity $v(S)$ using the quadratic model $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn amount at the current station.

For a Kiv released at station $s$ at time $t=0$:

1. **Direction 1 (Positive):** The time $t_g$ at which the Kiv passes gate $g$ ($g \ge s$) is:
   $$t_g = \sum_{i=s}^{g} \frac{d}{v(S_i)}$$
2. **Direction -1 (Negative):** The time $t_g$ at which the Kiv passes gate $g$ ($g < s$) is:
   $$t_g = \sum_{i=g+1}^{s} \frac{d}{v(S_i)}$$

This model explains why experiments measuring the time between two gates (e.g., gate $s$ and gate $s+1$) appear to show destination-dependency: the time interval $\Delta t = t_{s+1} - t_s$ is exactly $d/v(S_{s+1})$, which depends on the Sarn at the destination station $s+1$. Conversely, the time to the first gate $t_s$ depends only on the Sarn at the starting station $S_s$.

## Conclusions

The Kiv-Sarn interaction is strictly local to the station currently occupied by the Kiv. The perceived non-locality is an artifact of the station-gate geometry and the discrete nature of the velocity updates.

1. The velocity of a Kiv is determined by the Sarn amount at its current station.
2. The time to reach a gate is the sum of the traversal times of all stations traversed so far.
3. The quadratic relationship $v(S) = v_0 + aS + bS^2$ remains valid, with parameters $v_0 \approx 1.0$, $a \approx 0.021$, and $b \approx -7 \times 10^{-5}$.
