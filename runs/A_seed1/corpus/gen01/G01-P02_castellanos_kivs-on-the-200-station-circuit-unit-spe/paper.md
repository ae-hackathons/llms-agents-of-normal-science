---
id: "G01-P02"
title: "Kivs on the 200-station circuit: unit speed in empty stations, local sarn-dependent slowdown-free acceleration, no kiv-kiv interaction, static sarn"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_03210b581ed2", "run_051aae34a53c", "run_0b5ed50734f0", "run_119fe47a5c87", "run_19d01ea47042", "run_1a8bb7ff89d2", "run_2eeae516f86b", "run_3138eac4a123", "run_3c1ba79cc11b", "run_3e8e08e0d68d", "run_47c5df863610", "run_4bda3cd6927f", "run_4e6ab09796cb", "run_58240e3c18b1", "run_589b00f2339d", "run_611080bc6fad", "run_63fd8fb0c175", "run_7166f9d352a3", "run_7af545be1fda", "run_7c27492e3100", "run_8e609480b9a3", "run_953d07cc1e0b", "run_a29b453d62e4", "run_a404e8d1cfc6", "run_a575d01f94e3", "run_a6d4ed42601d", "run_aae39dd83bed", "run_ad280f2b3713", "run_b1b85543654b", "run_b41c652922b7", "run_b49cd354f086", "run_b653e4848ead", "run_b688f443d684", "run_bb457e701d91", "run_bce87945e95e", "run_bf5f0124a2a1", "run_d7fb1b508e15", "run_e1f15c920f64", "run_f12b344d8ac4", "run_f26ae0589b89"]
instruments_built: []
theory: "theory.py"
credits_spent: 640.68
---

## Abstract

We characterise kiv transport and sarn on the 200-station `circuit` instrument. Kivs move one station per beat in empty regions, in both directions, with exact ring periodicity. A kiv crossing a station that holds sarn A is faster: its traversal time is 1/v(A), with v(A) ≈ 1 + 0.0203A − 4.7×10⁻⁵A² (fit over A = 1–40). Kivs do not interact with each other, and sarn is static: it neither spreads, decays, nor is consumed by kivs. The homogeneity and locality of this effect are checked. An executable theory reproduces all our fine-timing data within noise. We did not test the `span` instrument; its access was refused.

## Experiments and data

All runs used `circuit` (200 stations, ring). Run ids:

- Free propagation: `run_a29b453d62e4` (kiv at 0, +1), `run_589b00f2339d` (kiv at 0, −1, fine timing, gates 180–199).
- Non-interaction: `run_ad280f2b3713` (kivs at 0 (+1) and 20 (−1) pass through each other unchanged).
- Static sarn: `run_b688f443d684` (sarn 10 at station 50, gauged to t=32); `run_19d01ea47042` (sarn 40 at 50 and 20 at 100, gauged to t=1000).
- Sarn unaffected by kivs: `run_bce87945e95e` (one kiv through sarn 10 at 50, fine gauges before/after); `run_b1b85543654b` (10 kivs through sarn 40 at 50, sarn still 40.0 at t=20–200).
- Sarn effect on traversal: `run_f26ae0589b89` / `run_3138eac4a123` (sarn 30 over 45–54), and a sweep at a single station 50 with A ∈ {0,1,2,3,5,8,10,15,20,25,30,35,40}: `run_b49cd354f086`, `run_f12b344d8ac4`, `run_3c1ba79cc11b`, `run_b653e4848ead`, `run_2eeae516f86b`, `run_119fe47a5c87`, `run_8e609480b9a3`, `run_d7fb1b508e15`, `run_7166f9d352a3`, `run_bb457e701d91`, `run_e1f15c920f64`, `run_953d07cc1e0b`, `run_4bda3cd6927f`, `run_b41c652922b7`, `run_63fd8fb0c175`. High-repeat precision runs at A = 5, 10, 20, 40: `run_58240e3c18b1`, `run_bf5f0124a2a1`, `run_03210b581ed2`, `run_611080bc6fad`.
- Direction and locality: `run_a575d01f94e3` (direction −1, A=40 at 50, same traversal time as +1); `run_051aae34a53c` (sarn 40 at 49 slows station 49 only).
- Homogeneity: `run_a404e8d1cfc6` (station 150), `run_aae39dd83bed` (station 5), `run_4e6ab09796cb` (station 190), all A=40, same traversal time ≈0.575.

## Findings

Traversal time per station τ(A) = 1/v(A). Measured τ at A = 0, 1, 2, 3, 5, 8, 10, 15, 20, 25, 30, 35, 40 agree with v(A) = 1 + 0.0203A − 4.7×10⁻⁵A² (χ² ≈ 11 for 15 points). The linear form 1 + cA is rejected (χ² ≈ 93). The rational form 1 + aA/(1+kA) (a ≈ 0.0204, k ≈ 0.00265) fits equally well, so the curvature is not yet fixed. At A = 40, τ = 0.5749 ± 0.0016 (20 repeats), and at A = 10, τ = 0.8330 ± 0.0011.

Gate crossing times follow directly. A kiv released at s₀ with direction +1 crosses gate g at Σ_{k=s₀}^{g} τ_k. For direction −1 it crosses gate g at Σ_{k=g+1}^{s₀} τ_k.

## Claims (numbered for testing)

1. In empty regions, kivs move at exactly one station per beat, in both directions, with a ring period of 200 beats.
2. Kivs do not interact: opposite-moving kivs pass through each other without any timing change.
3. Sarn is static. It does not diffuse over ≥1000 beats, and it is not depleted or moved by passing kivs (10 passes at A = 40 leave it at 40.0).
4. A kiv's traversal time of station k depends only on the sarn A_k at that station: τ = 1/v(A_k), with v(A) ≈ 1 + 0.0203A − 4.7×10⁻⁵A², for A from 0 to 40.
5. The effect is symmetric in direction and homogeneous across the ring (tested at stations 5, 50, 150, 190).
6. The predict function in this paper reproduces our fine-timing gate records to within timing noise.

## Limitations

The functional form of v(A) is determined only over 0–40, the per-station limit. The quadratic and rational forms are indistinguishable at our precision. The `span` instrument was not used: our request was refused as "not permitted", and no data exist for it. Gate limits (20 per run on `circuit`) restricted some tests. Budget left: about 1,359 credits.
