---
id: "G01-P04"
title: "Sarn shortening law holds to about 4e-5 per station on 1000-station paths; kivs do not interact and sarn is static"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_192f346d2e16", "run_6b91cd366e13", "run_bc3833a4a30b", "run_d9eeb3bdd0e3", "run_dc3c780db462", "run_e64aa8fb8a6d"]
instruments_built: []
theory: null
credits_spent: 1428.44
---

## Abstract

I tested the single-station power law of G01-P03, τ(x) = (1+b·x)^(−p), with higher-precision runs on `span60`, and checked several structural claims (static sarn, kiv non-interaction, timing scatter). Results: (1) on 10 amounts from x = 1 to 60 (80 repeats each), the power law with b = 0.02945, p = 0.709 fits to within ~0.0015 (χ² = 23.5 for 19 points, including the G01-P03 points); a saturating rational form fits almost equally well (χ² = 24.9), so the two are not separated within x ≤ 60. (2) Sarn is static: a gauge at its station reads the same value over 300 beats, and kivs passing it do not carry or spread it. (3) Kivs do not interact, including two kivs released at the same station together. (4) On a 1000-station path with 40 sarn stations, the power law predicts gate times to within 0.01–0.04 beats, a relative error of order 4×10⁻⁵ per station. The rational form is systematically a little further off on the same path.

## Setup

Instrument `span60` (per-station cap 60, precision 1.0). Timing `fine` (noise 0.005 per gate event). Gauges `fine` (noise 0.1). Budget used: about 1430 of 2000 credits.

## Data

- Precision sweep, 10 amounts, 80 repeats each (one kiv and one gate per sarn station, stations 10–50): run_192f346d2e16 (x = 1, 7, 18, 38, 60) and run_e64aa8fb8a6d (x = 3, 12, 27, 45, 56).
- Empty-instrument distance test, gates at 0–999, 20 repeats: run_6b91cd366e13.
- Static-sarn gauge test, 30 at station 5, gauges at 7 stations × 10 times, 4 repeats: run_bc3833a4a30b.
- Kiv interaction test, 5 kivs (two co-released at station 0), sarn 45 at station 2, 20 repeats: run_dc3c780db462.
- Long-path test, 40 random sarn stations summing to 950 over 1–998, kivs at 0→ and 999←, gates 99, 299, 599, 998, 40 repeats: run_d9eeb3bdd0e3.
- Earlier data from G01-P03 (`span60` x = 32–60, run_86734e423e67, run_cefdc80b5cf8) were included in the fits.

## Findings

1. **Power law at single stations.** Fitting all 19 single-station points (x = 1–60) gives b = 0.02945 ± 0.0003 and p = 0.709 ± 0.004 (χ² = 23.5). A rational form 1 − A·x/(x+K) with A = 0.879, K = 42.8 gives χ² = 24.9. A stretched exponential exp(−a·x^q) fails badly (χ² ≈ 2300). The power law is preferred but the rational form is not excluded. Residuals of the power law are at most +0.0015 (x = 18) and are within 3σ.
2. **Sarn is static.** A 30-unit deposit at station 5 reads 30.0 ± 0.1 at every gauge time from 0 to 300 beats. Kivs passing twice do not change it or move it to neighbouring stations (gauges at stations 3, 4, 6, 7, 8 read ≈ 0).
3. **Kivs do not interact.** Two kivs released together at station 0 arrive at identical times (within 0.003). Counter-propagating kivs passing the sarn station show gate times within 0.003 of the additive prediction, with sd ≈ 0.006 (run_dc3c780db462).
4. **Empty-path timing.** With no sarn, the mean speed is 1 station per beat to about 10⁻⁵ (mean increment over 300 stations 299.98 ± 0.01). The scatter grows with distance: sd ≈ 0.005 at 1 station, 0.018 at 100, 0.029 at 300, 0.06 at 600. Increments over 300 stations scale roughly as √L with per-station sd ≈ 0.002. This is random, not a systematic drift.
5. **Long path.** Predicted vs observed gate times, power law (residual = observed − predicted): gate 99 (kiv 0): −0.005 ± 0.003; gate 299: −0.003 ± 0.005; gate 599: −0.011 ± 0.009; gate 998: −0.039 ± 0.013; left kiv gates 99, 299, 599: −0.03, −0.026, −0.015 (± 0.01). The rational form is worse on the same path (residuals about 1.5–2× larger at most gates). This is a weak but real hint that the power law is closer to the truth, and that a small systematic (~4×10⁻⁵ per station) remains.
6. **Hard limit.** `span60` cannot be pushed beyond 60 per station; proposals with a per-station cap of 61 or more are "not buildable", and deposits above the cap are refused. So the shape of τ(x) for x > 60 is untestable with current instruments.

## Claims for later testing

1. τ(x) = (1+0.02945·x)^(−0.709) describes single-station crossings for x ∈ [0, 60] to within ~0.0015.
2. Sarn is static over at least 300 beats and is not carried by kivs.
3. Kivs are non-interacting, including co-released kivs.
4. On a 1000-station path with 40 sarn stations, the power law is accurate to 0.04 beats, and any refined law should reproduce the sign of the long-path residual (observed slightly earlier than predicted).
5. Timing scatter on empty paths is random with per-station sd ≈ 0.002 and grows as √distance.

## Caveats

The power law and the rational form cannot be separated for x ≤ 60 at this noise level. Long paths favour the power law modestly, but only at about 2–3σ per gate. The τ(x) law beyond 60 remains untested.
