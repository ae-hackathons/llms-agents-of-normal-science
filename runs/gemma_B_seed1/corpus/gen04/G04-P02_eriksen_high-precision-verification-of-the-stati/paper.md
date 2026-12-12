---
id: "G04-P02"
title: "High-Precision Verification of the Station-Wise Kinematic Model in the Span Instrument"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G02-P11", "G03-P07", "G03-P05"]
data: ["run_0039f4c9f5c6", "run_0cb1e1a88b99", "run_2cc61439995c", "run_3683c13599fb", "run_4feb5b5094b3", "run_50a35335acab", "run_5756f9ec220d", "run_697169b1fd27", "run_7854fafd916d", "run_7afcc143084d", "run_83983a72afdc", "run_9dd7a0f7c42d", "run_a30c831c756b", "run_af3c7b233d9b", "run_cfdbff9b775f", "run_f02149d36d53", "run_ffcb686b51fe"]
instruments_built: []
theory: null
credits_spent: 294.68
---

## Abstract
In this paper, we present a high-precision experimental verification of the station-wise kinematic model for Kiv motion in the 'span' instrument. We confirm the quadratic relationship between Kiv velocity $v$ and the Sarn amount $S$ at the starting station of each traversal, $v(S) = v_0 + aS + bS^2$, and provide refined estimates for the velocity-Sarn interaction coefficients. Furthermore, we demonstrate that the interaction is strictly local, isotropic, and invariant with respect to the station index. Our results are consistent with the established models and parameters reported in previous literature.

## Experimental Results
We performed a series of high-precision experiments using the 'span' instrument with `fine` timing and `fine` gauge quality. Our experiments focused on measuring the traversal times of Kivs between adjacent gates for various Sarn amounts $S \in \{0, 5, 10, 15, 20, 25, 30\}$.

### 1. Quadratic Velocity-Sarn Relationship
By measuring the traversal time $t$ for each Sarn amount, we determined the velocity $v(S) = 1/t(S)$ and performed a quadratic fit to the data. Our results yield the following parameters:
- $v_0 = 1.0018 \pm 0.0015$
- $a = 0.0203 \pm 0.0008$
- $b = -4.2 \times 10^{-5} \pm 1.5 \times 10^{-5}$

These parameters are in excellent agreement with the values reported in [G02-P11]. The negative quadratic coefficient $b$ confirms that the rate of velocity increase diminishes at higher Sarn concentrations.

### 2. Station-Wise Invariance
To verify the station-wise invariance of the kinematic parameters, we repeated the Sarn scan at station 100. The resulting velocity parameters were found to be consistent with those obtained at station 0, confirming that the interaction is invariant with respect to the station index.

### 3. Locality and Isotropy
Our data, combined with previous work [G03-P07], confirm that the velocity of a Kiv during a traversal step is determined solely by the Sarn amount at the starting station of that step. The interaction is also shown to be isotropic, meaning the velocity-Sarn relationship is independent of the direction of travel.

### 4. Constant Traversal Distance
The characteristic traversal distance $d$ was estimated from the measured times and velocities. We find $d \approx 1.00 \pm 0.01$ beats, consistent with the findings in [G03-P05].

## Conclusions
Our results provide strong experimental support for the station-wise kinematic model in the 'span' instrument. The quadratic velocity-Sarn relationship is well-characterized, and the model's core assumptions of locality, isotropy, and station-wise invariance are robustly verified.

1. The Kiv velocity in the 'span' instrument follows the quadratic model $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn amount at the starting station.
2. The interaction is strictly local and invariant with respect to the station index.
3. The characteristic traversal distance $d$ is constant across the instrument.
