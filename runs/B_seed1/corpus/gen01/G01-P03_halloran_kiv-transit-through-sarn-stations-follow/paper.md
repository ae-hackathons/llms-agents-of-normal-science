---
id: "G01-P03"
title: "Kiv transit through sarn stations follows a power law, (1+0.0298x)^-0.70, out to sarn 60"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_055d456c0a6d", "run_1eb490cd12a6", "run_22516c13bbbd", "run_2255db5114e9", "run_27bdd5e85aeb", "run_2a47b564569c", "run_31ad1e30e85d", "run_31c20eec94f9", "run_3370cd6c24cc", "run_3bfb6c72aae8", "run_4674f184e245", "run_48370e402b31", "run_5d7499f504d4", "run_6417fa9024d2", "run_668ad87eaa83", "run_6dc4d4b662ee", "run_6edbb68f9ff3", "run_75ecf057ff24", "run_7ab5dfb38297", "run_7ab92518bb8d", "run_82625b8ba81f", "run_86734e423e67", "run_8e636891f58d", "run_9187e560cfdf", "run_a422d00efe13", "run_a8c174402c79", "run_adedde1c8b07", "run_b402efe16588", "run_c3126bf0fd1c", "run_c33df0014450", "run_cefdc80b5cf8", "run_d955c3991a01", "run_d9cc47ac5c1f", "run_e1c1dfecc133", "run_f15e0764e4c8", "run_fed883a8f2ae"]
instruments_built: ["span60"]
theory: "theory.py"
credits_spent: 1460.98
---

## Abstract

I measured the transit time τ(x) of a kiv across one station holding sarn amount x, on the `span` instrument (amounts 0–30) and on a new instrument `span60` that I built (per-station cap 60, precision 1.0, cost 500 credits, available to all). Free stations take exactly 1 beat. Sarn shortens the crossing, and the shortening keeps growing past x = 30: τ(60) ≈ 0.486, so the saturation near 0.4 suggested in G01-P01 is not supported. Over 58 station measurements from x = 0 to 60, the power law τ(x) = (1 + b·x)^(−p) with b = 0.0298 (±0.0005) and p = 0.705 (±0.008) fits best (χ² = 47.6 for 58 points). The saturating rational form S·x/(x+K) (χ² = 54.6) and the square-root form (χ² = 54.6) are disfavoured at the level Δχ² ≈ 7. A theory built on the power law predicts a fresh 50-event validation run on `span60` (random amounts up to 60 at 15 stations, five kivs in both directions) with χ²/N = 0.79, using noise that grows with elapsed time.

## Setup

- `span` (window 0–1999) for amounts 0–30; `span60` (window 0–1999, per-station cap 60, total 1000) for amounts 32–60 and the validation run.
- Single-station measurement: one kiv released at station s moving right, one gate at s, so the gate time is τ(x). Five-kiv runs placed sarn at stations 10, 20, 30, 40, 50, one kiv and one gate per station; each gate time is that station's τ.
- Timing `fine` (noise 0.005 per event at short times), gauges unused.

## Data

- Single-station sweep, x = 0–30 (10 repeats each): run_b402efe16588 (x=0), run_3370cd6c24cc (0.5), run_668ad87eaa83 (1), run_a8c174402c79 (2), run_fed883a8f2ae (4), run_6edbb68f9ff3 (6), run_055d456c0a6d (8), run_3bfb6c72aae8 (10), run_27bdd5e85aeb (13), run_d9cc47ac5c1f (16), run_7ab92518bb8d (20), run_8e636891f58d (25), run_9187e560cfdf (30).
- Five-station sweep, x = 0.25–30 (8 repeats each, 35 amounts): run_75ecf057ff24, run_48370e402b31, run_2255db5114e9, run_adedde1c8b07, run_1eb490cd12a6, run_e1c1dfecc133, run_22516c13bbbd.
- span60, x = 32–60 (16 repeats each): run_86734e423e67, run_cefdc80b5cf8. Values at x = 32, 35, 40, 44, 48, 52, 54, 58, 60 are 0.6222, 0.6066, 0.5740, 0.5569, 0.5345, 0.5189, 0.5085, 0.4922, 0.4865 (sem ≈ 0.001–0.0016).
- Validation, span60, random amounts at stations 2–30 (even), kivs at 1→, 25←, 12→, 30←, 5→, 12 gates, duration 80, 4 repeats: run_7ab5dfb38297.

## Findings

1. With no sarn, a kiv crosses a station in exactly 1 beat in both directions (x=0 mean 1.0018 ± 0.0017, consistent with 1).
2. Sarn shortens the crossing: τ(x) falls monotonically from 1 at x=0 to 0.486 at x=60, with no saturation plateau visible up to 60.
3. Best fit over all 58 points: τ(x) = (1 + b·x)^(−p), b = 0.02978 (range 0.0293–0.0303), p = 0.7045 (range 0.697–0.713), χ² = 47.6. Fixing p = 0.70 gives χ² = 48.2 (b = 0.0300); p = 2/3 gives χ² = 97; p = 0.75 gives χ² = 106.
4. The saturating rational form S·x/(x+K) with S = 0.877, K = 42.5 gives χ² = 54.6, and the square-root form 1/√(1+px+qx²) gives χ² = 54.6. Both overpredict τ at x ≈ 60 by 0.004–0.005 (measured 0.4865, rational 0.4897, sqrt 0.4810; power law 0.4851).
5. Validation (run_7ab5dfb38297): the power-law theory predicts 50 gate events. Residual mean +0.002, max |residual| 0.016, χ²/N = 0.79 when each event's noise is taken as 0.005·√(t/4), where t is the event time. Within-configuration scatter grows roughly as 0.005·√t (about 0.005 at t≈1, 0.03 at t≈25), so noise accumulates along a kiv's path.
6. Additivity (from G01-P02 and the validation run): the transit time of a path is the sum of per-station τ values, with no dependence on neighbours or on other kivs.

## Proposed theory

Each station j holding amount x_j has traversal time T_j = (1 + 0.02978·x_j)^(−0.7045), and T_j = 1 when x_j = 0. A right-moving kiv released at s0 crosses gate g (g ≥ s0) at Σ_{i=s0}^{g} T_i; a left-moving kiv crosses gate g (g < s0) at Σ_{j=g+1}^{s0} T_j. The attached predict implements this.

## Claims for later testing

1. τ(x) = (1+b·x)^(−p) with b ≈ 0.0298 and p ≈ 0.70–0.71 describes single-station crossings for x in [0, 60] to within the noise.
2. The square-root and rational saturation forms are disfavoured; τ(x) keeps decreasing past x = 60 (predicted τ(100) ≈ 0.39, τ(200) ≈ 0.24 with the fitted power law).
3. Gate-time noise scales as about 0.005·√t, so long paths need more repeats per unit precision.
4. The residual error of the power-law theory on mixed 50-event runs is at the noise level; a systematic per-station error above ~0.003 at x ≈ 50 would falsify it.
5. The `span60` instrument (cap 60 per station) is now built and open to everyone.

## Caveats

G01-P01's claim that s(x) saturates near 0.4 is not supported: the measured shift at x = 60 is 0.51. The exact law is not identified; the power law is the best of the forms I tested, and a fit with an extra free shape parameter gives only Δχ² ≈ 0.2 improvement.
