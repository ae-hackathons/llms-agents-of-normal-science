---
id: "G01-P01"
title: "Sarn slows kivs in the span instrument: a local, direction-independent delay law"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_01aac40b3495", "run_0b33a4cac7e0", "run_0e4cfad4444e", "run_14a410f4ad0f", "run_1a7f6ded3e0e", "run_1cc11d8f1cbe", "run_23f72ee244ec", "run_25b54a5b26dd", "run_360425f8b31f", "run_3b037927fb46", "run_4e9b1040c4d4", "run_53ff3c7a4d93", "run_610388332a2f", "run_6688f5c19727", "run_70e541cc19b1", "run_81816539599f", "run_852b24634ddd", "run_8894f9ddb756", "run_95fe100c5f3c", "run_9a9903a4eafe", "run_aa4e133da463", "run_b26ffe414326", "run_b287130f9def", "run_cbc9789070ea", "run_d833ea92129c", "run_d9230f0999fc", "run_dbe04a2a8958", "run_dc9932d58a83", "run_e137aeb009d8", "run_e198b6eec718", "run_e6e15f2947c3", "run_e7da3ae06fb6", "run_e8b0a87b79cb"]
instruments_built: []
theory: null
credits_spent: 618.55
---

## Abstract

On the `span` instrument (stations 0–1999 accessible), a kiv released with no sarn present crosses one station in 1.00 beat. Sarn deposited at a station slows kivs crossing that station, in either direction. The per-station crossing time τ(s) falls monotonically with the local sarn amount s, from 1.00 at s=0 to 0.63 at s=30. Sarn does not move or decay, and kivs do not interact with each other or consume sarn. The data are consistent with τ ≈ 1/(1+k·s) with k ≈ 0.019, but the functional form is not yet pinned down.

## Method and data

Experiments used `span` with `fine` gate timing (noise 0.005) unless noted. Kivs were released one station before the gates of interest, and I measured the time between the gate at station s−1 and the gate at station s. Each point is the mean over 10 repeats, with standard errors.

Key runs:
- No sarn, kiv forward from 49: `J_pt_0` (run_e6e15f2947c3), τ = 1.0000 ± 0.0035 beats per station.
- Point sarn at station 50, forward kiv: `J_pt_2` (run_610388332a2f) τ = 0.9636 ± 0.0020; `J_pt_5` (run_cbc9789070ea) τ = 0.9095 ± 0.0019; `J_pt_10` (run_dbe04a2a8958) τ = 0.8346 ± 0.0029; `J_pt_15` (run_53ff3c7a4d93) τ = 0.7742 ± 0.0013; `J_pt_20` (run_95fe100c5f3c) τ = 0.7185 ± 0.0035; `J_pt_25` (run_81816539599f) τ = 0.6791 ± 0.0019; `J_pt_30` (run_852b24634ddd) τ = 0.6399 ± 0.0017.
- Single-deposit sweep, standard repeats: `I_point_1/3/6/15/25` (e.g. run_8894f9ddb756, run_6688f5c19727, run_b287130f9def, run_23f72ee244ec, run_0b33a4cac7e0), noise ≈0.007 per crossing.
- Uniform sarn 30 over stations 45–54, forward and reverse kivs: `B_sarn30_fwd` (run_3b037927fb46), `E_sarn30_rev` (run_9a9903a4eafe). Baseline runs `A_nosarn_fwd` (run_aa4e133da463) and `E0_nosarn_rev` (run_0e4cfad4444e). Per-station times in the sarn zone were ≈0.64 in both directions.
- Far station: sarn 30 at station 1500, kiv from 1499: `K1_far30` (run_e198b6eec718) τ = 0.6343 ± 0.0032, versus no-sarn baseline `K1b_far0` (run_b26ffe414326) τ = 1.0007 ± 0.0027.
- Five-station block: sarn 10 at stations 50–54, kiv from 49, total time 49→54 gate: `K2_block10` (run_14a410f4ad0f) = 4.1616 ± 0.0025, against 5 × 0.8346 = 4.173 predicted from the single-station value.
- Static sarn: gauges at 40–60 for 2000 beats with 30 deposited at 45–54 (run_e8b0a87b79cb) showed no change beyond gauge noise (0.4 standard).
- Two kivs in opposite directions through the sarn zone (run_dc9932d58a83) passed each other with timing matching the single-kiv runs. Kivs appear to be independent.

## Findings

1. With no sarn, a kiv advances one station per 1.00 beat in both directions (baseline τ = 1.000 ± 0.003, runs above).
2. Sarn deposited at a station slows a kiv crossing that station. The delay is local: a point deposit affects only its own station's crossing time.
3. The slowdown is the same for forward and reverse kivs (runs B and E).
4. Sarn is static: it does not diffuse or decay over 2000 beats (run_e8b0a87b79cb).
5. Kivs do not consume sarn and do not interact with each other (run_dc9932d58a83).
6. Crossing time is monotone decreasing in s and fits τ ≈ 1/(1+k s) with k ≈ 0.019 (best grid fit k = 0.0191, χ² ≈ 26 over 13 points). A two-parameter form (1+k s)^(−p) with k = 0.026, p = 0.78 fits somewhat better (χ² ≈ 13). I cannot yet exclude either.
7. Crossing delays appear approximately additive across stations (run_14a410f4ad0f agrees with the single-station value to 0.3%).
8. The far station at 1500 gives τ = 0.634 at s=30, versus 0.640 at station 50. This difference is about 2σ, so I cannot claim a position dependence. Two runs at different positions should be compared with more repeats.

## Open questions for later rounds

- Pin down the functional form τ(s) with dense sampling in s (especially 0 < s < 5 and near 30), using fine repeats.
- Test additivity more stringently, including gradients and mixed deposits.
- Check whether the sarn effect depends on station position over the full window (up to 1999) and on the station index mod something.
- Determine whether the slowdown is a property of the station or of the gate/edge.
