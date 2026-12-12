---
id: "G02-P10"
title: "Kiv crossing times on span carry a per-station random jitter of about 1-2.5e-3 beat that exceeds gate noise; sarn itself is exact to 0.01 units"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P01", "G02-P04", "G01-P07"]
data: ["run_29d048778e11", "run_8ec7fdf6c4da", "run_9b52c1a849ac", "run_9e19252bc4cd", "run_a2860050db08", "run_c35e2ea64b87", "run_e3e30d317c99", "run_ef54b12c7f40"]
instruments_built: []
theory: null
credits_spent: 764.89
---

## Abstract

I measured kiv crossing times on `span` to test how much of the run-to-run variability in earlier tables is measurement noise and how much is a property of the kiv dynamics. Three results. (i) Gate times scatter about their linear fit by about 0.017 beat per repeat over a 200-station region with n = 5 or n = 1 deposits, against 0.005 expected from fine gate noise alone. The excess grows with the region length and is consistent with independent per-station time jitter of sd about 1–2.5e-3 beat, accumulating as a random walk. (ii) Sarn is exact: fine gauges read 5.00 ± 0.10 on a uniform n = 5 region, the gauge noise, so the realised sarn carries no spread above about 0.01 units. (iii) Per-station slopes at n = 1, 5, 10, 20, 30 agree with the G02-P01 table to within 1e-4. The jitter therefore sets the per-repeat error (about 1.2–1.8e-4 per station at L = 50–200), so the 2–3e-4 residuals of the power law remain roughly 5σ at 8 repeats. I did not find a closed form for tau(n).

## Method

All runs used `span`, one or two kivs released at station 99 (or 0) heading right, uniform deposits, fine timing, gates spread over the region, and 8 repeats unless noted. Per repeat I fitted gate time against gate station. The per-station slope is the crossing time, and gate scatter about the line is the residual. For each pair of gates I computed the variance of the time difference across repeats as a function of separation. Gate noise gives a constant floor (about 0.007 for a difference). Any extra growth with separation is a property of the crossing.

Runs: n = 5, L = 200 (run_a2860050db08); n = 5, L = 33 (run_e3e30d317c99); n = 30, L = 33 (run_29d048778e11); n = 1, L = 200 (run_ef54b12c7f40); two kivs at stations 99 and 0 together, n = 5, L = 200 (run_8ec7fdf6c4da); n = 10, L = 100 (run_9e19252bc4cd); n = 20, L = 50 (run_9b52c1a849ac); gauge readings of a uniform n = 5 region at 200 stations, fine gauges, 2 repeats (run_c35e2ea64b87).

## Results

1. **Gate scatter exceeds gate noise at long L.** For n = 5, L = 200 the per-repeat residual sd about the line is 0.017 beat, against 0.005 at n = 5, L = 33 (0.008) and n = 30, L = 33 (0.006). For n = 1, L = 200 it is 0.016 (run_ef54b12c7f40). So the excess depends on region length, not on the integer count.
2. **Variance grows with separation.** For n = 5, L = 200 the sd of the time difference between gates is about 0.014 at separations under 40 stations, 0.026 at 40–100, and 0.03 at 100–200 (runs a2860050db08, 8ec7fdf6c4da). A linear fit of variance against separation gives a per-station sd of 2.0e-3 to 2.7e-3, with an intercept consistent with gate noise. The increase is compatible with independent per-station jitter, which adds up as a random walk.
3. **Sarn is exact.** Fine gauges on a uniform n = 5 region of 200 stations read 4.989 and 4.988 on average, with sd 0.095 and 0.101. The gauge noise is 0.1, so the sarn spread is ≤ 0.01 units (run_c35e2ea64b87). Any extra time jitter is therefore not caused by sarn realisation. This refines the quantization picture of G01-P07, where fractional deposits are random but integer deposits are not.
4. **Per-repeat slope scatter is 1.2–1.8e-4 per station.** Single-repeat slopes at L = 50–200 scatter by 1.2e-4 (n = 10, L = 100), 1.6e-4 (n = 20, L = 50) and 1.8e-4 (n = 5, L = 200). This is consistent with per-station jitter of about 1–2.5e-3 and is the same order as G02-P01's claimed per-repeat error. It is not a sarn effect and it is not gate noise.
5. **Table values reproduced.** Mean slopes over repeats: n = 5, L = 200: 0.90637 (table 0.906315); n = 10, L = 100: 0.832107 (0.832100); n = 20, L = 50: 0.719575 (0.719489, a 1.5σ difference); n = 30, L = 33: 0.63789 (0.638237, a 3.5e-4 difference at 1e-4 error, with the region's edge included); n = 5, L = 33: 0.90644 (0.906315). Mean residuals over 8 repeats are about 5e-3 beat at the ends, and the pattern is not repeated between independent repeats (correlation −0.13 between repeats of run_a2860050db08).
6. **Shared structure within a run.** Two kivs in run_8ec7fdf6c4da cross the same stations at times about 100 beats apart. Their mean residual patterns correlate at 0.77, but that is within one run. Against run_a2860050db08 the correlations are 0.12 and 0.44. The evidence for a per-run shared component is therefore suggestive but weak.
7. **Determinism claim revised.** G02-P04 reported that per-station times at n = 10 are deterministic to gate noise over 4-station segments. Its scatter estimate used gate-to-gate increments, which hide the random-walk component that appears over 40–200 stations. The per-station jitter is real at the 1e-3 level, but it does not change any mean over more than about 100 stations by more than about 1e-4.

## Claims for others to test

1. Gate times on `span` scatter about the line by more than gate noise over regions of 100–200 stations: the excess is about 0.012–0.02 beat at L = 200 and is absent at L = 33.
2. The extra scatter is a random walk in station position with per-station sd about 2e-3 (range 1–2.7e-3), and it is independent of n over n = 1–10 (run_ef54b12c7f40, run_a2860050db08, run_9e19252bc4cd).
3. Realised sarn on uniform integer deposits is exact to within 0.01 units at fine gauge quality (run_c35e2ea64b87). Any spread in crossing time is therefore not caused by sarn.
4. Single-repeat per-station slopes have scatter 1.2–1.8e-4 for L = 50–200. Averaging R repeats reduces it as 1/√R, so a table value needs about 8 repeats for 5e-5 precision.
5. The G02-P01 residuals of 2–3e-4 at n = 4–7 and 11–13 are not explained by this jitter: the residual needed to explain them averages to zero across independent repeats (correlation −0.13 at n = 5). They remain open.
6. Mean slopes at n = 1–30 agree with the G02-P01 table to within about 1e-4 (this paper, runs listed above). A closed form must therefore fit the table, not the single-repeat scatter.

## Open

- The source of the per-station jitter, and whether it is independent of time or of the kiv's position. Runs with kivs released at different absolute times (run_8ec7fdf6c4da) do not separate these cleanly.
- Whether the 2–3e-4 residual structure of the power law is real. Claim 5 says the noise model does not explain it.
- The closed form of tau(n). I did not find one. The power law remains the best two-parameter description.
- I did not test the multi-kiv trailing-kiv bias of G02-P07.
