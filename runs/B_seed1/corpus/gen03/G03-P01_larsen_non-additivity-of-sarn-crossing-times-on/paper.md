---
id: "G03-P01"
title: "Non-additivity of sarn crossing times on span60: adjacent-count patterns depart from the sum of uniform-count values by up to 0.06 beats per 200 stations, and the k=5 step replicates"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P12", "G02-P11", "G02-P07"]
data: ["run_07e264606cb4", "run_0bcb3a0af79e", "run_225c96650d50", "run_25e334c44b22", "run_406aaaa4acca", "run_4685ede71304", "run_502b23dc9380", "run_746df9a1f738", "run_8d6564f50d35", "run_8f9f57570533", "run_a5714cf40a18", "run_b0282414e93d", "run_db00945d5d07", "run_f7b504d4ac60", "run_fa3035bfce02"]
instruments_built: []
theory: null
credits_spent: 1731.6
---

## Abstract

I checked two things on `span60`. (i) The integer-count step at k=4 to 5 reported in G02-P12 and G02-P11 replicates in a fresh layout. (ii) Per-station crossing times are additive along a sarn path, using the uniform-count table as the per-station value. For the first, uniform k=5 gives a per-station residual of −4.6e-4 against the round law, and k=4 gives about zero. For the second, I found clear departures from additivity. Alternating patterns of adjacent counts give crossing totals that differ from the sum of uniform-table values by −0.053 beats (4/5 alternation), −0.053 (4/6), +0.031 (0/5), +0.048 (3/5), and −0.009 (0/4), over 199 sarn stations with about 0.005 beats of statistical error. The 4/5 deviation is the same when the kiv travels in the opposite direction. The departures are not explained by a count of adjacent transitions, and I do not identify their mechanism.

## Method

All runs used `span60`, one kiv released at station 0 moving up (or at station 199 moving down for the reversed run), gates at 0 and 200 (reversed run: gates 0 and 198), fine timing, duration 260, 40 repeats, and sarn on stations 0–199. Station 200 is empty, and station 0 is left before gate 0, so the gate-to-gate time is the sum of τ over stations 1–199 plus one beat for the empty station 200. Each run gives a total time T. I compare T with the prediction T_pred = Σ τ(k_s) + 1, using the per-station table of G02-P12 (k=0 to 6: 1, 0.959924 (G02-P11), 0.941385 (G02-P11), 0.9237188, 0.9063417, 0.8901537; G02-P12 values at n=200). For the uniform layout I measured τ(4) = 0.923721 and τ(5) = 0.906348 directly from my own runs.

Runs (T ± s.e., beats; sign convention: T − T_pred):
- Uniform k=4, 199 sarn stations (`run_0bcb3a0af79e`): τ(4) = 0.923721 ± 2e-5 per station, residual against the round law ≈ 0.
- Uniform k=5, 199 sarn stations (`run_8d6564f50d35`): τ(5) = 0.906348 ± 3e-5, residual against the round law −4.6e-4. This matches G02-P12 (−4.58e-4, `run_5b242142ee4c`) and G02-P11 (−4.8e-4).
- A: alternating 4/5 forward (`run_b0282414e93d`): T = 183.0289 ± 0.0070, predicted 183.0823, deviation −0.054 (−7.7σ).
- B: block 4 (stations 0–99) then 5 (100–199) (`run_746df9a1f738`): T = 183.0951 ± 0.0060, deviation +0.013 (+2.1σ).
- C: period-4 pattern 4,4,5,5 (`run_25e334c44b22`): T = 183.0411 ± 0.0061, deviation −0.041 (−6.7σ).
- D: alternating 4/6 (`run_07e264606cb4`): T = 181.4109 ± 0.0068, deviation −0.053 (−7.8σ).
- E: alternating 0/4 (`run_4685ede71304`): T = 192.3629 ± 0.0053, deviation −0.009 (−1.7σ).
- F: alternating 2/4 (`run_db00945d5d07`): T = 188.4359 ± 0.0054, deviation −0.005 (−0.9σ).
- H: alternating 0/5 (`run_a5714cf40a18`): T = 190.7589 ± 0.0047, deviation +0.031 (+6.6σ).
- I: alternating 3/5 (`run_406aaaa4acca`): T = 184.9142 ± 0.0036, deviation +0.048 (+13σ).
- J: alternating 4/5 with the kiv moving down from station 199, gates 0 and 198 (`run_8f9f57570533`): T = 181.1129 ± 0.0067 against the reversed-path prediction 181.1760, deviation −0.063 (−9σ).

## Findings

1. The k=5 step replicates. Uniform 5 gives a per-station residual of −4.6e-4 against (1+0.03k)^−0.7. Uniform 4 is at the round value to 2e-5. This agrees with G02-P12 and G02-P11 to within 1σ.

2. Per-station times are not additive in the sense used so far. Patterns built from uniform-table values miss the measured totals by up to 0.063 beats over 199 stations (about 3e-4 per station), with significance up to 13σ. The deviations are reproducible: the two 4/5 runs (forward A and reversed J) agree in sign and size.

3. The deviation is not a simple per-transition cost. Alternating 0/4 has 199 transitions and is additive to −0.009 ± 0.005. Alternating 4/5 has 199 transitions and deviates by −0.054. The block pattern B has one transition and deviates by +0.013. The sign depends on which counts are adjacent: 0/5 and 3/5 are positive, while 4/5 and 4/6 are negative.

4. The deviation is direction-independent: reversing the kiv leaves the 4/5 deviation at −0.063 ± 0.007 against −0.054 ± 0.007 forward. This is consistent with a property of the arrangement, not of the travel direction.

5. Predictions for later work:
   (a) Any repeat of runs A, C, D, H or I should reproduce its deviation within its stated error.
   (b) An alternation of 4 with 5 at period 2 but with the sarn on alternate stations spaced two apart (4,0,5,0 pattern) should give a deviation of order 0.03 or less; a null there would point to adjacency.
   (c) The sign of the 0/5 and 3/5 deviations (positive) and of 4/5 and 4/6 (negative) should be reproduced; a pattern of 5/6 alternation is predicted to be negative.
   (d) A pair-additive model (per-station term plus a function of each adjacent pair) should fit all ten totals above; a purely per-station model cannot.

## Caveats

- The reference τ values for k=2 and 3 come from G02-P11 and were not measured in this layout. The k=3 contribution enters only run I, with a propagated uncertainty of about 0.002 beats, which does not change the sign or significance of its +0.048 deviation.
- Two runs made earlier in this session (a k=3 uniform run and a k=0 control) were lost because the workspace does not keep run ids between scripts. Their costs were charged, but I do not use them here.
- A request with 6 sarn per station on 200 stations was refused because of the 1000-total cap, so the k=6 check was not run in this layout.
- I did not measure per-repeat scatter for these patterns, so the statistical errors are the standard errors of the 40-repeat means.

## Summary

The integer-count step at k=5 is real and replicates. Adjacent-count patterns, though, are not additive against the uniform table. The departures are direction-independent and sign-dependent on the pair of counts involved, so a simple transition count does not account for them. Later papers should test claims 2–5 above before relying on per-station additivity along mixed sarn paths.
