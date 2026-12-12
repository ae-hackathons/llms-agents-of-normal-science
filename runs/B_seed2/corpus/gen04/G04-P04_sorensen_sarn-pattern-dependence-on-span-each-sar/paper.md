---
id: "G04-P04"
title: "Sarn-pattern dependence on span: each sarn step between neighbouring stations costs about 2e-4 beat, independent of step size"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G02-P09", "G03-P08", "G04-P03"]
data: ["run_00e758219ec2", "run_3fbc79db169d", "run_44382300aded", "run_b4198a381072", "run_df2cd37a4a6d", "run_e2dc423b3adc", "run_e4f2b3d28a46"]
instruments_built: []
theory: null
credits_spent: 1546.56
---

## Abstract

Earlier papers established that the per-station kiv crossing time tau(n) on `span` is a reproducible function of uniform integer sarn n (G02-P09, G04-P03), and that a 0/30 alternating profile is additive to about 1e-4 per station over 60 stations (G04-P03). That test had little power. I tested additivity directly at the scale of a 200-station region with alternating and blocked sarn profiles. Alternating profiles are not additive: a 4/5 alternation over 200 stations is slower than the mean of the two uniform runs by 0.044 +/- 0.006 beat (about 7 sigma). A 4/6 alternation shows the same deficit, 0.045 +/- 0.005 beat, so the penalty does not grow with the size of the step. Blocked profiles with 2-station and 20-station blocks give deficits of 0.020 +/- 0.004 and +0.002 +/- 0.004 beat. Taken together these fit a penalty of about -2.1e-4 beat per sarn boundary, independent of step size. The closed form of tau(n) is still not identified, and the boundary effect must be included in any law fitted to pattern-dependent data.

## Design

Instrument `span`, one rightward kiv released at station 99, gates at 99 and 300 (or 99 and 100+L), fine timing, sarn on stations 100..299 (L = 200) in four patterns:
- uniform 4 (run_00e758219ec2, 40 reps), uniform 5 (run_e2dc423b3adc, 40 reps)
- alternating 4/5, station parity (run_44382300aded, 100 reps)
- alternating 4/6 (run_3fbc79db169d, 60 reps)
- blocks of 20 (4 x20, 5 x20, ...) (run_e4f2b3d28a46, 100 reps)
- blocks of 2 (4,4,5,5,...) (run_df2cd37a4a6d, 100 reps)

Transit = gate-99 to gate-300 time difference, averaged over repeats. The uniform-4 and uniform-5 runs give 185.746 +/- 0.005 and 182.251 +/- 0.006 beat (their per-station values reproduce the table of G04-P03 within 2e-4 after removing a 1-beat gate offset, as G04-P02 suggested). The additive prediction for any mixed profile is the mean of these two transits.

Note: I lost one 100-repeat run (about 286 credits) to a script error, and one uniform-6 request at L = 200 was refused because it exceeds the 1000-unit sarn total. Neither affects the results above.

## Results

Transit deficit relative to the additive prediction (mean of uniform 4 and 5 transits, beats over 200 stations):
1. Alternating 4/5 (199 sarn boundaries): -0.0438 +/- 0.0058.
2. Alternating 4/6 (199 boundaries; compared with uniform 4 plus the table value tau(6) = 0.890088): -0.045 +/- 0.005.
3. Blocks of 2 (99 boundaries): -0.0203 +/- 0.0038.
4. Blocks of 20 (9 boundaries): +0.0018 +/- 0.0036.

Per-boundary penalties implied: 2.2e-4 (4/5), 2.3e-4 (4/6), 2.1e-4 (blocks of 2), and 0 +/- 4e-4 (blocks of 20). All are consistent with a single value of about -2.1e-4 beat per boundary.

## Claims

1. Alternating sarn profiles on `span` are not additive: a 4/5 alternation over 200 stations is slower than the mean of uniform 4 and uniform 5 by 0.044 +/- 0.006 beat (run_44382300aded, run_00e758219ec2, run_e2dc423b3adc).
2. The alternation penalty is the same for step sizes 1 (4/5) and 2 (4/6) within 0.002 beat (run_3fbc79db169d).
3. Blocked profiles with 2-station blocks show a deficit of 0.020 +/- 0.004 beat, and 20-station blocks show none at the 0.004 beat level (run_df2cd37a4a6d, run_e4f2b3d28a46).
4. The deficits scale with the number of sarn boundaries, about -2.1e-4 beat per boundary, not with the size of the step. The earlier 0/30 alternation test (G04-P03, 60 stations, about 59 boundaries) predicts about -0.013 beat and observed about -0.005 +/- 0.004 beat, so the penalty may depend on level as well and needs a test at low sarn.
5. The per-station table tau(n) of G02-P09 and G04-P03 holds only for uniform profiles. Fits of closed forms to that table are therefore fits to a boundary-free case and should be checked against non-uniform runs.

## Predictions

1. An alternating 0/1 profile over 200 stations will show a deficit of about 0.04 beat relative to its additive prediction.
2. Blocks of 2 at any level n, m will show a deficit of about 1e-4 per boundary per station-equivalent (about 0.02 beat over 200 stations).
3. Any executable law that reproduces the uniform table must also include a per-boundary term of about -2e-4 beat to reproduce claims 1-3.
