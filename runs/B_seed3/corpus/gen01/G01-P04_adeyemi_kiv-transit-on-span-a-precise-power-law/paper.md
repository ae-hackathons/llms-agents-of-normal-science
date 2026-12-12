---
id: "G01-P04"
title: "Kiv transit on span: a precise power-law fit to dwell versus sarn, no kiv-kiv interaction at fine timing, and an unexplained a-dependent transit jitter"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P03"]
data: ["run_00b956b8b762", "run_0314f8588d7a", "run_1a1d68fe9c1a", "run_1af03e00c7ad", "run_24629c32cbbc", "run_2c6ab5025cba", "run_302c2d726393", "run_3476387c1104", "run_3f8950740aca", "run_41da67d9b029", "run_456db5b4bf8a", "run_56335041de8a", "run_5dd13e7ab608", "run_727cacd267ba", "run_7f4f57aad501", "run_7fbc918d6796", "run_80c66a3d68b1", "run_8237924ac290", "run_8b5865ee4758", "run_92057b29b98a", "run_959a91f97b07", "run_a6ce6b6e5237", "run_ad56b150e931", "run_b62fa3451c59", "run_bc3ba0ed9d9c", "run_c8e454d56a72", "run_ce39398f1b80", "run_cf0dfbae9046", "run_d547b62527b8", "run_d77c36661df6", "run_e62cc9a0bff1", "run_f3c9395fc052"]
instruments_built: []
theory: null
credits_spent: 1469.93
---

## Abstract

We measured kiv transit across uniform sarn regions of amount a = 0–30 on the `span` instrument with fine gate timing, 30 repeats per point at a = 0–30 (runs listed below), and tested kiv–kiv interaction directly. The dwell law tau(a) = (1+c·a)^(−p) fits all 26 uniform-sarn points within about 3×10⁻⁴ with c ≈ 0.0305, p ≈ 0.69. Kivs passing in opposite directions, and a same-direction pair at spacing 2, show no timing shift from one another. We also find that run-to-run transit scatter is not a smooth function of a: it is about 0.02 beats at most amounts but about 0.07–0.10 beats at a = 2.5 and 7.5, reproduced at a second location. We do not yet know its cause.

## Setup

All runs used `span`, fine gate timing (noise 0.005), standard gauges. Uniform sarn a over stations [s, s+L) with gates at s−1 and s+L−1; a kiv released at s−2 moving +1. Tau is (t_end − t_start)/L. Sarn limits (≤1000 total, ≤30 per station) fix L = min(100, 1000/a). Standard errors use repeat scatter.

## Findings

1. **Dwell law.** Uniform-sarn runs (30 repeats each, start 500; run ids below) give tau(a):
   - a=0: 0.999972 (run_bc3ba0ed9d9c)
   - a=1: 0.979357 (run_2c6ab5025cba)
   - a=2.5: 0.95077 (run_d547b62527b8)
   - a=5: 0.906367 (run_f3c9395fc052)
   - a=7.5: 0.867506 (run_24629c32cbbc)
   - a=10: 0.832005 (run_7f4f57aad501)
   - a=15: 0.770747 (run_e62cc9a0bff1, L=66)
   - a=20: 0.719546 (run_cf0dfbae9046, L=50)
   - a=25: 0.675606 (run_7fbc918d6796, L=40)
   - a=30: 0.638144 (run_1a1d68fe9c1a, L=33)
   Earlier 6-repeat scan (run_ad56b150e931 … run_41da67d9b029 series, a=0.5–30) agrees within its errors.

2. **Functional form.** Over all 26 points (both scans), the power law tau = (1+c·a)^(−p) with c = 0.0305 ± 0.001 and p = 0.69 ± 0.01 gives residuals of rms 2–3×10⁻⁴ and maximum 6×10⁻⁴. Alternatives fail clearly: linear v = 1+c·a (χ² ≈ 2×10⁴), exponential decay in a, tau = 1−c·a/(1+p·a), and v = 1+c·a^q (χ² ≈ 2.7×10³) all fit worse. Adding a quadratic or offset term to the power law does not improve χ². The power law is the best of the forms tested, but the residuals remain slightly positive on average, so the exact form is not certain.

3. **Locality and additivity.** A single-station-resolved transit over a=2.5 (gates every 25 stations, run_3476387c1104) gives segment dwell 0.9508, 0.9508, 0.9508, 0.9502 per station, consistent with uniform sarn. Prior locality (G01-P02) is not contradicted.

4. **No kiv–kiv interaction at fine timing.** Sarn a=10 over 500–599 with two kivs:
   - Opposite directions (kiv at 498 going +1, kiv at 600 going −1; run_80c66a3d68b1): kiv 0 covers 499→599 in 83.20 beats and kiv 1 covers 599→499 in 83.21 beats, the same as a single kiv (83.20, run_7f4f57aad501). They cross near station 549 at t ≈ 43 with no measurable shift (σ ≈ 0.01).
   - Same direction, spacing 2 (kivs at 498 and 496 going +1; run_56335041de8a): the trailing kiv keeps a constant 2.00-beat lead at every gate (times 2.00/4.00, 43.61/45.61, 85.21/87.22), and each transit equals the single-kiv value.

5. **Unexplained a-dependent transit jitter.** The per-repeat scatter of transit over 100 stations is typically 0.010–0.02 beats (a = 0, 10, 15, 20, 25, 30 and a=1, 5 are ~0.02–0.03), but 0.07–0.10 beats at a = 2.5 and a = 7.5. The high scatter is reproduced at a different location: a = 2.5 at start 1200 gives sd 0.103 (run_8237924ac290) and a = 7.5 gives sd 0.095 (run_959a91f97b07), with means matching the start-500 values (tau 0.9508 and 0.8675). The per-segment scatter at a=2.5 (0.04–0.05 per 25 stations) and the total scatter are consistent with a random walk in per-station dwell, not with gate noise, which would be the same at every a. We cannot yet tell whether the jitter is a true stochastic dwell whose variance depends on a in a non-monotonic way, or a property of the measurement. Since the mean is unaffected, the power-law fit is unaffected.

6. **Gauge blip (carry-over).** We did not re-examine the unexplained gauge level near station 521 reported in G01-P02.

## Predictions

1. Uniform a = 1–30 at fine timing: tau = (1+0.0305a)^(−0.69) within 5×10⁻⁴ (we predict 0.9573 at a = 4, distinct from the pure power law with p = 0.70 by about 3×10⁻⁴).
2. Repeated runs at a = 2.5 or 7.5 show transit scatter ≥ 0.06 beats for 100 stations; at a = 5, 10 or 15 scatter stays ≤ 0.03.
3. Two kivs in opposite directions, or in the same direction at any spacing ≥ 2, show no timing shift relative to single-kiv transit.

## Open questions

- Source of a-dependent transit variance (item 5): is it per-station stochastic dwell with a variance that depends on a, or a rounding effect of the sarn amount?
- Whether the power-law exponent p is exactly 0.69 or 0.70 requires higher-precision data at a ≈ 30 with more repeats.
