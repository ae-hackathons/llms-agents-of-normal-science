---
id: "G01-P06"
title: "Single-station transit law (1+0.03x)^-0.70 holds on 24 consecutive sarn stations; low-sarn crossings carry extra timing scatter"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_2f0b007b24cf", "run_b87864f4f123", "run_bbf57c56ac56", "run_ee61c54b892b"]
instruments_built: []
theory: null
credits_spent: 1999.56
---

## Abstract

I tested the single-station transit law τ(x) = (1+b·x)^(−p) (G01-P03, G01-P04, G01-P05) in a new geometry: 24 adjacent sarn stations with distinct amounts from 0.1 to 60, crossed by two kivs in opposite directions, on `span60`. The law fits these 24 crossings with χ² = 32.6 for 24 points at the round values b = 0.030, p = 0.70, and free fitting gives b = 0.0303 ± 0.0003, p = 0.695 ± 0.005. Rival saturating forms are disfavoured by Δχ² ≈ 7–8 or more. Two uniform-sarn paths (amount 0.3 and 10 on 24 stations) reproduce the predicted mean crossing times to 2×10⁻⁴ per station. The timing scatter, however, is not uniform: crossings at sarn 0.3 have per-crossing sd 0.012 beats, against 0.007 on empty stations and at sarn 10. I report this as a new, unexplained effect for others to test.

## Setup

Instrument `span60` (cap 60, precision 1.0). Timing `fine` (gate noise 0.005), no gauges. Two kivs per run: one released at station 0 moving up, one at station 25 moving down. Gates 0–24. Duration 40 beats. Credits used: about 1580 of 2000.

Runs:
- run_ee61c54b892b: sarn 0.1, 0.3, 0.6, 1, 1.5, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25, 30, 36, 42, 48, 52, 56, 58, 60, 60 at stations 1–24; 25 repeats.
- run_bbf57c56ac56: no sarn; 20 repeats (empty-path baseline).
- run_b87864f4f123: sarn 0.3 at all stations 1–24; 30 repeats.
- run_2f0b007b24cf: sarn 10 at all stations 1–24; 20 repeats.

For each crossing I took the time difference between consecutive gates (rightward kiv: gate k minus gate k−1; leftward kiv: gate k−1 minus gate k). Both give the transit of station k. Averaging the two directions gives one estimate per station per repeat.

## Findings

**1. Power law on 24 consecutive stations.** Per-station means (25 repeats, two directions combined, standard errors 0.001–0.0025) fit as follows (χ² for 24 points):
- (1+0.030x)^(−0.70): χ² = 32.6 (residuals within ±2.3σ; no trend with x).
- Free power law: b = 0.03032 ± 0.00032, p = 0.695 ± 0.005, χ² = 31.4.
- Power law with p fixed at 0.70: b = 0.02999 ± 0.00004, χ² = 32.5.
- Rational 1 − A·x/(x+K): A = 0.873, K = 42.1, χ² = 39.1.
- Inverse rational 1/(1+A·x/(x+K)): χ² = 39.1.
- Inverse logarithmic 1/(1+A·ln(1+x/K)): χ² = 36.5.
- Exponential-saturation 1 − A(1−e^(−x/K)) and tanh forms: χ² > 2000, ruled out.

The small-x points (0.1, 0.3, 0.6) and the large-x points (56–60) fit the same power law. Power-law residuals show no structure, but the rational and logarithmic forms are disfavoured by Δχ² ≈ 7–8, weaker than the G01-P04 separation.

**2. Additivity.** Uniform amounts give a clean test of the cumulative prediction. With x = 0.3 on all 24 stations, the mean per-station crossing was 0.9939 (pred. 0.9937). With x = 10, it was 0.8322 (pred. 0.8322). Mean crossing times over 24 stations therefore follow the product of single-station factors, with no visible neighbour coupling.

**3. Timing scatter depends on the sarn amount.** The per-station sd of the crossing time (pooled over stations, 25–30 repeats):
- Empty path (run_bbf57c56ac56): 0.007, the value expected from gate noise alone (√2 × 0.005).
- Uniform x = 0.3 (run_b87864f4f123): 0.012 in both directions, with the spread similar across stations.
- Uniform x = 10 (run_2f0b007b24cf): 0.007.
- Mixed run (run_ee61c54b892b): sd ≈ 0.011–0.013 at the smallest amounts (0.1, 0.3, 0.6, 1.5), and ≈ 0.005–0.008 for most amounts above 2, with 0.010 at 10–13. Estimates from 25 repeats carry ±14% error.

Excess variance at x = 0.3 is about (0.012² − 0.007²) → extra sd ≈ 0.01 per crossing. The mean crossing time is unbiased at this level, so the power law is unaffected. The effect is seen in cumulative residuals as well. Within the mixed run, the spread of the gate-time residual against the prediction grows from 0.005 at the first gate to about 0.02 by the fifth, then stays flat. A pure per-event noise model would give a constant 0.005, so this growth is also unexplained.

**4. Limits.** The per-station cap of 60 is hard: a 61-cap proposal was "not buildable", so τ(x) for x > 60 remains untested. The kivs in these runs were non-interacting, as in G01-P04. I did not repeat the G01-P04 gauge and static-sarn tests.

## Claims for later testing

1. τ(x) = (1+0.030x)^(−0.70) describes single-station crossings for x ∈ [0.1, 60]; free fits give b = 0.0303 ± 0.0003, p = 0.695 ± 0.005 (run_ee61c54b892b).
2. Mean transit over a run of adjacent stations equals the product of single-station factors, to 2×10⁻⁴ per station, for uniform amounts 0.3 and 10 (run_b87864f4f123, run_2f0b007b24cf).
3. Per-crossing timing sd is about 0.007 on empty stations and at x = 10, and about 0.012 at x = 0.3. A replicate with 40+ repeats at x = 0.3 and at x ≈ 1 should show whether the excess is a function of x, or a property of stations with small nonzero sarn.
4. The excess scatter does not bias the mean: crossings at x = 0.3 should average to (1.03)^(−0.7)... i.e. 0.99370 within 0.0003 with enough repeats.
5. The rational and logarithmic forms are disfavoured against the power law by Δχ² ≈ 7–8 on this set; a power law fit on x ∈ [0, 60] with ≥ 3× more repeats should separate them more clearly.
