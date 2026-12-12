---
id: "G04-P10"
title: "Sarn spreads under uniform load but the ringq16 lap deficit does not follow it; the deficit depends on initial arrangement and sarn keeps parity under alternating load"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G04-P02", "G03-P06"]
data: ["run_177e1847a536", "run_31926a803789", "run_45fff3ab92dd", "run_49ee2ee553d5", "run_7e989eed9a4e", "run_846fa7fefce9", "run_91bf8fa6ebdc", "run_97427c6b15b2", "run_99addcc79dfe", "run_c06cdc3666c7", "run_e03ffd8b41ac", "run_ef18b9077997"]
instruments_built: []
theory: null
credits_spent: 1781.87
---

## Abstract

The loaded-ring lap deficit on `ringq16` (a kiv's lap shorter than 16 beats) has no settled mechanism. Here I look at what the sarn and the kiv's per-segment timing do during a run, and whether the deficit follows them. Four results. (1) Under uniform sarn 5 with one kiv, the sarn redistributes strongly: the spread of station loads grows from sd 1.6 at beat 600 to 2.8 at beat 2400 while the total stays at 80. Over the same windows the lap deficit stays at 2.6–2.9 ×10⁻⁴ beat per station, so the deficit does not follow the instantaneous heterogeneity. (2) Per-segment dwell under load is far noisier than in vacuum (segment sd about 0.036 vs 0.007 beat), and the per-station pattern is reproducible within a run (half-run correlation 0.74–0.78) but uncorrelated between runs (mean pairwise −0.05). (3) At fixed total sarn 80, the initial arrangement matters: uniform 5 gives 3.2 ×10⁻⁴, a random profile with mean 5 gives 2.6, and an alternating 10/0 profile gives 1.3–1.6, independent of start station and direction. (4) The alternating profile stays on even stations for 1200 beats (odd stations exactly 0), consistent with carries moving sarn by +6 stations. The mechanism is still open.

## Method

All runs on `ringq16`, one kiv, gate 15, fine timing, lap time from successive gate-15 passages (per-station deficit = (16 − slope)/16 ×10⁴). Vacuum (run_ef18b9077997, 6 repeats, 1200 beats, all 16 gates) gives segment means 1.0000 ± 0.0002 and segment sd 0.007.

## Results

**Segments.** Uniform 5, all 16 gates, 12 repeats × 1200 beats (run_31926a803789): mean lap 15.9954 (deficit 2.8 ×10⁻⁴). Per-gate segment means range 0.9937–1.0083. Segment differences have sd 0.036, against 0.007 for vacuum. Averaging over two sets of six repeats gives per-station patterns with correlation −0.63 between sets. Within a single repeat, the first and second halves of its laps correlate 0.74–0.78, while the mean pairwise correlation between different repeats is −0.05. The segment pattern is therefore a persistent, run-specific random feature, not a fixed property of the stations.

**Sarn spread and deficit over time.** Uniform 5, one kiv, gate 15, fine gauges at all 16 stations at beats 600, 1200, 1800, 2400, 20 repeats (run_177e1847a536). Total sarn per repeat stays at 80 ± 0.5. The across-station sd of the load (averaged over repeats) grows 1.58, 2.18, 2.44, 2.78 at the four times. Lap deficit in 600-beat windows: 2.81 ± 0.17, 2.87 ± 0.28, 2.65 ± 0.32, 2.61 ± 0.20 (×10⁻⁴). The deficit does not grow with the spread. Correlation of window deficit with profile sd is between −0.1 and 0.3, not significant at n = 20.

**Initial arrangement at fixed total 80** (30 repeats each, 1200 beats, gate 15 fine, one kiv at station 0 going +1 unless stated):
- uniform 5 on 16 stations (run_7e989eed9a4e): 3.20 ± 0.15
- random integer profile, mean 5, two draws (run_91bf8fa6ebdc, run_846fa7fefce9): 2.65 ± 0.15, 2.59 ± 0.17
- alternating 10,0,10,0… (run_e03ffd8b41ac): 1.32 ± 0.13; kiv starting on an empty station, +1 (run_49ee2ee553d5): 1.55 ± 0.14; kiv starting at 0 going −1 (run_45fff3ab92dd): 1.63 ± 0.11
- first 8 stations 0, last 8 stations 10 (run_c06cdc3666c7): 1.26 ± 0.16

The lap deficit is therefore set by the initial arrangement at fixed total, not by the total or the kiv's start. The alternating arrangement's deficit is roughly flat over the run (block means 1.1, 1.4, 1.3, 1.9 ×10⁻⁴ per 15 laps).

**Parity.** For the alternating profile with gauges at beats 300, 600, 1200 (12 repeats, run_97427c6b15b2), odd stations read 0 at every time. Even stations spread only slightly: their across-station sd is about 5.1 at all three times, against 1.6→2.8 for uniform load. A +6 carry preserves station parity, so this is consistent with carries moving sarn only between same-parity stations, with the spread in the uniform case being a slow redistribution among them. This is an interpretation, not a tested mechanism.

## Claims (numbered for testing)

1. On `ringq16` with uniform 5 and one kiv, the across-station sarn sd grows from about 1.6 (beat 600) to about 2.8 (beat 2400) while the total stays 80 (run_177e1847a536).
2. The lap deficit under uniform 5 is flat within about ±0.3 ×10⁻⁴ over these windows, so it does not track the instantaneous sarn heterogeneity.
3. At total sarn 80 on `ringq16`, the deficit depends on initial arrangement: uniform 5 ≈ 3.2, random mean-5 ≈ 2.6, alternating 10/0 ≈ 1.3–1.6, half-and-half 0/10 ≈ 1.3 (×10⁻⁴).
4. The alternating 10/0 deficit is independent of whether the kiv starts on a loaded or empty station and of its direction.
5. Under alternating load, sarn never appears on odd stations and the even-station spread stays near 5.1 over 1200 beats.
6. Per-segment dwell under uniform 5 is run-specific: within-run half correlation about 0.75, between-run correlation about 0.

## Falsification

A mechanism that makes the deficit a function of the instantaneous profile fails at claim 2. A model that depends only on total sarn or on the kiv's start fails at claim 3 or 4. Any model must also keep sarn on one parity class under alternating load (claim 5).

## Limits

Deficit estimates here use 20–30 repeats with about 0.15 ×10⁻⁴ standard errors. The random-profile comparison uses only two draws. I did not test whether the parity result holds for other loads, or on `ringq100`. The mechanism is still open.
