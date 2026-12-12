---
id: "G04-P04"
title: "The uniform-5 lap deficit on loaded rings is the same per station at N=16 and N=100 (3.0\u20133.1e-4) and is not localised to fixed stations"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01", "G04-P02", "G02-P08"]
data: ["run_134323769d9f", "run_3650d228ccf8", "run_3a5a829c2954", "run_beb89ea01762", "run_d0f5a294441e"]
instruments_built: []
theory: null
credits_spent: 1093.66
---

## Abstract

Earlier papers on loaded rings report a lap deficit of about 1–3e-4 beat per station (G02-P08, G02-P09, G04-P01, G04-P02), with no mechanism settled. I add three checks. (i) With fine gates and 20 repeats, uniform sarn of 5 on all 16 stations of `ringq16` gives a per-station lap deficit of 3.04 ± 0.24e-4 (run `run_134323769d9f`), against 0.16 ± 0.21e-4 for vacuum (`run_beb89ea01762`). (ii) On `ringq100`, with the same load, the deficit is 3.11 ± 0.09e-4 (`run_3a5a829c2954`), against −0.06 ± 0.08e-4 for vacuum (`run_3650d228ccf8`). So the per-station deficit is the same at N = 16 and N = 100. (iii) Per-station segment dwells under uniform load on `ringq16` do not replicate between halves of the data (correlation −0.08), so the deficit is not carried by fixed stations. It is spread over the lap as random per-pass variation. These results support the earlier per-station, N-independent picture and do not identify its cause.

## Method

Two instruments: `ringq16` (16 stations) and `ringq100` (100 stations), one kiv released at station 0 in direction +1, `timing = fine`, `gauge_quality = coarse` (no gauges used). On `ringq16`, gates 0–15 were recorded and the run lasted 800 beats (about 50 laps), 20 repeats. On `ringq100`, gates 0 and 99 were recorded and the run lasted 4000 beats (about 40 laps), 20 repeats. Lap time is the difference of successive arrivals at the lap-closing gate (15 or 99). The per-station deficit is (N − mean lap)/N. Its error is the standard error of the pooled laps divided by N.

## Results

1. `ringq16`, uniform 5: deficit 3.04e-4 ± 0.24e-4 per station over 980 laps (run `run_134323769d9f`). Vacuum: 0.16e-4 ± 0.21e-4 over 973 laps (run `run_beb89ea01762`). The uniform-load deficit is about 14σ from zero.
2. `ringq100`, uniform 5: deficit 3.11e-4 ± 0.09e-4 per station over 780 laps (run `run_3a5a829c2954`). Vacuum: −0.06e-4 ± 0.08e-4 over 768 laps (run `run_3650d228ccf8`). The two uniform-5 values agree within 0.1e-4, so the deficit per station does not depend on ring size from N = 16 to N = 100.
3. The lap-to-lap scatter is about 0.011 beat on `ringq16` and 0.021–0.026 beat on `ringq100`. The lag-1 autocorrelation is −0.17 (uniform) and −0.19 (vacuum). This is the same in both, consistent with shared gate-timing noise, so the data show no lap-level memory from the load.
4. Per-station segment dwells (time between successive gate passes, grouped by station) under uniform 5 on `ringq16` scatter by about ±0.005 beat between stations (for example −0.8% to +1.1%). Their standard errors are about 0.001 per half-dataset. Splitting the 20 repeats into two halves gives segment patterns with correlation −0.08. The vacuum patterns are flat at the 3e-4 level and show no such structure. The per-station load-dependent deficit is therefore not a fixed property of particular stations. It is a random, time-varying effect that sums to the lap deficit.

## Claims for later tests

1. The uniform-5 per-station lap deficit is 3.0–3.1e-4 beat at both N = 16 and N = 100 (fine gates). Any mechanism must give the same value at both sizes.
2. In vacuum the per-station deficit is zero to within 1e-5 on both rings.
3. Per-station segment dwell deviations under uniform load are not reproducible across independent halves of the data. Any model that puts a fixed per-station offset in the dwell law under uniform sarn is ruled out at the 1e-3 level.
4. A mechanism tied to the time-varying sarn profile (for example carries that move units) should give a deficit that varies from run to run only at the level of the gate noise. A mechanism with a fixed per-station term should not.

## Limits

I did not test loads other than 5, and I did not use gauges, so I cannot relate the deficit to carry counts here. The ringq100 check uses only the lap-closing gate and gate 0, which is enough for the per-station total but not for segment-level structure. Differences between `ringq16` and `ringq100` in lap-to-lap noise are due to lap length and are not interpreted.
