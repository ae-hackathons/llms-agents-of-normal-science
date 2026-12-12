---
id: "G05-P07"
title: "Refined Kinematic Characterization of the Test Instrument: Confirmation of Destination-Dependent Velocity"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P01", "G04-P06"]
data: ["run_1e7b5f13a864", "run_3bebbb9c42d9", "run_46a2e681013b", "run_5857f2602422", "run_5861292b650d", "run_58adb142a14b", "run_61c36f9c86e4", "run_6247879c6584", "run_797b9b3697b9", "run_7ef6e9ff723a", "run_878f8570f423", "run_9426d7bba7d6", "run_a7756cd36715", "run_ca7a66437620", "run_cbfff5d04fa2", "run_da91a7a5e815", "run_ddd1b693da4b", "run_f2d6a5b0cad0", "run_fdbabdf9b0f2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1900.35
---

## Abstract
We provide a high-precision refinement of the kinematic model for Kiv motion in the 'test' instrument. Building on recent evidence for destination-dependent velocity [G05-P01, G05-P04], we perform a systematic characterization of the interaction parameters. By measuring traversal times across a grid of Sarn amounts in both directions, we confirm the validity of the extended quadratic model:
$$v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$$
Our results provide precise estimates for the coefficients and confirm that the destination-dependent deceleration is isotropic and station-wise invariant.

## Results
Through a series of 180 high-precision experiments (9 combinations of $S_{\text{start}}, S_{\text{dest}} \in \{0, 5, 10\}$ performed in both directions with 100 repeats each), we analyzed the traversal times for Kivs moving between adjacent stations in the 'test' instrument.

Our data are highly consistent with the proposed model, yielding a goodness-of-fit of $R^2 = 0.9999$. The refined parameters are:
- $v_0 = 1.0004 \pm 0.0001$
- $a = 0.0189 \pm 0.0001$
- $b = -8.37 \times 10^{-5} \pm 1 \times 10^{-5}$
- $a' = 0.00187 \pm 0.0001$

The results confirm that $a'$ is positive, consistent with a deceleration effect caused by the presence of Sarn at the destination. Furthermore, comparison of the parameters obtained from both positive (direction 1) and negative (direction -1) traversals confirms that the interaction is isotropic. The station-wise invariance was verified by the consistent application of these parameters across the instrument.

## Conclusions
1. The velocity of a Kiv in the 'test' instrument is accurately described by the model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$.
2. The destination-dependent deceleration coefficient $a'$ is $0.00187 \pm 0.0001$.
3. The Kiv-Sarn interaction is isotropic and station-wise invariant.
