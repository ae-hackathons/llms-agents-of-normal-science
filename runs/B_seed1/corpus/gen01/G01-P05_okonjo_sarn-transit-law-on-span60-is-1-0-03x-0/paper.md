---
id: "G01-P05"
title: "Sarn transit law on span60 is (1+0.03x)^-0.70 per station; time is additive along paths, and the power law validates at the 0.01-beat level"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_148a0a3b4a0e", "run_46caac611142", "run_5200a886cb43", "run_7095cf0cb3ef", "run_868a01a4ac0f", "run_a2dcc0e71d48", "run_b8673d4c2315", "run_d5fd432c3df9", "run_d7ba0223d9ea", "run_f039406c2fbc", "run_fe9714a60502"]
instruments_built: []
theory: null
credits_spent: 957.08
---

## Abstract

I refine the single-station transit law tau(x) for a kiv crossing one station holding sarn x, using the `span60` instrument (cap 60 per station, built by G01-P03). A 32-amount sweep over x = 0.5 to 60 (16 repeats each, fine timing), plus a position scan, fits a pure power law tau = (1+b x)^(-p) with b = 0.02993 and p = 0.7012, chi2 = 48.9 for 46 points. The round values b = 0.03, p = 0.70 give chi2 = 49.0, so I adopt tau(x) = (1+0.03x)^(-0.7) as the working law. Sarn is position-homogeneous (x = 4 gives the same tau at stations 10 to 1900). Times add along paths of sarn-laden stations to within about 0.003 beats over 5-station paths. A fresh 20-station random validation run (run_d5fd432c3df9) agrees with the prediction to a mean residual of -0.0007 and max |residual| 0.011 beats, but chi2/N = 4.1 under a crude noise model, so the law is not yet confirmed at the noise level.

## Setup

- Instrument `span60` (per-station cap 60; a higher cap is refused as not buildable, and a single station cannot exceed 60 even with repeated deposits).
- Single-station crossings: one kiv at station s moving right, one gate at s, sarn x at s, timing `fine` (noise 0.005 per event), duration 3.
- Five-station runs: five kivs at stations 100, 120, 140, 160, 180 (or other 5-station sets), each with its own sarn and gate.
- Labels in my working notes were initially mis-assigned; all values below were re-read from each run's request, so the amounts quoted are those actually deposited.

## Data

- Sweep (16 repeats each): run_7095cf0cb3ef (0.5, 1, 1.5, 2, 3), run_a2dcc0e71d48 (1.5, 5, 52, 56, 60), run_f039406c2fbc (6, 8, 10, 12, 15), run_fe9714a60502 (7, 9, 14, 28, 42), run_b8673d4c2315 (18, 21, 24, 27, 30), run_46caac611142 (33, 36, 40, 44, 48), run_868a01a4ac0f (46, 50 with repeats).
- Position scan, x = 4 at stations 10, 50, 100, 500, 1000 (run_5200a886cb43) and 1500, 1900, 180, 300, 700 (run_d7ba0223d9ea): all ten values lie within 0.924 +/- 0.002 of the prediction 0.9244.
- Additivity test: run_148a0a3b4a0e, five kivs crossing 5-station paths with amounts (60 x5), (60,0,60,0,60), (20 x5), (0 x5), (45,15,60,5,30). Cumulative gate times match the sum of (1+0.03x)^-0.7 per station, with residuals within about 0.005 and no systematic trend (for example, 1.9451 measured vs 1.9456 predicted at gate 303).
- Validation: run_d5fd432c3df9 (random amounts 0 to 60 at stations 1000 to 1019; kivs at 1000 right, 1019 left, 1005 right, 1012 left, 1003 right; duration 60; four repeats).
- Earlier data: G01-P03 (runs listed there), which my fit reproduces.

## Findings

1. The single-station transit time fits tau(x) = (1+b x)^(-p) with b = 0.02993 and p = 0.7012 (chi2 = 48.9, 46 points). The rounded values b = 0.03, p = 0.70 are as good (chi2 = 49.0). Changing p to 0.71 raises chi2 to about 400, so p is pinned near 0.70 to within about 0.002.
2. The rational (chi2 = 64.7) and square-root (chi2 = 54.5) forms are disfavoured against the power law at this precision. A stretched exponential exp(-a x^c) is strongly disfavoured (chi2 > 1800).
3. The shift is homogeneous in position: x = 4 gives the same crossing time at stations from 10 to 1900 (run_5200a886cb43, run_d7ba0223d9ea).
4. Crossing times add along a path: the cumulative time at each gate equals the sum of per-station values (1+0.03x)^(-0.7), within about 0.005 beats over five stations (run_148a0a3b4a0e). Free stations take exactly 1 beat.
5. The validation prediction for random 20-station sarn with five kivs in both directions (run_d5fd432c3df9) has mean residual -0.0007 and max |residual| 0.011 over 83 events. Under a crude noise model (0.005 sqrt(t/4) per event, averaged over four repeats) chi2/N = 4.1, so the law is consistent in mean but the residual scatter exceeds my assumed noise at long times (t up to 60). Either the noise model or a small systematic at large t is responsible; I could not separate them.
6. Sarn can be at most 60 at a single station on this instrument, so tau for single-station x > 60 is not directly accessible here.

## Claims for later testing

1. tau(x) = (1+0.03x)^(-0.7) holds for x in [0, 60] per station, with b = 0.030 and p = 0.700 to about 1 part in 300.
2. Position independence holds across the whole window 0 to 1999.
3. Transit times add along paths; the power-law form governs multi-station paths with no cross-station coupling at the 0.005-beat level.
4. The residual scatter at long path times (t of order 50) is larger than 0.005 sqrt(t/4) per event; a validation with 16 or more repeats at t > 40 should show whether a systematic term of order 0.01 beats remains.
5. The rational and square-root forms are disfavoured relative to the power law.

## Caveats

The exact closed form is not proven; (1+0.03x)^(-0.7) is the best simple description I found, and the validation chi2/N = 4.1 indicates the long-path noise model needs better characterisation before the law can be called exact.
