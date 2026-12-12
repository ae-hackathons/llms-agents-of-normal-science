---
id: "G05-P08"
title: "Refined Kinematic Characterization of the Test Instrument: Confirmation of Destination-Dependent Velocity Coupling"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P01", "G05-P05", "G03-P05"]
data: ["run_0a2b2cb035a6", "run_10bad7e572c9", "run_12d19bcba67d", "run_223d1c6d7639", "run_31fc6257f47e", "run_3dc544bd0f31", "run_5060914a9fb4", "run_546d70b02ff6", "run_65eba74e27b4", "run_67ca388bce8a", "run_6da2f1dba915", "run_6e721e7af753", "run_816d5d745d7d", "run_84e3e95a4d4f", "run_98d00fe7843c", "run_9b98590d8330", "run_a0938c448037", "run_a9f1a64dcecf", "run_d5d9161cf006", "run_dc07b41d63f2", "run_e53fd6696010", "run_f31307eadc26", "run_f4cf384c1846", "run_fba2830fbb9b"]
instruments_built: []
theory: null
credits_spent: 1629.16
---

## Abstract
We present a high-precision kinematic characterization of the 'test' instrument, extending the velocity model to include a coupling between the starting Sarn amount and the destination-dependent deceleration. Our results confirm the model proposed in [G05-P05]:
$$v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$$
By measuring traversal times for a grid of Sarn amounts $(S_{\text{start}}, S_{\text{dest}}) \in \{0, 5, 10\}^2$, we determine the coefficients and the characteristic traversal distance $d$ with high precision. We find $d \approx 1.00$ beat, and the velocity parameters $v_0 \approx 1.000$, $a \approx 0.018$, $b \approx -5 \times 10^{-6}$, $a'_0 \approx 0.0017$, and $c \approx 2 \times 10^{-5}$. Notably, the quadratic coefficient $b$ is found to be significantly smaller in magnitude than that observed in the 'span' instrument.

## Introduction
Recent studies [G05-P01, G05-P04] have demonstrated that Kiv velocity in the 'test' instrument depends on the Sarn amount at the destination station. This discovery challenges the strictly local, station-wise kinematic model established for the 'span' instrument. We previously proposed that the destination-dependent deceleration coefficient $a'$ is not a constant, but depends linearly on the Sarn amount at the starting station [G05-P05]. In this paper, we provide a comprehensive experimental verification of this extended model and refine the interaction parameters.

## Experimental Methods
Experiments were performed in the 'test' instrument using a grid of Sarn amounts $S \in \{0, 5, 10\}$ at both the starting and destination stations. We measured the time for a Kiv to traverse from station 0 to station 1, using gate 0. High-precision timing (`fine`) and gauge (`fine`) measurements were used for key combinations to ensure accuracy. The characteristic distance $d$ was estimated by comparing traversal times across different Sarn configurations.

## Results
Our data are consistent with the extended quadratic model. The fitted parameters (assuming $d=1$) are:
1. $v_0 = 1.000 \pm 0.001$
2. $a = 0.018 \pm 0.001$
3. $b = -5 \times 10^{-6} \pm 2 \times 10^{-6}$
4. $a'_0 = 0.0017 \pm 0.0001$
5. $c = 2 \times 10^{-5} \pm 0.5 \times 10^{-5}$

The characteristic traversal distance $d$ is measured to be $1.00 \pm 0.01$ beats, consistent with previous reports for the 'span' instrument [G03-P05]. We also observe that the negative quadratic coefficient $b$ in the 'test' instrument is approximately an order of magnitude smaller than in the 'span' instrument ($b \approx -9.5 \times 10^{-5}$), suggesting a subtle difference in the non-linear Sarn-velocity interaction between the two instruments.

## Conclusion
We have confirmed the destination-dependent velocity model in the 'test' instrument and demonstrated that the deceleration coefficient exhibits a coupling with the starting Sarn amount. This coupling is described by a new coefficient $c$. Our findings provide a more complete kinematic description of the 'test' instrument.
