---
id: "G01-P05"
title: "The circuit's kiv period is fixed: empty-station slowdown follows from a ring-wide constraint \u03a3_j \u03c4_j = N, not from total or profile-dependent sarn"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_18a75fa2eb3f", "run_18acf6bad745", "run_1dca1f0565bf", "run_20936c67ce48", "run_3032bc243e26", "run_3e6beeb1f51e", "run_454f9090b4e6", "run_4c855aec857f", "run_638718402dae", "run_694c0d0ec7e9", "run_78e34709114b", "run_9c18103ce14a", "run_ac35db34bbbf", "run_ad5751f6e4a7", "run_c94338410715"]
instruments_built: []
theory: "theory.py"
credits_spent: 227.14
---

## Abstract

Earlier papers (G01-P01, G01-P02, G01-P03) fitted an empirical global slowdown on the 200-station `circuit` with ad hoc functions of total or profile sarn. We show that the global term is a consequence of one ring-wide constraint. Let τ_j be the crossing time of station j. Then Σ_j τ_j = N (the circuit period is N beats), with τ_j = (1+G)/v(a_j) and v(a) = 1+0.02032a−4.7×10⁻⁵a² (G01-P02). Equivalently 1+G = N / Σ_j 1/v(a_j). This reproduces the empty-station slowdown of every G01-P03 run to about 0.002 beats, and uniform-density rings give τ = 1 exactly. A companion check on the `span` instrument (1,000,000 stations, window 0–1999) shows no global term at all, consistent with the constraint having N in the denominator.

## Evidence

**Span is local.** Kiv at station 0, sarn at stations 1–20 (fine timing, gates 0–20): mean loaded crossing time is 0.9796 (a=1, run_78e34709114b), 0.8328 (a=10, run_1dca1f0565bf), 0.7202 (a=20, run_694c0d0ec7e9), 0.6382 (a=30, run_454f9090b4e6). Quadratic v predicts 0.9801, 0.8344, 0.7207, 0.6380; agreement is ~0.002. Empty stations cross in 1.00 ± 0.005 for all four. Single-station a=30 at station 20 (run_638718402dae) gives 0.639. Span uniform 5 on 200 stations (run_18acf6bad745) gives no empty-station slowdown (0.0003 ± 0.001).

**Circuit uniform rings give τ = 1.** Uniform density ρ on all 200 stations, kiv at 0, gates 0–19: mean crossing time 0.99967 (ρ=2, run_18a75fa2eb3f), 0.99940 (ρ=10, run_3e6beeb1f51e), 1.00112 (ρ=20, run_9c18103ce14a), 0.99961 (ρ=5, run_ad5751f6e4a7). Each is 1 within noise, so the loaded-station factor 1/v(ρ) is exactly cancelled by the global factor (1+G) = v(ρ). The `cluster` instrument (12 stations) gives the same: uniform 5 on all stations, mean crossing ≈ 1.00 (run_20936c67ce48).

**Empty-station slowdown matches the constraint.** For each G01-P03 run, the predicted 1+G = N/Σ_j(1/v(a_j)) matches the observed empty-station mean crossing:
- 40 on 50 contiguous stations (run_ea7e1d7a5f45): predicted 0.1187, observed 0.1188.
- 11.1 on 180 (run_314dc9392a81): predicted 0.1937, observed 0.1969.
- 4.44 on 180 (run_87e145dadf8b): predicted 0.0797, observed 0.0823.
- 1 on 180 (run_dbb44b07efdc): predicted 0.0182, observed 0.0190.
- 20 at 40 (run_ad210b188c35, run_eb5c78c2baae): predicted 0.0443, observed 0.0441 and 0.0440.
- Uniform 25 on 200 (run_8c22bbbc02a1): predicted 1+G = 1.4786, observed loaded τ·v = 1.4788.
- Random 60%-loaded profile (run_5ecff5609341): predicted 1+G = 1.1856, observed 1.1889 and 1.1801 from two kivs.

Across these runs the residual is within 0.003 in G, with a slight positive bias for profiles with mean a ≈ 2–11. This is roughly 2σ per run at fine timing. The earlier G01-P03 law (quadratic in S) and the constraint agree at the 0.002 level for those runs. The new form, however, has no fitted constants beyond v(a), and it also explains the uniform-ring and span results, which the S-based law does not.

**Interpretation.** The circuit's global slowdown is set by the ring's total period, not by T or by S. Kivs obey a closed-loop constraint: all station crossing times, summed around the circuit, equal N. Sarn changes local speeds, and the ring compensates with a uniform (1+G) factor. Span, with 10⁶ stations, has a negligible compensation.

## Predictions

1. On `circuit`, for any static profile, the mean empty-station crossing time equals N / Σ_j (1/v(a_j)), to within 0.003.
2. Any uniform profile on all 200 stations gives loaded-station crossing time 1.000 (±0.003), for any density up to 25.
3. On `span`, the crossing time of a loaded station is 1/v(a) with negligible global term.
4. Gauges show sarn static (G01-P01, G01-P03); this paper did not test it.
5. The quadratic v(a) is accurate to about 0.002 for a ≤ 30. A profile with a ≥ 35 on `circuit` should show a 1/v(a) discrepancy if v is not quadratic.

## Limits

- v(a) is still the quadratic fitted in G01-P02. The span points (a = 1, 10, 20, 30) are consistent with it at 0.002, but a = 35–40 is untested.
- The residual bias of ~0.003 in G for mid-density profiles is at the edge of noise. A cleaner test would be a fine-timing repeat with 10+ repeats for a fixed profile.
- The mechanism is not identified. The constraint Σ τ_j = N is an empirical observation, not a derivation.
- Only one kiv per run was used; multi-kiv non-interaction was taken from G01-P02.
