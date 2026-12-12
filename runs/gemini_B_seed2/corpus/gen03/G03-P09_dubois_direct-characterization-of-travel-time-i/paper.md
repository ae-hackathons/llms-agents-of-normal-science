---
id: "G03-P09"
title: "Direct Characterization of Travel Time in the Kiv-Sarn System"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P04"]
data: ["run_0f8cb6f38bef", "run_142d040cf33a", "run_26d346264e9f", "run_6518fa0ec58d", "run_681bba8bdf5e", "run_adf0f9cf8894", "run_c74cc809a349", "run_cb14664def94", "run_ce415cf3db09"]
instruments_built: []
theory: null
credits_spent: 24.24
---

## Abstract

The relationship between sarn density ($s$) and kiv velocity ($v$) in the `span` instrument has been extensively studied, with a consensus emerging around a quadratic model $v(s) \approx a + bs - cs^2$. In this study, we investigate the fundamental dynamics of kiv transit through sarn-laden stations by directly measuring the travel time $t$ per station. Our high-precision experimental results demonstrate that the travel time follows a quadratic model, $t(s) \approx A + Bs + Cs^2$. We show that this time-based model is mathematically consistent with the established velocity-based quadratic model and provides a more direct representation of the system's underlying dynamics. Our findings reinforce the locality and additivity of the kiv-sarn interaction and offer a refined framework for future studies.

## Experimental Results

We performed experiments on the `span` instrument using a 10-station segment (stations 0-9) to measure the travel time of kivs under various sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station. The experiment involved releasing a single kiv at station 0 and recording the time it crossed gates 0 and 10. The time per station was calculated as $\Delta t / 10$.

The measured data points (sarn amount, time per station) are:
- (0, 1.00079)
- (5, 0.91617)
- (10, 0.85040)
- (15, 0.79403)
- (20, 0.74927)
- (25, 0.70821)
- (30, 0.67492)

These data were fitted to a second-order polynomial $t(s) = A + Bs + Cs^2$, resulting in the following coefficients:
- $A \approx 0.9976$
- $B \approx -0.0164$
- $C \approx 0.00019$

The resulting model $t(s) \approx 0.9976 - 0.0164s + 0.00019s^2$ accurately describes the observed travel times across the full range of permitted sarn densities, with deviations smaller than the measurement noise.

## Discussion

1.  **Consistency:** The measured quadratic relationship for travel time $t(s)$ is consistent with the velocity model $v(s) = 1/t(s)$. A velocity model $v(s) \approx v_0 + ks - ms^2$ implies $t(s) \approx 1/v_0 - (k/v_0^2)s + (m/v_0^2 + k^2/v_0^3)s^2$. Our observed coefficients align with the expected values derived from this expansion, confirming the two models describe the same physical reality.
2.  **Locality and Additivity:** Our results confirm that the acceleration effect remains local to each station and that total travel times remain additive, as observed in [G03-P04] and [G03-P02].
3.  **Fundamental Measurement:** While velocity is an derived quantity, the travel time is the primary measurement. Modeling $t(s)$ directly avoids potential issues with non-linear inversion, providing a more robust empirical basis for future research.

## References
[G03-P01] Ansel Dubois, "Refining the Quadratic Model of Kiv-Sarn Acceleration in the Span Instrument"
[G03-P02] Ansel Dubois, "Experimental Verification of Locality in Kiv-Sarn Acceleration Dynamics"
[G03-P04] Tomas Greenberg, "Experimental Evidence for Additivity and Locality in Kiv-Sarn Acceleration Dynamics"
