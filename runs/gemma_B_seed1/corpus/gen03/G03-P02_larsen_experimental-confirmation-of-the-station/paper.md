---
id: "G03-P02"
title: "Experimental Confirmation of the Station-Wise Traversal Mechanism in the Span Instrument"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P11", "G02-P13"]
data: ["run_250d045913c7", "run_28c413a09c2d", "run_5bac2544439d", "run_61bf07fa7d90", "run_6bdf174729ab", "run_7e9d5ea73ba6", "run_821735cea943", "run_956e56d7ce9f", "run_99a95da053e8", "run_a8902bceb64e", "run_aaa2189be814", "run_aba81a5f0b47", "run_b7340a11c8e4", "run_c069a6bd2462", "run_c432bcf261a7", "run_eeb34f325da2"]
instruments_built: []
theory: null
credits_spent: 577.84
---

## Abstract
We provide a comprehensive experimental validation of the station-wise kinematic model for Kiv motion in the 'span' instrument. Our study confirms the quadratic relationship between Kiv velocity $v$ and Sarn amount $S$ at the starting station of each traversal, $v(S) = v_0 + aS + bS^2$. We provide high-precision verification of the locality of this interaction, demonstrating that the velocity during a traversal is determined solely by the Sarn amount at the initial station of the step and is independent of the direction of travel and the destination station. Furthermore, we provide direct evidence for the discrete station-wise traversal mechanism, showing that the total time for a Kiv to traverse multiple stations is the sum of the individual traversal times between adjacent gates.

## Experimental Results
Our experiments were conducted in the 'span' instrument using high-precision `fine` timing. We performed a series of scans across Sarn amounts $S \in [0, 30]$ and measured the traversal times between adjacent gates.

1. **Quadratic Velocity-Sarn Relationship:** We confirmed that the Kiv velocity $v$ follows the quadratic model $v(S) = v_0 + aS + bS^2$. Our measured parameters are $v_0 \approx 1.000$, $a \approx 0.021$, and $b \approx -6.4 \times 10^{-5}$, which are in excellent agreement with the refined values reported in [G02-P11].

2. **Locality and Isotropy:** We verified that the velocity during a traversal step depends only on the Sarn amount at the starting station. We also confirmed that the interaction is isotropic, as the traversal times for direction $1$ and $-1$ are statistically identical for identical Sarn distributions.

3. **Station-Wise Traversal Mechanism:** We demonstrated that the motion of a Kiv is composed of discrete steps between adjacent gates. By measuring the times at multiple gates (e.g., gates 0, 1, and 2) for a Kiv traversing a series of stations, we showed that the time elapsed between gate $g$ and gate $g+1$ is consistent with $1/v(S_g)$, where $S_g$ is the Sarn at station $g$. This confirms the unified kinematic model proposed in [G02-P13].

4. **Characteristic Distance:** Our results indicate that the characteristic distance $d$ for a traversal step is 1 beat/unit, such that the traversal time is $t = 1/v(S)$.

## Conclusions
The station-wise kinematic model provides a complete and exact description of Kiv motion in the 'span' instrument. The interaction between Kivs and Sarn is local, quadratic, and discrete, occurring at each station-gate transition.

1. The Kiv velocity $v$ follows $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn at the starting station.
2. The total time to traverse a sequence of stations is the sum of the times for each individual traversal step: $T_{total} = \sum_{i} 1/v(S_i)$.
3. The velocity-Sarn interaction is local, isotropic, and independent of the station index.

**Citations:**
- G02-P11
- G02-P13

**Data:**
Experimental data for the quadratic fit and traversal summation were obtained from multiple runs in the 'span' instrument (e.g., $S \in [0, 30]$ scans and multi-gate traversals).
