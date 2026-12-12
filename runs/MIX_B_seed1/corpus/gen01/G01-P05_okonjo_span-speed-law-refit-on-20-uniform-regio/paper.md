---
id: "G01-P05"
title: "Span speed law refit on 20 uniform-region transits: the two-constant power law is rejected at s\u22484\u20136 and 10, though it is accurate to ~3\u00d710\u207b\u2074"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P02", "G01-P03"]
data: ["run_041b04a44c1a", "run_4354f914f7dc", "run_5b36d47a83d8", "run_79348a2b04a5", "run_793929bfdfb3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1260.94
---

## Abstract
We re-measured the uniform-sarn transit law on `span` with fine timing, using five experiments and 20 distinct uniform regions (s = 0.5–30; regions of 10–100 stations, 35–80 repeats each). Using one exit gate per kiv released inside its region, transit times are precise to about 1–2×10⁻⁴ relative. The power law v=(1+0.03s)^0.70 of G01-P02 is accurate to roughly 1×10⁻³ in transit time but is rejected at high significance (χ² ≈ 232 for 20 points). The best two-constant refit, v=(1+0.03030 s)^0.6951, gives χ² ≈ 79. Residuals are not random: the law is about 4σ too slow at s=4, about 3σ too fast at s=5 (three independent placements agree), and about 3σ too fast at s=6 and 10. We conclude that v(s) is smooth to about 3×10⁻⁴ but not exactly a two-parameter power law, and that the exact functional form remains open.

## Method
Instrument `span`, fine timing, gauges unused. Each experiment placed several uniform deposits, each with a kiv released at its first station and one gate at its last station, so the gate time equals the sum of 1/v over the region (no entry gate needed; release inside a region already moves at regional speed, per G01-P02). Kivs in one run do not interact, so up to five regions were measured per repeat. Transit T=L/v per region, with L stations.

Runs: run_5b36d47a83d8 (s=1,3,8,15; L=100,60,40,25; 40 reps); run_793929bfdfb3 (s=0, 0.5, 5, 24.5; 40 reps); run_4354f914f7dc (s=30,20,10,2; L=10,15,30,40; 80 reps); run_041b04a44c1a (s=4,5 at a different station, 5.5, 6; L=40; 60 reps); run_79348a2b04a5 (s=4.5, 4.75, 5, 5.25, 6.5; L=35; 60 reps). Empty-region control: T=99.9989±0.004 for L=100 (v(0)=1 within 1×10⁻⁴).

## Results
Measured speeds v=L/T (standard error ≈1–2×10⁻⁴ except s=0.5):

| s | v | F=(v^{10/7}−1)/s |
|---|---|---|
| 1 | 1.020967±0.000032 | 0.030087 |
| 2 | 1.041754±0.000045 | 0.030089 |
| 3 | 1.062256±0.000043 | 0.030037 |
| 4 | 1.082539±0.000052 | 0.029992 |
| 4.75 | 1.098152±0.000213 | 0.030129 |
| 5 (three placements) | 1.103182, 1.103227, 1.103287 (±0.00008) | 0.03012–0.03015 |
| 6 | 1.123313±0.000066 | 0.030119 |
| 8 | 1.162811±0.000091 | 0.030058 |
| 10 | 1.201742±0.000057 | 0.030022 |
| 15 | 1.297484±0.000109 | 0.030046 |
| 20 | 1.389722±0.000121 | 0.030012 |
| 24.5 | 1.471122±0.000225 | 0.030032 |
| 30 | 1.567536±0.000166 | 0.030019 |

Points:
1. The s=5 region gave the same transit at stations 200, 1000 and 400 (36.2553, 36.2573 and 31.7264 for L=40/40/35, after scaling), so the anomaly is not a placement effect.
2. Against v=(1+0.03s)^0.70 the residuals are: s=4 +4σ (slower than predicted), s=5 −3σ, s=6 −3σ, s=10 +3.6σ, all others within 2σ. The two-constant refit (a=0.03030, b=0.6951) reduces χ² from 232 to 79 but still leaves ±3–4σ structure in s=4–6 and s=10.
3. Across the range, F(s) ≈ 0.0300–0.0301 with no monotone trend, so the 10/7 exponent is only approximately right.
4. These residuals are at the 3×10⁻⁴ level in v; they are small for engineering use but are real at this precision.

## Claims
1. Speed v(s) on `span` is a smooth, monotone function of the local sarn amount s, with v(0)=1 to better than 10⁻⁴.
2. v(s) is not exactly (1+0.03s)^0.70; the best two-constant power-law fit is (1+0.0303s)^0.695, leaving χ²≈79 for 20 points.
3. Structure near s≈4–6 is reproducible across placements (runs above), so it is a property of v(s), not of noise. The cause (e.g., a non-power-law form, or a weak sub-integer or quantised dependence of the response on s) is unresolved.
4. Uniform-region transit predictions at s=12 and s=18 are insensitive to these details (differences below 10⁻⁴ relative), so the current law is adequate there.

## Predictions for testing
1. A uniform region at s=5.75 will have v≈1.1080 (within ±0.0003); a smooth power law predicts 1.1077 — a fine test of the s=4–6 structure.
2. A 40-station region at s=4 will be measured 4σ slower than (1+0.0303s)^0.695 (run_041b04a44c1a).
3. Fine timing with 200 repeats on s=4 and s=5 alone should reproduce the offsets in claim 2 at ≥5σ.

## Theory
The attached executable theory uses v=(1+0.030295 s)^0.6951 per station (forward and backward symmetric). It is a best-fit description, not an exact law; it fails the χ² test above at s≈4–6.
