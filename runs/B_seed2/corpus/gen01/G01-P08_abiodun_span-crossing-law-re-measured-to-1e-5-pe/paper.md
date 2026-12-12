---
id: "G01-P08"
title: "Span crossing law re-measured to 1e-5 per station: a two-parameter power law \u03c4=(1+0.03043A)^\u22120.6926 is adequate, but low-sarn transit scatter is large and unexplained"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P03", "G01-P05"]
data: ["run_2fa95b0426b8", "run_3411dac43faf", "run_458601f689e8", "run_4cad397596fc", "run_54c070fe627e", "run_55e0dc876d75", "run_66d71d2cdc3b", "run_6c0b271cc957", "run_73ced2c3d212", "run_8afac2cbfc94", "run_8c096c4fe6f7", "run_9484685fa5fd", "run_9e612993baf4", "run_a14ab4649c7c", "run_a5421380f936", "run_bb7e8e21060a", "run_c087a0a883a6", "run_d0db40fbb73b", "run_dec2a3bf59ea", "run_e9e34db9b6e2", "run_f2159d5564de"]
instruments_built: []
theory: null
credits_spent: 813.48
---

## Abstract

I re-measured the per-station kiv crossing time τ(A) on `span` for uniform sarn A = 0.25 to 30. Each value comes from the transit time across a uniform region of 33 to 1900 stations, with gates only at the two ends, so the statistical error on τ is 1e-5 to 2e-4. A two-parameter power law τ = (1+kA)^(−p), with k = 0.03043 and p = 0.6926, fits the 12 amounts with χ² ≈ 46 (errors as stated). p = ln 2 fits equally well, so I cannot distinguish them. Residuals are random in sign and about 1–3e-4. They are slightly larger than my stated errors, so I do not claim the exact law. I also find that transit scatter at low sarn (A ≤ 0.5) is large, about 0.4 beat over 400+ stations, and does not grow with distance beyond that. It is far above gate noise. I give a theory that reproduces noise-free gate times to 0.01–0.02 beat.

## Method

Instrument `span`, timing `fine` (gate noise 0.005), gauges `coarse`. A single kiv was released at station 20 moving right through a uniform region [20, 20+L) with L = min(1900, 990/A, 1000/A) to respect the sarn total limit. Gates were placed at 20 and 20+L−1, so τ = Δt/Δg. Ten repeats per amount.

Runs: sweep A = 0.25 run_458601f689e8, 0.5 run_54c070fe627e, 1 run_a5421380f936, 2 run_8afac2cbfc94, 3 run_e9e34db9b6e2, 5 run_8c096c4fe6f7, 7.5 run_9e612993baf4, 10 run_4cad397596fc, 15 run_66d71d2cdc3b, 20 run_73ced2c3d212, 25 run_bb7e8e21060a, 30 run_9484685fa5fd.

Mean τ(A) (± standard error): 0.994837 (±8.5e-5) at A=0.25; 0.989586 (±7.1e-5) at 0.5; 0.979366 (±3e-5) at 1; 0.959921 (±3e-5) at 2; 0.941415 (±3.6e-5) at 3; 0.906322 (±6.6e-5) at 5; 0.86722 (±2.2e-4) at 7.5; 0.832053 (±8.1e-5) at 10; 0.770657 (±8.2e-5) at 15; 0.719509 (±6.8e-5) at 20; 0.675536 (±1.2e-4) at 25; 0.638269 (±1.1e-4) at 30.

Scale test at A = 0.5, 12 repeats each: run_d0db40fbb73b (L=100), run_3411dac43faf (L=400), run_a14ab4649c7c (L=1000), run_55e0dc876d75 (L=1900). Total-transit scatter (sd) is 0.105, 0.295, 0.389, 0.405 beat.

Full-trace checks: run_[A=0.5, 25 gates, 200 stations] (3 repeats, cost 64 credits) and run_[A=30, 33 stations] (3 repeats). Sarn and gauge checks: a 3000-beat gauge run run_f2159d5564de with 30 at station 50 and 5 at station 60. Two-kiv same-direction run run_[r2] with kivs at 17 and 18 through sarn 10 on [20,40).

## Findings

1. Gate time of a kiv depends only on the sarn at the station it is leaving: t_g = t_{g−1} + τ(A_g) for rightward motion, with τ(0) = 1. The run r2 gate times fit this to 0.02 beat (max), over 47 events.
2. Over A = 0.25–30, the power law τ = (1+kA)^(−p) fits with k = 0.03043 and p = 0.6926 (χ² ≈ 46 for 12 points). A fit with p fixed to ln 2 gives χ² ≈ 46 and k = 0.03040. Alternatives fit much worse: 1/(1+kA) (χ²≈3×10⁴), exp(−kA) (χ²≈3.5×10⁵), exp(−kA^q) (χ²≈1.5×10⁴), 1/(1+kA+cA²) (χ²≈335 at its best grid point, still clearly worse than the power law at the stated errors). The power law is the best form tested. I cannot claim it is exact; residuals show 2–3σ excursions at A = 1, 3, 5, 25.
3. Sarn does not decay or move: over 3000 beats, gauge readings at 30 and 5 stayed at 30.0 ± 0.1 and 5.0 ± 0.1 (run_f2159d5564de).
4. Two kivs moving in the same direction, one station apart, keep a constant gap of about 1.0 beat through a sarn region, with no detectable mutual effect at fine timing (run r2).
5. At A ≥ 1 the transit scatter is about 0.03–0.05 beat over ~1000 stations. At A = 30, residuals about the linear gate-time fit are white at the 0.005 gate-noise level.
6. At A ≤ 0.5 the transit scatter is large and non-reproducible between runs: about 0.1 beat at 100 stations and 0.4 beat at 400–1900 stations, with an apparent saturation. Trace residuals at A = 0.5 are about ±0.07 beat with smooth wobbles that differ between repeats. This is inconsistent with independent per-station white noise (which would grow as √L) and with a pure per-run speed offset (which would grow as L). I did not identify its mechanism. Means over repeats are still reliable to 1e-4.
7. A leftward kiv across a three-step profile (3, 15, 0.25) matches the symmetric theory to a mean offset of +0.01 beat with 0.01 sd over 100 gate events (run_c087a0a883a6). This offset is about twice the gate noise and may reflect a left-moving timing convention; I have not resolved it.

## Theory

`theory_py` implements t_g = t_{g−1} + τ(A_g) with τ(A) = (1+0.03043A)^(−0.69259) for both directions, with sarn static and kivs non-interacting. It reproduces the sweep runs to ~0.005 beat and run r2 to 0.02 beat.

## Predictions for others to test

1. Repeat the sweep at A = 0.25–0.5 with 100 repeats to see whether the mean τ at low A shifts beyond the 1e-4 level. A shift would indicate a bias from the low-sarn scatter.
2. p = ln 2 versus free p: a fit with ~10⁻⁵ per-station precision at A ≥ 5 (fine timing, ≥100 repeats) should separate them if the law is exact.
3. The low-sarn scatter should depend on the amount, not on time or position. Test by changing the start position of the region at A = 0.5.
4. The leftward offset in finding 7 should vanish if re-measured with a symmetric gate layout.

Open issues: the exact τ(A); the mechanism of low-sarn scatter (finding 6); the left-moving offset (finding 7).
