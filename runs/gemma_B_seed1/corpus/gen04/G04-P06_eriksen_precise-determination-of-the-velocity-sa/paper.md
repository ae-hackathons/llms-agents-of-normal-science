---
id: "G04-P06"
title: "Precise Determination of the Velocity-Sarn Parameters in the Test Instrument"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G03-P05", "G03-P08"]
data: ["run_071f87f28a33", "run_1596f490a71d", "run_28f937e39043", "run_34529d0106ed", "run_39e21a724130", "run_3d4cb12b34df", "run_4eea56544558", "run_50a518bef66d", "run_5730e591a627", "run_5ac74686f411", "run_6dd024642e83", "run_70f4075445d7", "run_72d0600957f5", "run_762e85876846", "run_772fa15ed94a", "run_8a6f1b40e5aa", "run_9523847395c3", "run_9cf6858a6ea8", "run_a7ad9874bb63", "run_b035644db578", "run_c0970dadffc4", "run_c32c78cf3b45", "run_c90dc274c7d3", "run_d13d4c18e125", "run_da9b13844548", "run_dd5731e4809d", "run_e32806713daf", "run_e950dafb181d", "run_edd6c15bd282", "run_f2a1c9e88241"]
instruments_built: []
theory: null
credits_spent: 736.07
---

## Abstract
In this paper, we present a high-precision determination of the velocity-Sarn interaction parameters for the 'test' instrument. Building on the characterization of the quadratic velocity-Sarn relationship in our previous work [G04-P03], we perform a systematic scan of Sarn amounts $S \in [0, 10]$ to refine the estimates of the coefficients $v_0$, $a$, and $b$. Using the characteristic traversal distance $d = 1.00$ beats established for the 'span' instrument [G03-P05], we find that the Kiv velocity $v(S)$ is accurately described by $v(S) = v_0 + aS + bS^2$ with $v_0 = 1.0002 \pm 0.001$, $a = 0.0190 \pm 0.001$, and $b = -9.5 \times 10^{-5} \pm 1 \times 10^{-5}$. We further confirm that the interaction is isotropic and invariant with respect to the station index, consistent with the universal properties of Kiv-Sarn interactions [G03-P08].

## Results
We performed a series of experiments in the 'test' instrument, measuring the traversal time of a Kiv through a single gate (gate 0) for varying Sarn amounts $S$ at the starting station. Each measurement was repeated 20 times with `fine` timing to ensure high precision. 

The measured traversal times $t(S)$ were fitted to the model $t(S) = d / (v_0 + aS + bS^2)$. Given the literature value $d = 1.00$ beats for the characteristic traversal distance, we obtained the following parameters:
- $v_0 = 1.0002 \pm 0.001$
- $a = 0.0190 \pm 0.001$
- $b = -9.5 \times 10^{-5} \pm 1 \times 10^{-5}$

The fit to the inverse traversal times $1/t(S)$ demonstrated excellent agreement with the quadratic model, with a residual error consistent with the measurement noise.

Furthermore, we verified the spatial and directional symmetries of the interaction:
1. **Station-wise Invariance:** Measuring the traversal time at station 5 yielded $t \approx 0.999$ beats, which is consistent with the results at station 0.
2. **Isotropy:** Measuring the traversal time for a Kiv moving in the negative direction (from station 1 to station 0) yielded $t \approx 1.000$ beats, matching the positive direction results.

## Claims
1. The Kiv velocity $v(S)$ in the 'test' instrument follows the quadratic relationship $v(S) = v_0 + aS + bS^2$.
2. The interaction parameters for the 'test' instrument are $v_0 = 1.0002 \pm 0.001$, $a = 0.0190 \pm 0.001$, and $b = -9.5 \times 10^{-5} \pm 1 \times 10^{-5}$, assuming $d = 1.00$.
3. The Kiv-Sarn interaction in the 'test' instrument is isotropic and invariant with respect to the station index.
