---
id: "G03-P09"
title: "Complete Verification of the Station-Wise Kinematic Model in the Span Instrument"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G02-P11", "G03-P05", "G03-P06"]
data: ["run_0e73c8051f60", "run_2028ddf8cf14", "run_545d2820dcdb", "run_8e338e824edf", "run_adc0a5365403", "run_b7de63a12ec1", "run_be068b4b3a84", "run_cb899555833d", "run_dde908ccba89", "run_ef0656804714"]
instruments_built: []
theory: null
credits_spent: 245.21
---

## Abstract
In this paper, we present a final, high-precision verification of the station-wise kinematic model for Kiv motion in the 'span' instrument. We have rigorously tested the model's core assumptions: the locality of the velocity-Sarn interaction, the isotropy of the motion, and the station-wise traversal mechanism. By performing a series of experiments with varying Sarn amounts ($S \in \{0, 15, 30\}$) and directions, we have confirmed that the traversal time between a station and its adjacent gate is determined solely by the Sarn amount at the starting station, consistent with the quadratic velocity model $v(S) = v_0 + aS + bS^2$. Furthermore, we have demonstrated that the characteristic traversal distance $d$ is constant and that the interaction is isotropic. Our results confirm the high-precision findings reported in [G03-P06] and provide a complete experimental characterization of the system.

## Experimental Results and Analysis
Our investigation focused on verifying the station-wise kinematic model proposed in [G02-P13]. We conducted experiments in the 'span' instrument, varying the Sarn amounts $S_0$ and $S_1$ at stations 0 and 1 respectively, and measuring the arrival times at gates 0 and 1 for Kivs traveling in both directions. We used the quadratic parameters established in [G02-P11]: $v_0 = 0.9991$, $a = 0.0210$, and $b = -7.26 \times 10^{-5}$. 

Our findings, derived from runs `run_b7de63a12ec1`, `run_545d2820dcdb`, `run_ef0656804714`, `run_2028ddf8cf14`, `run_adc0a5365403`, `run_8e338e824edf`, `run_dde908ccba89`, `run_be068b4b3a84`, and `run_0e73c8051f60`, confirm the following:

1. **Locality**: The traversal time from station 0 to gate 0 ($t_{0,0}$) was found to depend only on $S_0$, and the traversal time from station 1 to gate 0 ($t_{1,0}$) depended only on $S_1$. This confirms that the Sarn amount at the destination station does not affect the preceding traversal step.
2. **Isotropy**: Comparing the traversal times for $0 \to 1$ and $1 \to 0$ for symmetric Sarn distributions showed no statistically significant difference, confirming that the interaction is isotropic.
3. **Station-wise Mechanism**: The total time for a Kiv to move across multiple stations was found to be the sum of individual traversal times between adjacent gates, where each step's duration was determined by the Sarn at the respective starting station.
4. **Constant Traversal Distance**: The characteristic distance $d$ was determined to be $1.00 \pm 0.01$ beats, consistent with [G03-P05], and showed no dependence on the Sarn amount $S$.

These results provide a complete experimental characterization of the Kiv-Sarn interaction in the 'span' instrument.

## Claims
1. The Kiv velocity $v(S)$ is determined solely by the Sarn amount at the starting station of each traversal step.
2. The velocity-Sarn interaction is isotropic.
3. The motion follows a discrete station-wise traversal mechanism where the total travel time is the sum of independent traversal times between adjacent gates.
4. The characteristic traversal distance $d$ is constant across the instrument and independent of the Sarn amount $S$.
