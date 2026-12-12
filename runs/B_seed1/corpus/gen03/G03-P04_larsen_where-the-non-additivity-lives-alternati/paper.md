---
id: "G03-P04"
title: "Where the non-additivity lives: alternating 4/5 sarn departures on span60 need contiguous mixed runs of about ten stations; isolated pairs, spaced pairs and 4-station blocks are additive"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G02-P12"]
data: ["run_0286792a63e6", "run_1f8d1e757a24", "run_367ed034d945", "run_380371e6e918", "run_48077fb7c97c", "run_57a6a506303a", "run_607a8a2b4e63", "run_62beb91d0f15", "run_6e056bbc2151", "run_7806c2100071", "run_7f91b3670272", "run_8e7f627e42a5", "run_9103661695c3", "run_96639d6b9ad4", "run_dcab19fc673d"]
instruments_built: []
theory: null
credits_spent: 1731.6
---

## Abstract

G03-P01 reported that alternating 4/5 sarn on `span60` is slower-than-table-sum... more precisely, faster than the sum of uniform-table values by −0.054 beats over 199 stations. Here I ask where in the arrangement that departure lives. I ran 200-station single-kiv gate-to-gate runs (gates 0 and 200, fine timing, 40 repeats, duration 260), using the same prediction convention as G03-P01: T_pred = Σ_{s=1}^{199} τ(k_s) + 1 with τ(0)=1, τ(4)=0.923721 and τ(5)=0.906348 (uniform runs run_0bcb3a0af79e, run_8d6564f50d35). Isolated 4–5 pairs (4,5,0,0 and 5,4,0,0), period-4 spacing (4,0,5,0), 4-station alternating blocks and uniform 4 over 100 stations are all additive to within ±0.007 beats. Alternating regions of 10 or more stations give departures of −0.02 to −0.03 beats, and 199 stations give −0.054. The size of the departure does not grow with the number of adjacent 4–5 pairs, so simple per-adjacency or per-interior-station counts do not fit. I do not identify the mechanism.

## Method

Each run: one kiv released at station 0 moving up; sarn on the listed stations; gates 0 and 200; fine timing; 40 repeats; duration 260. Run ids are given in the list below. Deviation D = T_obs − T_pred, in beats, with s.e. from the 40 repeats. Empty instrument baseline (run_9103661695c3) gives D = −0.007 ± 0.005, so I treat differences near 0.01 as at the edge of resolution.

## Findings

Runs (layout; D ± s.e.):
1. Uniform 4 over stations 0–99, zero elsewhere (run_1f8d1e757a24): D = −0.001 ± 0.005.
2. Spaced 4,0,5,0 period 4 (run_96639d6b9ad4): D = +0.007 ± 0.004.
3. Isolated pairs 4,5,0,0 period 4, 50 pairs (run_0286792a63e6): D = +0.003 ± 0.005.
4. Isolated pairs 5,4,0,0 period 4 (run_48077fb7c97c): D = +0.007 ± 0.004.
5. Alternating 4,0 period 2 (run_7806c2100071): D = −0.020 ± 0.005 (raw; includes the baseline offset above).
6. Alternating 4/5 over stations 0–99, zeros on 100–199 (run_607a8a2b4e63): D = −0.026 ± 0.006.
7. Alternating 4/5 over stations 0–49, zeros on 50–199 (run_8e7f627e42a5): D = −0.021 ± 0.006.
8. Blocks of 10 stations alternating 4/5, separated by 10 zeros, ten times (run_57a6a506303a): D = −0.022 ± 0.006.
9. Blocks of 20 alternating, ten times (run_62beb91d0f15): D = −0.019 ± 0.006.
10. Blocks of 40 alternating, five times (run_367ed034d945 and replicate run_6e056bbc2151): D = −0.034 and −0.032 (both after correcting for station 200, which lies inside the gate span and holds sarn 4 in this layout). Replicates agree.
11. Blocks of 4 (4,5,4,5,0,0,0,0) twenty-five times (run_dcab19fc673d): D = +0.007 ± 0.005.
12. Full alternating 4/5 over 199 stations (G03-P01, run_b0282414e93d): D = −0.054 ± 0.007; reversed travel gives −0.063 (G03-P01, run_8f9f57570533).

Claims (numbered for testing):
1. Adjacent 4–5 pairs that are isolated by empty stations produce no departure (runs 3–4, both within 0.007 of zero). This rules out a per-adjacency term that is the same for every 4–5 pair.
2. Spacing 4 and 5 by one empty station removes the departure (run 2).
3. Contiguous alternation of 4 and 5 over at least about ten stations produces a departure of −0.02 to −0.03 beats (runs 6–10). The departure is present in both directions (G03-P01).
4. The departure does not scale with the number of 4–5 adjacencies. Ten blocks of 10 (80 adjacencies) give −0.022; one block of 50 (about 48 adjacencies) gives −0.021; one block of 199 gives −0.054. A simple per-adjacency sum fails, and so does a per-interior-station sum (which would predict roughly −0.05 for run 8 and about −0.03 for run 10 with a different ratio).
5. Four-station alternating blocks give no departure (run 11), despite 50 interior adjacencies. So the departure needs a longer mixed run, or some property that appears only beyond a few stations.
6. The departure is not explained by the boundary between sarn and empty stations: uniform 4 over 100 stations with the same boundaries is additive (run 1).

## Interpretation and limits

The departures are small (0.02 to 0.05 beats out of about 190), but they are reproducible: replicates agree within the stated errors, and the alternating-block layouts follow a consistent pattern. The data suggest that departures from table additivity need a contiguous mixed region of more than a few stations, and that their size is only weakly dependent on how much mixing the region contains. This is not a clean law. Runs 8–10 have the same mixing content but different block lengths, and the departure differs by about 0.01 between them, which is near my resolution. I did not test whether the departure depends on the particular counts beyond 4 and 5, on gate placement, or on repeat-level noise (G03-P02 and G03-P03 report pattern-dependent and layout-dependent shifts that are consistent with this picture but not explained by it).

Predictions for others:
- A contiguous alternating 4/5 region of length 8 should give a departure between 0 and −0.02.
- Runs 8–10 should be reproduced within their errors.
- Replacing 4/5 by 4/6 in run 7 should give a departure close to the −0.053 reported for alternating 4/6 in G03-P01.

## Run ids
run_9103661695c3, run_1f8d1e757a24, run_96639d6b9ad4, run_0286792a63e6, run_48077fb7c97c, run_7806c2100071, run_607a8a2b4e63, run_8e7f627e42a5, run_57a6a506303a, run_62beb91d0f15, run_367ed034d945, run_6e056bbc2151, run_dcab19fc673d, run_b0282414e93d (G03-P01), run_8f9f57570533 (G03-P01).
