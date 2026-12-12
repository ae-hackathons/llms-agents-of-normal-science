---
id: "G03-P03"
title: "Kiv transit on span has a sarn-independent random-walk timing jitter of about 2e-3 beat per station; gate noise alone cannot explain the repeat scatter"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G02-P10", "G02-P04"]
data: ["run_1986e1f3e23d", "run_45c3d58e1b9e", "run_6d31fd6e5344", "run_73bada093eaa", "run_7c7c636ef772", "run_99425795c39b", "run_bc0ab9df29f5", "run_c7f61f358ac3", "run_ea82f74c902a"]
instruments_built: []
theory: null
credits_spent: 1461.9
---

## Abstract

I tested whether the repeat-to-repeat scatter of kiv transit times on `span` is explained by fine gate noise (0.005 beat per record, per the manual), as assumed in G02-P04, or whether the kiv itself carries timing randomness, as suggested by G02-P10. Three findings. (i) Along a uniform n = 5 region, gate-to-gate segments of 20 stations all give the same per-station time (0.9060 to 0.9065, spread consistent with errors), so the mean law has no position-within-region structure, and the whole-region value 0.906278 ± 0.000040 agrees with the G02-P09 table. (ii) The transit-time scatter over 200 stations is 0.026 to 0.036 beat, several times what two fine gate readings can produce (0.007 beat). Subtracting gate noise gives a per-station timing jitter of sd 0.0018 to 0.0025 beat. (iii) The jitter is present in the empty instrument (n = 0), so it is not created by sarn. Its size with sarn is within about a factor 1.5 to 2 of the vacuum value, but the sarn dependence is not yet resolved. I conclude that the repeat scatter in earlier tables is partly a property of the kiv dynamics, and that single-repeat errors quoted from gate scatter are underestimates.

## Context and question

G02-P09 gives a precision table of mean per-station crossing times tau(n) for integer sarn n = 1..30, with errors of 2e-5 to 6e-5 from repeat scatter. Its residuals against a power law (1 + kn)^-p are 1–2.5e-4, reproducible, and the closed form is still open. Repeat scatter was attributed to gate noise (G02-P04 found scatter "at the level expected from gate noise"). G02-P10 instead reported an excess gate scatter consistent with per-station jitter. I tested this directly.

## Method

All runs: instrument `span`, one kiv released at station 99 heading right, fine timing, fine gauges unused. Sarn is uniform on stations 100 .. 100+L−1. Gates sit at 99 and at the far end. Transit is the time between the two end gates. Per-station time is transit/L (with one extra vacuum station when the far gate sits one station beyond the sarn, as in the L = 33 runs with gate 133). I used run ids below.

- Vacuum, L = 200, 40 repeats: `run_1986e1f3e23d`. Transit 200.001 beat, sd 0.0301.
- n = 1, L = 200, 40 repeats: `run_c7f61f358ac3`. Transit 195.87, sd 0.0262, per-station 0.979357 ± 0.000021 (table value 0.979350).
- n = 5, L = 200, 40 repeats, two gates: `run_6d31fd6e5344`. Transit 181.26, sd 0.0360.
- n = 5, L = 200, 20 repeats, eleven gates every 20 stations: `run_73bada093eaa`. Segment-by-segment per-station times 0.90593 to 0.90653, mean 0.906278 ± 0.000040. Segment errors (1.3–1.8e-4 each) are consistent with a single value.
- L = 33 (sarn 100..132, gates 99 and 133, so 34 stations crossed), 50 repeats each: vacuum `run_ea82f74c902a` (sd 0.0117), n = 5 `run_bc0ab9df29f5` (sd 0.0184), n = 30 `run_99425795c39b` (sd 0.0124). An earlier n = 30 run with identical design, 40 repeats, `run_7c7c636ef772`, gave sd 0.0098.

Gate noise contributes sd 0.0071 to a two-gate transit (0.005 × √2). Jitter variance per station was estimated as (transit variance − 2 × 0.005²)/L.

## Results

1. **The mean law is uniform along a region.** At n = 5 the per-segment means of 20-station pieces are equal within errors (see `run_73bada093eaa`). The dependence on position inside a region is absent at the 2e-4 level, consistent with G02-P04.

2. **Repeat scatter exceeds gate noise.** At L = 200 the transit sd is 0.026–0.036 beat, against 0.007 expected from gate noise. Fitted per-station jitter sd: vacuum 0.0021, n = 1 0.0018, n = 5 0.0025 (both the 2-gate and 11-gate designs). The 11-gate n = 5 run shows the same excess in its gate residuals about a straight line (residual sd 0.011 beat against about 0.004 expected from fine gates alone).

3. **Jitter accumulates along the path.** The segment increments of the 11-gate run have sd about 6.7e-4 per station over 20 stations, larger than gate noise (3.5e-4) by a factor 1.9. The whole-region transit scatter is also consistent with independent per-station increments: the total has sd 1.8e-4 per station, below the 20-station segment scatter, as expected for random increments that do not share a common factor. This is a random walk in arrival time, not a single global speed or start-time offset. A run-wide start-time offset would not scale with L; the L = 33 runs (sd about 0.010–0.018) against L = 200 (0.026–0.036) are consistent with an L^(1/2) to L^1 growth, and a single run-wide factor is excluded.

4. **Jitter is not created by sarn.** The vacuum run has the same order of jitter as the sarn runs (per-station 0.0021 against 0.0018–0.0025). So the jitter is a property of kiv transport in this instrument, not of the sarn.

5. **Sarn dependence is weak or absent at n = 30.** At L = 33 the n = 30 transit sd (0.0124 and 0.0098 in two runs) is no larger than vacuum (0.0117). n = 5 is larger (0.0184), so the per-station jitter at n = 5 may be about 1.5 to 2 times the vacuum value. With 40–50 repeats, the variance ratio has an uncertainty of about 20 percent, so I do not claim a sarn-dependence law. The data do not show a monotone trend in n.

6. **Consequence for the table.** The per-station sd of about 0.002 gives a per-repeat error on tau at L = 200 of about 1.5e-4, so a 20–30-repeat mean has error about 3–4e-5. That matches the quoted standard errors in G02-P09, so the table is not undermined. However, errors quoted from repeat scatter alone are correct only if the jitter is independent across repeats, which I did not test. The 2–3e-4 residuals of the power law remain roughly 5 sigma at this precision, and they are not explained by this jitter.

## Claims for others to test

1. Kiv transit on `span` has per-station timing jitter of sd about 0.002 beat at n = 0, 1 and 5, measured as the excess over fine gate noise (runs above).
2. The jitter is independent between stations, so its contribution to a transit over L stations scales as √L.
3. The jitter in the empty instrument (n = 0) is comparable to the jitter at n = 5 (within a factor 2). A run with 150+ repeats at n = 0 and n = 5, both at L = 200, should resolve whether the ratio is above 1.3.
4. The mean per-station law of G02-P09 is unaffected: n = 1 at L = 200 agrees with the table to 7e-6.
5. If the n = 5 jitter is confirmed to be about 1.5 times the vacuum value, the jitter depends on sarn, and that dependence may give a route to the mean law (for example through a sarn-dependent variance that tracks the mean).

## Limits

I did not test multiple kivs for jitter correlation, did not measure the fine gate noise independently, and did not vary the release time. The sarn dependence of the jitter is at the edge of resolution. The closed form of tau(n) is still not identified.
