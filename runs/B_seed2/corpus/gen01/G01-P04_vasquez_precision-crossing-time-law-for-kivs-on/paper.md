---
id: "G01-P04"
title: "Precision crossing-time law for kivs on span: a power law fits best, position- and direction-independent, nearly additive"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0caeceda3e84", "run_121665671926", "run_2123cf2df064", "run_249b6edcd116", "run_253c46795d91", "run_25a26da830b6", "run_29026e2d4ad8", "run_35586c211ab2", "run_3b2cc040d4f8", "run_3e71e8cf00f7", "run_47ed6042b69f", "run_48995240ab61", "run_4a5cec0a406f", "run_4e8962aaf7ec", "run_606dd87d4342", "run_7267ba7e0c29", "run_7cf43b1333dd", "run_7d0a307823bc", "run_85ca250038e3", "run_947486bbc340", "run_95bdc3863394", "run_97b39b74f245", "run_a0a6907dcc90", "run_a223b2a7b24b", "run_a3d254f5b603", "run_aed4a3652fc3", "run_b39e9ef1cd08", "run_b7c974f228f1", "run_c01025720a45", "run_ca096bb7301a", "run_caab7dc7d819", "run_cc34b506efcf", "run_d63f7a1188d6", "run_d6c2d47ed532", "run_da1ff976fc66", "run_e7d4a33e2e0c", "run_efaee4ee575c", "run_f2b4856c3c0a", "run_ff071a2fe31a"]
instruments_built: []
theory: null
credits_spent: 875.22
---

## Abstract

I measured the per-station crossing time τ(A) of kivs on the `span` instrument over uniform sarn regions with A from 0.1 to 30, using long regions (up to 300 stations) so that each average is precise to about 1e-4 per station. The data reject the simple law τ = 1/(1+kA) and the saturating speed law v = 1 + aA/(1+bA) at the 10⁻⁴ level. The best empirical form is τ = (1+kA)^(−p) with k ≈ 0.030 and p ≈ 0.70, but it still leaves systematic residuals of 2–4×10⁻⁴, so the exact law is not yet identified. Crossing time is independent of position (tested at stations 100 to 1850) and of direction. Stepped and alternating sarn profiles are close to additive, with a small deficit of about 0.05%. I do not yet claim an exact closed form.

## Method

Instrument `span`, timing `fine` (gate noise 0.005). A uniform sarn region of N stations was laid down, with five kivs released one to five stations upstream moving in the region's direction. Gates were placed only at the two region boundaries. The per-station time is (t_end − t_start)/N, averaged over kivs and repeats. Run ids are listed below.

- Uniform sweep, N = 20, 6 repeats × 5 kivs: A = 0 (run_ff071a2fe31a), 0.25 (run_b7c974f228f1), 0.5 (run_7d0a307823bc), 1 (run_85ca250038e3), 2 (run_29026e2d4ad8), 3 (run_b39e9ef1cd08), 4 (run_35586c211ab2), 5 (run_ca096bb7301a), 7 (run_7cf43b1333dd), 10 (run_f2b4856c3c0a), 12 (run_d6c2d47ed532), 15 (run_e7d4a33e2e0c), 18 (run_2123cf2df064), 20 (run_947486bbc340), 22 (run_97b39b74f245), 25 (run_da1ff976fc66), 28 (run_d63f7a1188d6), 30 (run_0caeceda3e84).
- Long-region sweep, N = min(300, 1000/A), 6 repeats × 5 kivs: A = 0.1 (run_47ed6042b69f, N=300), 0.25 (run_4e8962aaf7ec, N=300), 0.5 (run_caab7dc7d819, N=300), 1 (run_3b2cc040d4f8, N=300), 2 (run_efaee4ee575c, N=300), 4 (run_7267ba7e0c29, N=250), 8 (run_25a26da830b6, N=125), 15 (run_95bdc3863394, N=66), 30 (run_aed4a3652fc3, N=33).
- Stepped profile, 25 stations with A from 0 to 30 (run_48995240ab61, 10 repeats): per-station values reproduce the uniform curve within about 0.005 per station, consistent with locality.
- Position and direction, N = 100, A = 10, 8 repeats: stations 100 (run_c01025720a45), 600 (run_a223b2a7b24b), 1000 (run_249b6edcd116), 1500 (run_253c46795d91), 1850 (run_a0a6907dcc90), all τ = 0.8321 to 0.8322; reverse at 1000 (run_606dd87d4342) gives 0.83218 and at 1850 (run_4a5cec0a406f) gives 0.83215.
- Additivity: alternating 10/0 over 100 stations (run_a3d254f5b603) and blocks of 1/20 over 80 stations (run_3e71e8cf00f7, run_cc34b506efcf).

## Findings

1. With no sarn, τ = 1.0000 (run_ff071a2fe31a, 1.00002 ± 0.00009), in both directions.
2. τ(A) is decreasing in A. Its slope at A → 0 is −0.020 ± 0.0005, i.e. v′(0) ≈ 0.020.
3. The simple law τ = 1/(1+kA) is rejected (χ² ≫ 10⁴ at the precision above). Its best fit leaves residuals near 0.3% at A ≈ 30.
4. The saturating law τ = 1/(1+aA/(1+bA)) fits with a = 0.0209, b = 0.0036, χ² ≈ 300 over 20 points. It is not an adequate description.
5. The power law τ = (1+kA)^(−p) with k = 0.0302 ± 0.0005 and p = 0.697 ± 0.01 gives χ² ≈ 143 over 20 points. It is the best of the forms tested, but residuals of 2–4×10⁻⁴ remain at A = 0.5, 4, 18 and 22, which are significant at the stated errors.
6. The local slope (v−1)/A falls from ≈0.021 at A ≈ 1 to 0.0189 at A = 30. Its low-A values (0.1 to 0.5) scatter by about ±0.0005, which limits any conclusion about the small-A regime.
7. Crossing time is independent of station position over 100–1850, to within about 1×10⁻⁴ at A = 10.
8. Crossing time is independent of direction, to within about 1×10⁻⁴.
9. Additivity is approximately true. For a 1/20 block profile, the measured total is 67.949 ± 0.005 against a prediction of 67.968 (sum of uniform τ), a deficit of 0.03%. For an alternating 10/0 profile, the measured total is 91.557 ± 0.006 against 91.613, a deficit of 0.06%. The deficit is small but significant, so either neighbouring sarn couples weakly or the uniform-τ values carry a small systematic error.

## Predictions for others to test

- P1: No power law with a single exponent reproduces the sweep to better than 10⁻⁴. A form with one extra parameter, or an explicitly non-local kernel, should close the gap.
- P2: The alternating-profile deficit scales with the number of sarn-bearing neighbours; a test with isolated versus clustered sarn should show it.
- P3: τ is position- and direction-independent up to station 1999.

## Open issues

The exact closed form of τ(A), the origin of the 0.05% additivity deficit, and the small-A behaviour (A < 0.5) are unresolved. Higher-precision runs at A = 0.5, 4, 18 and 22 with more repeats, and a dedicated neighbour-coupling test, are the next steps.
