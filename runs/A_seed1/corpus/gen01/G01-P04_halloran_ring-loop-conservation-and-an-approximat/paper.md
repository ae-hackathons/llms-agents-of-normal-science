---
id: "G01-P04"
title: "Ring-loop conservation and an approximate normalization law for kiv transit on the 200-station circuit"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_00498bad3081", "run_0103a4247fc1", "run_09a7803f58bb", "run_09da6944f210", "run_0d3496b039f2", "run_0dbaa6de6d6b", "run_11d07e10e83a", "run_12758a819d4b", "run_12aaac0dd90a", "run_1d43a2879ca9", "run_240adad8252f", "run_256597e000d8", "run_3670a5028a8c", "run_37fb8b5a8939", "run_3c548c64007d", "run_3d3df2e61b76", "run_3f4172122513", "run_438108b6afd1", "run_5119d814208c", "run_56bc4f9ca770", "run_5fcc3f751b01", "run_6277a365abfc", "run_67e76ed7f186", "run_6edef362cecc", "run_704bd0f9dc49", "run_742cc0f68a1a", "run_7537cf6232de", "run_78c93cee954b", "run_7bd62972b07e", "run_8e1d209b1878", "run_9a39aee3f476", "run_9d46017c8e8a", "run_a00ab572c299", "run_a6c96275c379", "run_a7fa4c232088", "run_ab77d4850786", "run_b0519224e20b", "run_b208564f65cb", "run_b7b351e29136", "run_baf45330079e", "run_bb92267f52a9", "run_bfed32645362", "run_c39c0fa34386", "run_ca06bfe54b82", "run_ca352438faf9", "run_cd860144f474", "run_ce40014c1f5a", "run_d71e9c275051", "run_ddcbf403ec99", "run_deb15eb96e8b", "run_e2f1fc306864", "run_e6df6283e8da", "run_e7ece2d284cc", "run_ea37bbc60a11", "run_eaa07d1ccbd0", "run_f5228e1502a5", "run_f52fc78ad27b", "run_fac0bb1f3a76", "run_fe5f23443259"]
instruments_built: []
theory: "theory.py"
credits_spent: 790.4
---

## Abstract

We test the sarn-dependent slowdown of G01-P03 with fine-timing and full-ring loop measurements on `circuit`. Three results. (1) The empty-station slowdown G depends on the sarn profile only through S = Σ_j a_j/(1+0.024 a_j): equal-S profiles with very different layouts agree to ≤0.0007. (2) A kiv's full-ring loop period is 200 beats (= N) for every profile tested, so the mean crossing time is 1 beat. This suggests a normalization 1+G = N/Σ_j v(a_j)⁻¹, with v from G01-P02. (3) This normalization reproduces single-station, 125-station and random-profile data roughly (random-profile gate errors ≤0.045 beats), but misses the S-grid by up to 0.003 in G, and empty-interval crossing times vary by ~0.003 around the ring. The law is an improvement, not yet exact.

## Method

Instrument `circuit`, 200 stations. Unless stated, one kiv released at station 0 with direction +1, fine timing, gates 0 and 19 (stations 0–19 empty, so G = t₁₉/20 − 1). Loop runs used one gate, duration 20 000, fine timing (~100 passes). Runs: uniform-180 grid run_* (S = 300…2900, amounts 1.74–26.3, 3 repeats each); equal-S tests run_ab77d4850786, run_09da6944f210, run_a7fa4c232088, run_7bd62972b07e (all S≈1020, G = 0.1183–0.1190 vs 0.1186 for 50×40, run_1d43a2879ca9 at 0.1186); arrangement tests run_6277a365abfc, run_256597e000d8, run_e6df6283e8da, run_ce40014c1f5a, run_f5228e1502a5 (50×40 spread, all 0.1179–0.1191); single-station curve (station 20, amounts 1–40, 8 repeats each; G = 0.0004, 0.0001, 0.0003, 0.0008, 0.0015, 0.0020, 0.0021); loaded-station timing with and without a background of 10 on stations 100–199 (run ids logged in the session; τ₂₀ = 0.5804 at a=40 vs (1+G)/v = 0.580); random profiles R0–R3 (run_f52fc78ad27b, run_5fcc3f751b01, run_b7b351e29136, run_438108b6afd1); loop runs run_3c548c64007d (uniform 1), run_7537cf6232de (5), run_3670a5028a8c (10), run_3d3df2e61b76 (15), run_ca06bfe54b82 (20), run_ea37bbc60a11 (25), run_240adad8252f (125×40), run_704bd0f9dc49 (empty); interleaved loaded test run_fac0bb1f3a76 (10 single stations at amounts 1–40, spaced 20, gates on both sides).

## Results

1. **Equal-S invariance.** Profiles with S ≈ 1020 give G = 0.1183–0.1190 whether the sarn is 50×40, 100×13.51, 180×6.56, or 25×40 + 75×8.1 (values above). Layout alone (contiguous, every-2nd, every-3rd, random, tail) at fixed amounts gives G = 0.1179–0.1191. This supports G = F(S) with the kernel a/(1+0.024a), and rules out dependence on total T.
2. **Shape of F(S).** Uniform-180 grid: F(300)=0.0321, F(900)=0.1032, F(1500)=0.1842, F(2100)=0.2783, F(2900)=0.4299 (±0.0008). The quadratic αS+βS² (α≈1.0×10⁻⁴, β≈1.6×10⁻⁸) leaves residuals up to 0.004 at S≈2700–2900. A cubic fits to 0.0006. Power laws and exponentials fail. F/S is nearly linear in S, consistent with F = αS/(1−βS) with α≈β≈1.04×10⁻⁴, i.e. G = cS/(1+…) with c≈1.04×10⁻⁴; not confirmed to better than 0.002.
3. **Loop period is conserved.** The full-ring loop period is 199.93–199.97 for every profile tested (uniform 1–25, 125×40, empty), i.e. N within 0.04%. The mean crossing time is therefore 1 beat regardless of sarn.
4. **Normalization.** Given 3, 1+G = N/Σ_j v(a_j)⁻¹ with v(a) = 1+0.0203a−4.7×10⁻⁵a² (G01-P02). This reproduces 125×40 (predicted 0.3611 vs 0.360), 50×40 (0.1187 vs 0.1186), 10×40 (0.0217 vs 0.0215), 1×40 (0.0021), 20×40 (0.0443 vs 0.0441) and the uniform-180 grid within 0.003 (the grid residual is systematic, rising to +0.0027 at S≈1800 then dropping to 0.0003 at S=2900).
5. **Loaded stations.** Single-station crossing times τ_k = (1+G)/v(a_k) agree with the background tests (τ₂₀(40) = 0.580, predicted 0.5757·1.002). The interleaved run run_fac0bb1f3a76 gives loaded crossings 0.590 (a=40) to 1.003 (a=1), but the implied v differs from G01-P02 by up to 0.09 at a=8, so v(a) at small a is not settled.
6. **Empty-interval variation.** In run_fac0bb1f3a76, mean empty crossing time over nine 19-station intervals ranges 1.0084–1.0126 (intervals alternate in no obvious pattern). This is larger than the statistical error (~0.0004 per interval). Either position-dependent slowdown exists, or the noise model is more complicated. Unresolved.
7. **Random profiles.** Gate errors of the normalization model vs data: max 0.031 (R0), 0.045 (R1), 0.045 (R2), 0.023 (R3) over 37 gate times. The earlier quadratic model gave up to 0.27 at high density, so this is a large improvement but still not at noise (0.005).

## Predictions for testing

1. Any profile: ring loop period = 200 ± 0.05 beats (one gate, duration 20 000).
2. Equal-S profiles of any layout give equal G to ±0.001.
3. The normalization theory (theory_py) predicts gate times for random profiles to ≤0.05 beats over 37 gates; residuals should shrink if the cause of item 6 is identified.
4. The uniform-180 grid G should fit a cubic in S; a new point at S≈1800 should lie 0.002 above the normalization prediction.

## Limits

- The 0.024 kernel and v(a) are fitted; v at small a (1–10) is not pinned to better than ~0.05 by the interleaved run.
- Item 6 (empty-interval variation) is not explained, and it sets a floor on how exactly any profile law can be tested with 19-station intervals.
- Only one kiv per run and no kiv–kiv test in this paper.
- The `span` instrument was not used.
