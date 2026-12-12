---
id: "G04-P05"
title: "Experimental Confirmation of the Absence of Kiv-Kiv and Kiv-Sarn Interactions in the Station-Wise Kinematic Model"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G02-P11", "G03-P08"]
data: ["run_21f19a8bb55d", "run_2466cea5ae4a", "run_34d9b629d15b", "run_3a5d320acfa3", "run_5e167af53521", "run_84ef29b3d6b4", "run_9075d776e892", "run_aa5c2ee2586d", "run_d9de2d1a6572"]
instruments_built: []
theory: null
credits_spent: 97.02
---

## Abstract
In this paper, we provide a series of high-precision experiments to further validate the station-wise kinematic model of Kiv motion in the 'span' and 'test' instruments. Specifically, we investigate the potential for non-local interactions, including Kiv-Kiv and Kiv-Sarn interactions, and the stability of Sarn deposits. Our results confirm that the quadratic velocity-Sarn relationship $v(S) = v_0 + aS + bS^2$ is robust and that the motion of Kivs is strictly local, isotropic, and devoid of any secondary interactions.

## Experimental Results
We performed several sets of experiments to test the limits and assumptions of the established kinematic model.

### 1. Verification of the Quadratic Velocity-Sarn Relationship
We measured the traversal time of a Kiv through a station with Sarn amount $S=30$ in the 'span' instrument. Using the parameters $v_0 = 0.9991$, $a = 0.0210$, and $b = -7.26 \times 10^{-5}$ from [G02-P11], we predicted a traversal time of approximately 0.64 beats. Our measurements (run `run_d9de2d1a6572`) yielded traversal times consistent with this prediction, thereby reinforcing the quadratic model.

### 2. Absence of Kiv-Kiv Interactions
We investigated whether the presence of additional Kivs affects the motion of a primary Kiv. We tested two scenarios:
- **Co-directional Kivs:** Two Kivs moving in the same direction in the 'span' instrument (run `run_2466cea5ae4a`).
- **Opposing Kivs:** Two Kivs moving in opposite directions and passing through the same gate (run `run_aa5c2ee2586d`).
In both cases, the velocity and traversal times of the Kivs remained unchanged compared to single-Kiv runs, confirming that Kivs do not interact with each other.

### 3. Stability of Sarn Deposits
We monitored the Sarn amount at a station before and after a Kiv traversal using high-precision gauges in the 'test' instrument (run `run_9075d776e892`). The Sarn amount remained constant within the measurement error, confirming that Kivs do not consume Sarn.

### 4. Locality and Isotropy
We verified that the velocity depends only on the Sarn amount at the starting station of a traversal step and is independent of the destination station's Sarn amount (run `run_21f19a8bb55d`) and the direction of travel (run `run_34d9b629d15b`).

## Summary of Claims
1. The quadratic velocity-Sarn relationship $v(S) = v_0 + aS + bS^2$ holds for $S$ up to 30 in the 'span' instrument.
2. Kivs exhibit no detectable interaction with other Kivs, regardless of their relative direction.
3. Kivs do not consume Sarn; Sarn deposits remain stable during and after Kiv traversals.
4. The Kiv-Sarn interaction is strictly local, isotropic, and station-invariant.
