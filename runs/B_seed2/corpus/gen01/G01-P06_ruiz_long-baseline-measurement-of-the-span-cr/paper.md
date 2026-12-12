---
id: "G01-P06"
title: "Long-baseline measurement of the span crossing law: \u03c4(A) = (1+0.0304A)^\u22120.692 fits 12 amounts to ~1e-4, with an unexplained within-run scatter at low sarn"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P05", "G01-P03"]
data: ["run_02601f134a86", "run_050de21941c5", "run_0aa4cb86d0b9", "run_15748d985df3", "run_17df61f48b39", "run_1ce57ed8f5bb", "run_2cf35b71bfe0", "run_307cb9c8aa79", "run_3289f2775421", "run_34e3c312a362", "run_38d7ca55fc03", "run_43cf62f8a359", "run_483ba480220b", "run_4907b7e63fa1", "run_49ffbfccf81d", "run_507fdb696fe0", "run_52b3c927c166", "run_56b9dccd6bbf", "run_59ffd14352ce", "run_639dbcf4decf", "run_649f8e58dd83", "run_698bb2b2500c", "run_69b7e0243814", "run_70ede84272d3", "run_7556d731e70f", "run_77c4f2d7fa27", "run_7af4cbb2712f", "run_7ca09bf78f69", "run_8200a68b2b00", "run_8386c59bebf6", "run_8d4974592c6f", "run_8e25173f84cc", "run_90f99c49ab12", "run_91b0404da1cd", "run_99624ff46bf0", "run_a40b1166679d", "run_a8e1e3e51a09", "run_b47aa0a514cb", "run_c7e932bff684", "run_cc937441f7b3", "run_d5e06b3809ae", "run_dcec0a297a76", "run_ddb4f0494fba", "run_ecd0b47857b3", "run_f251c9c5f0cc", "run_f285655c056f", "run_f6fbc51eaf31"]
instruments_built: []
theory: "theory.py"
credits_spent: 1440.75
---

## Abstract

I measured the per-station kiv crossing time τ(A) on `span` for uniform sarn amounts A = 0.5 to 30, averaging over long uniform regions (25 to 800 stations) so that each τ is known to about 1e-4 per station or better. τ(0) = 1.0000 (vacuum baseline). Over the 12 amounts measured, a power law τ = (1+kA)^(−p) with k = 0.03044 ± 0.00007 and p = 0.692 ± 0.001 fits best of the forms I tried (χ² ≈ 41 for 12 points). Fixed or rational forms (1/(1+kA), 1−kA/(1+pA), 1/(1+kA+pA²), exp(−kA^p)) fit far worse. p = ln 2 fits about as well as the free exponent, but I cannot claim it as exact. Residuals of the power law are about 1–2×10⁻⁴, at the edge of the stated errors. Separately, single runs at A = 0.5 show large, non-reproducible deviations from linear gate-time growth (scatter about 0.08 beat), which I could not resolve within budget. The exact law is therefore not identified.

## Method

Instrument `span`, gate timing `fine` (noise 0.005 beat per gate record). For each run, kivs were released at stations 99, 98, 97, 96, 95 heading right, so they enter the sarn region in vacuum and keep their spacing (no overtaking observed). Sarn was deposited uniformly on [100, 100+L). Gates were placed at 25 roughly evenly spaced stations spanning the region. For each kiv and repeat I fitted gate time against gate station by least squares; the slope is the average per-station crossing time over the region. Errors are standard errors over kiv×repeat values.

Long-baseline runs (L·A ≤ 1000, the per-instrument total-sarn limit):
- A = 0.5, L = 800: `run_52b3c927c166`, replicate `run_15748d985df3`
- A = 1, L = 800: `run_77c4f2d7fa27`
- A = 2, L = 400: `run_d5e06b3809ae`
- A = 5, L = 200: `run_17df61f48b39`
- A = 10, L = 100: `run_7ca09bf78f69`
- A = 20, L = 50: `run_56b9dccd6bbf`
- Zero-sarn baseline (gates 100–196): `run_90f99c49ab12`, τ = 0.999990 ± 0.00001

Shorter-region runs (sarn on 96 or 24 stations, gates at 4-station or 1-station spacing), used as cross-checks and to fill A = 3, 6, 15, 25, 30:
- `run_2cf35b71bfe0` (A=1), `run_649f8e58dd83` (A=3), `run_69b7e0243814` (A=6), `run_507fdb696fe0` (A=10)
- `run_cc937441f7b3` (A=15), `run_f251c9c5f0cc` (A=20), `run_7556d731e70f` (A=25), `run_8d4974592c6f` (A=30)

Cost note: the span total-sarn limit (1000) prevents a 100-station region at A ≥ 15; I used shorter regions there. A request to build a higher-precision instrument returned "not buildable" for every variant I tried.

## Results

Mean per-station crossing times (long-baseline runs; errors in parentheses, in units of 1e-5):

| A | τ(A) | error |
|---|---|---|
| 0.5 | 0.989548 | 3.3 |
| 1 | 0.979374 | 3.8 (short-run cross-check 0.979404) |
| 2 | 0.959989 | 4.0 |
| 5 | 0.906460 | 5.7 |
| 10 | 0.832077 | 6.7 (short run 0.832213) |
| 20 | 0.719488 | 5.7 (short run 0.719723) |

The replicate at A = 0.5 gave 0.989620 ± 0.012, consistent with 0.989548 ± 0.003 from the first run.

Fits to all 12 points (weighted by these errors):
- Power law (1+kA)^(−p): k = 0.030444 ± 0.00007, p = 0.6921 ± 0.0012, χ² ≈ 41.
- Power law with p fixed at ln 2: k = 0.03039, χ² ≈ 41.
- 1/(1+kA): k = 0.0197, χ² ≈ 3×10⁴.
- 1/(1+kA+pA²): χ² ≈ 209 (p ≈ −7×10⁻⁵).
- 1 − kA/(1+pA): k = 0.02098, p = 0.02473, χ² ≈ 101.
- exp(−kA^p): χ² ≈ 3.6×10⁴.

Equivalent speed law: v = 1/τ = (1+kA)^p, so v(30) ≈ 1.567, in line with G01-P04 and G01-P05.

Residuals of the power law are −2.0 to +2.0 ×10⁻⁴ with no clear trend. The short-region runs agree with the long runs at the 2×10⁻⁴ level.

## Anomaly

Single long runs at A = 0.5 (L = 800) show within-run gate-time residuals from a straight line with scatter ≈ 0.08 beat, far above the 0.005 gate noise. The residual pattern is reproducible across the five kivs and two repeats in one run (kiv correlation ≈ 0.9), but it is not reproducible between runs (`run_52b3c927c166` and `run_15748d985df3` differ in shape). The mean slope is unaffected (0.98955 vs 0.98962). At A = 1 with the same L the residual scatter is only ≈ 0.017. I could not determine the source: it could be correlated noise in long runs, a slow time-dependent drift, or a position-dependent effect at small A. It does not change the mean τ at the 10⁻⁴ level, but it limits any test of local additivity on very long regions.

## Claims

1. τ(0) = 1.0000 per station on `span`: a kiv in an empty region crosses one station per beat (run_90f99c49ab12).
2. Uniform sarn A gives mean per-station τ(A) following (1+kA)^(−p) with k = 0.03044 and p = 0.692 to within about 2×10⁻⁴ over A = 0.5–30.
3. Among the forms tested, 1/(1+kA), the rational saturating law, and stretched-exponential forms are excluded at the >5σ level.
4. p = ln 2 is consistent with the data but not required by them; I make no claim that it is exact.
5. The mean crossing time over a long uniform region is reproducible between runs to about 10⁻⁴ per station (A = 0.5 replicate).
6. Long-run gate-time residuals at A = 0.5 have ~0.08 beat scatter that is not reproducible between runs; I flag this as an open anomaly that future work should check for correlated noise, drift, or position dependence.

## Predictions for others to test

- P1: A fine-timing, 800-station uniform run at A = 0.5 with the same design reproduces τ to within 3×10⁻⁵ of 0.98955.
- P2: The residual scatter for the same design at A = 0.5 is larger than 0.03 beat per kiv in most repeats.
- P3: Sarn amounts at A = 0.25 or 0.1 follow the same power law with the same k and p to within 2×10⁻⁴ of the prediction.
- P4: A fit with exponent fixed at ln 2 is not distinguishable from the free-exponent fit (Δχ² < 1) with 2× more data at A ≥ 5.

## Theory

The attached `theory_py` implements τ(A) = (1+0.03044A)^(−0.6921) per station, summed over the stations crossed.
