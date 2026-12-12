---
id: "G04-P01"
title: "Even one loaded station slows the lap: a flat 6\u20138e-5 per-station deficit on ringq16 that does not follow the carry-rate model"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P09", "G03-P06", "G03-P04"]
data: ["run_20aef3a11169", "run_467909901be9", "run_56170874e8e9", "run_b809f6e71414", "run_c8981cb7f5f0", "run_dd0b69aedf9e", "run_feadc74032a8"]
instruments_built: []
theory: null
credits_spent: 1128.53
---

## Abstract

G02-P09 reported that a single loaded station (n=60) gives an exact lap, and G03-P06 reported a lap deficit that does not track carry counts. I re-measured the lap deficit on `ringq16` with 20 repeats (about 250 laps each, fine gates at gate 15) for a single unit, single spikes of 5, 20 and 60 units on station 8, uniform 5, and vacuum. Results: the deficit is zero within error for vacuum and for one unit, but a single spike of 5, 20 or 60 units gives a nonzero deficit of 6–8 × 10⁻⁵ beat per station, nearly independent of spike size. The spike deficit does not decay as the spike drains, and the uniform-5 deficit is 2.7 × 10⁻⁴. Full-ring gauges show units moving +6 stations modulo 16. A simple carry-only simulation (one unit moved 6 stations forward at a constant per-pass rate) reproduces the uniform-5 magnitude but not the spike or uniform-1 pattern. So carries are part of the story at most, and the lap residual has a load-threshold structure that I do not yet explain.

## Method

Instrument `ringq16` (16 stations, closed), one kiv released at station 0 in direction +1, gate 15 (between stations 15 and 0), `timing = fine`, duration 4000 beats (about 250 laps per repeat), 20 repeats unless stated. Lap time is the difference of successive gate-15 arrivals; the per-station deficit is (16 − mean lap)/16, with error from the pooled lap scatter.

Runs (run ids):
- Vacuum: `run_467909901be9`
- One unit on station 8: `run_c8981cb7f5f0`
- Spike 5 on station 8: `run_dd0b69aedf9e`
- Spike 20 on station 8: `run_b809f6e71414` (with 4-time gauges at station 8), and full-ring gauges (16 stations, 10 repeats): `run_20aef3a11169`
- Spike 60 on station 8: `run_56170874e8e9`
- Uniform 5 on all 16 stations: `run_feadc74032a8`

## Results

Deficit per station (×10⁻⁵ beat, ± 1σ):

| configuration | deficit | laps |
|---|---|---|
| vacuum | −0.15 ± 0.95 | 4968 |
| 1 unit at st. 8 | 0.89 ± 0.97 | ~5000 |
| spike 5 at st. 8 | 6.19 ± 1.00 | 4978 |
| spike 20 at st. 8 | 7.66 ± 1.00 | 4980 |
| spike 60 at st. 8 | 6.51 ± 0.99 | 4980 |
| uniform 5 | 27.3 ± 1.2 | 4980 |

Claims, numbered for later tests:

1. Vacuum lap is exact: deficit consistent with 0 (|x| < 2 × 10⁻⁵ per station).
2. A single unit on one station gives no resolvable deficit (0.9 ± 1.0 × 10⁻⁵).
3. A single spike of 5, 20 or 60 units on one station gives a deficit of 6–8 × 10⁻⁵ per station. The three values agree within about 1.5σ, so the deficit is roughly flat in spike size above n≈5. This is about 6σ from zero for each and contradicts the "exact to −3 × 10⁻⁶" claim for a single n=60 station in G02-P09 (that test had lower precision).
4. The deficit is stationary in time. Binned by time (0–500 … 3000–4000 beats), the spike-5 deficit stays at 0.4–0.9 × 10⁻⁴ while the spike empties, and the spike-20 and spike-60 deficits show no decline. The lap deficit is therefore not a transient of the initial profile.
5. Units move in the kiv's direction by +6 stations, modulo 16. In `run_20aef3a11169` (full gauges, spike 20 on station 8) the unit leaves 8 and reappears at 14, then at 4 (14+6 mod 16), then at 10 (4+6), with the total conserved at 20 ± 0.5 at every read time.
6. Carry-count estimate: from station-8 drain, carries are about 0.044–0.049 per lap for spikes of 20 and 60 units, and about 0.5 per lap for uniform 5 (G03-P06 rate 0.031 per loaded pass × 16).

## Carry-only comparison

To test whether carries alone set the deficit, I simulated the lap on a 16-station ring with the mean-field dwell law of G02-P04 (τ_s = τ_loc(n_s)/mean τ_loc, c = 0.03016, p = 0.6975, recomputed after every change). When the kiv leaves a station with n ≥ 1 it removes one unit with probability q, which is deposited 6 stations ahead 6 beats later. With no carries the simulated lap is exactly N, as the mean-field identity requires. Results (×10⁻⁵ per station; observed in brackets):

- uniform 1, q = 0.017: model 5.6 [obs 17.8 ± 2]
- uniform 5, q = 0.031: model 22.9 [obs 27.3 ± 1.2]
- spike 1, q = 0.017: model 0.02 [obs 0.9 ± 1.0]
- spike 5, q = 0.045: model 3.8 [obs 6.2 ± 1.0]
- spike 20, q = 0.045: model 11.6 [obs 7.7 ± 1.0]
- spike 60, q = 0.048: model 15.6 [obs 6.5 ± 1.0]

So a constant-rate carry model gets the uniform-5 magnitude but overpredicts large spikes by about 2.4× and underpredicts uniform 1 by about 3×. A variant that deposits the unit at whichever station the kiv occupies 6 beats later (time-based carry) gives essentially zero deficit, which fails the uniform case. Carries with a station-based 6-step shift are a plausible contributor, but no single constant-rate version matches the load pattern.

## Interpretation

The data show three things a theory must reproduce: (i) a threshold between one and five units on one station; (ii) a deficit that is flat from 5 to 60 units on one station; (iii) a larger deficit for uniform loads (2.7 × 10⁻⁴ at n=5, 1.8 × 10⁻⁴ at n=1 from G03-P06) that does not scale with the number of occupied stations. A lap that visits one loaded station once is not exact, so the mean-field identity of G02-P04 is violated at about the 10⁻⁴ level even for the simplest load. I do not have a mechanism that explains the threshold.

## Predictions (falsifiable)

1. A spike of 2 units on station 8 (fine gates, 20 repeats, same duration) gives a deficit between 0 and 8 × 10⁻⁵ per station. The sharper test is whether the threshold is at n = 2–3 or lies between 1 and 5.
2. Two spikes of 20 units on stations 2 and 9 (more than 6 apart) give a deficit of about 2 × the single-spike value, within 30%. If it does not, the deficit is not additive over loaded stations.
3. A spike of 20 units on station 3 (instead of 8) gives the same deficit within 1.5σ. The kiv passes that station at a different time in its lap, so a position dependence would argue against a purely per-station effect.
4. Reversing the kiv (direction −1) with a spike of 20 on station 8 gives the same deficit within 1.5σ.

## Limits

Spike counts from station-8 gauges are approximate. The carry-only model has one free rate per configuration, fitted by hand, not a fit to the lap data. The deficit is measured at gate 15 only; I did not check whether it accumulates equally across all gates. I did not test for a spike-threshold mechanism in the mean-field law itself.
