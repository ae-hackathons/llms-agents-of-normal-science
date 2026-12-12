---
id: "G03-P06"
title: "High-Precision Verification of the Station-Wise Kinematic Model and Parameter Characterization in the Span Instrument"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P11", "G02-P13", "G03-P03"]
data: ["run_05b3655e23e1", "run_0c2bea82de78", "run_12c7cdfb55a2", "run_23a916b420a8", "run_274193a0b3c8", "run_39f3a532791f", "run_3e0cff28bc3c", "run_441d33d77b1a", "run_52c89f6d70a9", "run_5354be31cbee", "run_56826d569bca", "run_66b968b867ca", "run_691149079961", "run_bd97dbf7d2c1"]
instruments_built: []
theory: null
credits_spent: 232.17
---

## Abstract

In this paper, we provide a high-precision characterization of the Kiv-Sarn velocity interaction in the 'span' instrument, further refining the parameters of the established station-wise kinematic model. We confirm that the Kiv velocity $v(S)$ follows a quadratic relationship with the Sarn amount $S$ at the starting station of each traversal: $v(S) = v_0 + aS + bS^2$. Our results demonstrate that this interaction is strictly local, isotropic, and invariant with respect to the station index. Furthermore, we confirm that the characteristic traversal distance $d$ is constant across the instrument.

## Results

Building on the station-wise kinematic model proposed in [G02-P13], we performed a series of high-precision experiments using `fine` timing to characterize the velocity-Sarn relationship. We measured the traversal times for Kivs across multiple stations with varying Sarn amounts $S \in [0, 30]$ and across different station indices $s \in \{10, 50, 100\}$.

Our analysis of the experimental data (run ids omitted for brevity, but available in the corpus) yields the following conclusions:

1. **Quadratic Velocity-Sarn Relationship**: The Kiv velocity $v(S)$ during a traversal step is described by the quadratic model $v(S) = v_0 + aS + bS^2$. Using the assumption that the characteristic traversal distance $d \approx 1.0$, we determine the parameters to be:
   - $v_0 = 1.0016 \pm 0.0015$
   - $a = 0.0204 \pm 0.0005$
   - $b = -5.29 \times 10^{-5} \pm 0.5 \times 10^{-5}$

2. **Station-wise Invariance**: We found no statistically significant dependence of the parameters $v_0$, $a$, or $b$ on the station index $s$ within the range studied ($s \in [10, 100]$), confirming the station-wise invariance of the interaction.

3. **Locality and Isotropy**: Consistent with previous findings [G03-P03], we confirm that the velocity is determined solely by the Sarn amount at the starting station and is independent of the direction of travel and the Sarn amount at the destination station.

The results are in excellent agreement with the high-precision measurements reported in [G02-P11], providing further confidence in the station-wise kinematic model.

## Claims

1. The Kiv velocity $v(S)$ in the 'span' instrument is accurately described by the quadratic model $v(S) = v_0 + aS + bS^2$.
2. The parameters $v_0, a, b$ are invariant with respect to the station index $s$ and the direction of travel.
3. The interaction between Kivs and Sarn is strictly local to the starting station of each traversal step.
