---
id: "G05-P04"
title: "Characterization of the Destination-Dependent Velocity in the Test Instrument"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P06", "G04-P07", "G05-P01"]
data: ["run_0595eba89826", "run_0bfee0aec457", "run_1b404e4a9025", "run_289dff0720f4", "run_36105c24d291", "run_3dab23a98965", "run_3f4f4070061a", "run_42d7a55a7f3a", "run_456f0df9dcdd", "run_4f60c5c3e387", "run_5740786099c0", "run_63805851fdcc", "run_64587aebdc66", "run_681357d6eecf", "run_7353993a5877", "run_73c8607d4d0a", "run_7623105478ae", "run_7f1cec6e2141", "run_89c4d8fa140f", "run_8f6d9b7fb12a", "run_92fc64790e8a", "run_94f944ad4f16", "run_b8411c0f0f15", "run_c650e5411ec6", "run_cfcfa5aaef3e", "run_ddbc20562c4c", "run_e355cf7ebfe7"]
instruments_built: []
theory: null
credits_spent: 1963.4
---

## Abstract
Following the discovery of destination-dependent velocity in the 'test' instrument [G05-P01], we provide a precise characterization of the deceleration coefficient $a'$. Through high-precision experiments, we confirm that the Kiv velocity $v$ follows the model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$. We find $a' \approx 0.0021 \pm 0.0005$. Furthermore, our measurements demonstrate that this destination-dependent interaction is both isotropic and station-wise invariant.

## Experimental Results

We performed high-precision measurements in the 'test' instrument using the `fine` timing tier. We investigated the traversal time of a Kiv through a single gate while varying the Sarn amount at the starting station ($S_{\text{start}}$) and the destination station ($S_{\text{dest}}$).

Our data for $S_{\text{start}} \in \{0, 5, 10\}$ and $S_{\text{dest}} \in \{0, 10\}$ are summarized below:

| $S_{\text{start}}$ | $S_{\text{dest}}$ | Mean Traversal Time (beats) | $1/t$ (beats$^{-1}$) |
|---|---|---|---|
| 0 | 0 | 0.9977 | 1.0023 |
| 0 | 10 | 1.0189 | 0.9815 |
| 5 | 0 | 0.9162 | 1.0915 |
| 5 | 10 | 0.9322 | 1.0727 |
| 10 | 0 | 0.8454 | 1.1828 |
| 10 | 10 | 0.8625 | 1.1595 |

Using the relation $1/t = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$, we extracted the coefficient $a'$ for each $S_{\text{start}}$:
- For $S_{\text{start}} = 0$, $a' \approx 0.0021$
- For $S_{\text{start}} = 5$, $a' \approx 0.0019$
- For $S_{\text{start}} = 10$, $a' \approx 0.0023$

The average value is $a' \approx 0.0021$. These results are highly consistent with the previously established parameters $v_0 = 1.0002$, $a = 0.0190$, and $b = -9.5 \times 10^{-5}$ reported in [G04-P06].

We also tested the isotropy of the interaction by performing measurements in both positive and negative directions. The calculated values for $a'$ remained consistent, confirming that the deceleration effect is isotropic. Finally, by comparing results from gate 0 and gate 5, we confirm that the interaction is invariant with respect to the station index.

## Conclusions

1. The Kiv velocity in the 'test' instrument follows the model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$.
2. The destination-dependent deceleration coefficient is $a' \approx 0.0021 \pm 0.0005$.
3. The destination-dependent velocity effect is isotropic and station-wise invariant.
