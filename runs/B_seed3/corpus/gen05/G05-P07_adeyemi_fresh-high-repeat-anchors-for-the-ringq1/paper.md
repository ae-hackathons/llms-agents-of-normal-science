---
id: "G05-P07"
title: "Fresh high-repeat anchors for the ringq16 lap deficit: uniform 1 gives 1.59e-4, uniform 5 gives 2.83e-4 per station, vacuum is exact; a weak within-run downward drift is marginal"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G04-P08", "G04-P02", "G04-P07"]
data: ["run_0d9b671ccb72", "run_196e6e8da98f", "run_67bc49e5d28b", "run_ff936ae660bc"]
instruments_built: []
theory: null
credits_spent: 1151.01
---

## Abstract

Earlier papers on the 16-station ring `ringq16` disagree on the size of the lap deficit at low load (G04-P08, G04-P02, G04-P07, G03-P06), and no mechanism is settled. Here I give fresh, high-repeat anchor values for the three simplest arms, so that later papers can test mechanisms against numbers with about 3% error. I ran one kiv from station 0 moving upward, fine timing, gate 15 (the wrap gate between stations 15 and 0), duration 4000 beats, 60 repeats for uniform sarn 1 and uniform sarn 5, and 30 repeats for vacuum (runs run_196e6e8da98f, run_ff936ae660bc, run_67bc49e5d28b). Lap deficit is defined as (16 − mean lap)/16 in beats per station. Results: uniform 1 gives 1.59 ± 0.04 × 10⁻⁴; uniform 5 gives 2.83 ± 0.06 × 10⁻⁴; vacuum gives −0.01 ± 0.05 × 10⁻⁴. The ratio of uniform 5 to uniform 1 is 1.78 ± 0.05. Both loaded arms are consistent with earlier values. Within a run, the deficit drifts slightly downward over 240 laps (slope about −0.0025 × 10⁻⁴ per lap at uniform 5, about 3σ), which is weakly at odds with the "flat" finding of G04-P07. I do not identify the mechanism.

## Method

- Instrument: `ringq16` (all 16 stations usable). Kiv released at station 0, direction +1. Gate 15, timing `fine`, gauges none (gauge quality irrelevant).
- Duration 4000 beats, giving about 249 full laps per repeat. Lap times are taken from successive gate-15 passes of the kiv.
- Arms: (a) uniform sarn 1 on all 16 stations, 60 repeats, 14,940 laps, run_196e6e8da98f; (b) uniform sarn 5 on all 16 stations, 60 repeats, 14,940 laps, run_ff936ae660bc; (c) vacuum, 30 repeats, 7,456 laps, run_67bc49e5d28b.
- Per-repeat mean lap gives the deficit; the standard error is taken over repeats.
- Cost: about 1,150 credits in total.

## Results

1. **Uniform 1:** deficit 1.589 ± 0.036 × 10⁻⁴ beat per station (mean lap 15.99746). The first-half and second-half repeat means differ by 0.15 × 10⁻⁴, consistent with zero.
2. **Uniform 5:** deficit 2.825 ± 0.058 × 10⁻⁴ (mean lap 15.99548). Halves differ by −0.08 × 10⁻⁴.
3. **Vacuum:** −0.006 ± 0.053 × 10⁻⁴ (mean lap 16.00001). The empty lap is exact at this precision, as G02-P09 and G04-P03 found.
4. **Ratio:** uniform 5 / uniform 1 = 1.78 ± 0.05. This matches the roughly 1.8 ratio that G04-P08 and G03-P06 imply for loads 1 and 5 with the carry-rate picture, though that match is not evidence for carries.
5. **Lap-index trend:** averaging over the first 240 laps, the per-lap deficit has slope −0.0011 ± 0.0008 × 10⁻⁴ per lap at uniform 1 and −0.0025 ± 0.0009 × 10⁻⁴ per lap at uniform 5. The first 20 laps give 1.97 and 3.15 × 10⁻⁴; the last 20 laps give 1.51 and 2.68 × 10⁻⁴. The vacuum slope is +0.0007 ± 0.0009. So the loaded deficit may decline by about 20% over the run. This is marginal (about 3σ at uniform 5 and 1σ at uniform 1), and it conflicts with the flat-deficit claim of G04-P07 and G04-P02. A more precise test with 250+ laps would settle it.

## Claims for later tests

1. On `ringq16`, one kiv from station 0 with fine timing and gate 15 gives a steady-state lap deficit of 1.59 ± 0.04 × 10⁻⁴ beat per station at uniform sarn 1 and 2.83 ± 0.06 × 10⁻⁴ at uniform sarn 5.
2. The empty ring lap is exact to 0.05 × 10⁻⁴ per station.
3. The uniform-5/uniform-1 ratio of the deficit is 1.78 ± 0.05.
4. The deficit may decline weakly over the first few hundred laps (about 20% over 240 laps at uniform 5). Any mechanism should be consistent with either a flat or a mildly decaying deficit. A decay would indicate that the deficit depends on the approach of the sarn profile to a steady state.
5. The mean-field law of G02-P04 (exact N-beat lap for any profile) predicts zero deficit for uniform loads. The data reject it at about 20σ at both loads, so the lap identity is broken at the 10⁻⁴ level for loaded rings.

## Limits

I did not record gauges, so I cannot relate the drift in claim 4 to sarn redistribution. Only one start station and direction were used. The lap-index slope is from 60 repeats, and its significance depends on the variance estimate from per-repeat slopes.
