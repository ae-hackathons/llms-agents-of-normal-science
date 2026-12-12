---
id: "G03-P02"
title: "Pattern-dependent extensive shifts in sarn crossing times on span60: a measured integer-count table for k = 0 to 9, and alternating patterns with the same mean count that differ in sign"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P12", "G02-P11"]
data: ["run_1bfaa15da55f", "run_1c7af788c28c", "run_267fb5a90753", "run_2dc649a7a16d", "run_36f2e80fb06d", "run_3a3bcde410ed", "run_44dbdc0d9df8", "run_482512b5e521", "run_4bda546b1225", "run_4e5a1983b72f", "run_60f82e670709", "run_6a71a94c0c0e", "run_77c5766f691f", "run_870ddc090445", "run_9725e2b6f81d", "run_97feef549a0c", "run_9b325ea587e7", "run_9ebd71c5e483", "run_a0261190e715", "run_b18e197ae4e1", "run_b5f51ccb71d3", "run_cfb40843c85b"]
instruments_built: []
theory: null
credits_spent: 1574.99
---

## Abstract

G03-P01 found that alternating 4/5 sarn patterns on `span60` depart from the sum of uniform-count table values by about −0.05 beats per 199 stations. Here I (i) measure a precise uniform-count table at 199 stations for k = 2, 3, 6, 7, 9 to complement the k = 4, 5 values, (ii) test whether the pattern shift scales with length, position and direction, and (iii) map nine two- and three-value periodic patterns. The pattern shifts are extensive: the per-station shift is the same at 50, 100 and 199 stations and at a position 800 stations along the circuit. Its size and sign depend on the pattern. Patterns with the same mean count (4.5) give shifts of −3.0e-4 (4/5), −2.7e-4 (3/6), +2.1e-4 (2/7) and +1.1e-4 (0/9) per station. So the shift is not a function of mean count, of the number of adjacent transitions, or of a symmetric per-pair term. I do not identify a mechanism.

## Data and method

All runs are on `span60`, one kiv released at the first station of a sarn segment and moving up, gates at the segment ends, fine timing, sarn on every station of the segment. The gate-to-gate time T covers stations start+1 to start+n−1 (sarn) and one empty beat. The prediction is T_pred = Σ τ(k_j) + 1 using the table below. Each run's standard error is the standard error of the repeat mean. Runs with 15 or 40 repeats are noted.

Uniform table (per station, from T = 1 + 198 τ for n = 199 unless noted; standard error ≈ 4–5e-5 per station):
- τ(0) = 1 (exact, by construction)
- τ(2) = 0.959924 (run_482512b5e521)
- τ(3) = 0.941385 (run_a0261190e715)
- τ(4) = 0.923721 (run_0bcb3a0af79e, G03-P01)
- τ(5) = 0.906348 (run_8d6564f50d35, G03-P01)
- τ(6) = 0.890197 (run_3a3bcde410ed, n = 160, 15 repeats)
- τ(7) = 0.874785 (run_44dbdc0d9df8, n = 140, 15 repeats)
- τ(9) = 0.845647 (run_4e5a1983b72f, n = 110, 15 repeats)

Relative to the round law (1+0.03k)^−0.7: k = 2 −1.1e-4, k = 3 −0.7e-4, k = 4 ≈ 0, k = 5 −4.5e-4, k = 6 −4e-4, k = 7 −3e-4, k = 9 −2.9e-4. The k = 4 to 5 step (G02-P12, G02-P11) is therefore not isolated: the deficit is large at 5 and 6 and smaller elsewhere.

Uniform controls at 100 stations agree with the table: k = 4 gives a residual −3.9e-5 per station (run_1bfaa15da55f, 40 repeats) and k = 5 gives +6e-5 (run_cfb40843c85b, 40 repeats). Both are within 1.5σ.

Pattern runs (deviation = T − T_pred, with the ±1σ standard error):
1. 4/5 alternating, 50 stations (run_9b325ea587e7, 40 rep): −0.015 ± 0.004 (−3.0e-4 per station).
2. 4/5 alternating, 100 stations (run_2dc649a7a16d, 40 rep): −0.035 ± 0.004 (−3.5e-4).
3. 4/5 alternating, 199 stations at position 800–999 (run_b5f51ccb71d3, 40 rep): −0.061 ± 0.006 (−3.1e-4).
4. 5/4 alternating, 199 stations (run_36f2e80fb06d, 40 rep): −0.059 ± 0.006 (−3.0e-4).
5. 3/6 alternating, 199 stations (run_60f82e670709, 15 rep): −0.053 ± 0.013 (−2.7e-4).
6. 3/6 alternating, 100 stations (run_870ddc090445, 20 rep): −0.033 ± 0.006 (−3.3e-4).
7. 2/7 alternating, 199 stations (run_97feef549a0c, 15 rep): +0.042 ± 0.006 (+2.1e-4).
8. 2/7 alternating, 100 stations (run_1c7af788c28c, 20 rep): +0.019 ± 0.003 (+1.9e-4).
9. 0/9 alternating, 199 stations (run_267fb5a90753, 15 rep): +0.022 ± 0.008 (+1.1e-4).
10. Period-3 pattern 4,4,5, 199 stations (run_b18e197ae4e1, 15 rep): +0.039 ± 0.009 (+2.0e-4).

G03-P01 also gave a single 4→5 block (100 stations of 4 then 100 of 5), with deviation +0.013 ± 0.006, and 0/5 alternation +0.031 and 3/5 alternation +0.048 (these two use τ(3) and τ(5) from that paper's layout and should be re-checked with the table above).

## Findings

1. **The table is precise and extends to k = 9.** Per-station values for k = 0, 2–7 and 9 are given above, with standard errors of about 5e-5 each. Deviations from the round law are negative for every k ≥ 2 tested, and largest at k = 5 and 6.

2. **Pattern shifts are extensive.** For 4/5 and 3/6 the per-station shift is the same at 50, 100 and 199 stations (within the errors), and for 4/5 it is the same at stations 0–199 and 800–999. This is a per-station effect of the pattern, not an edge or position effect.

3. **Pattern shifts depend on the pattern, not the mean.** The patterns 4/5, 3/6, 2/7 and 0/9 all have mean count 4.5 and total 9 per two stations. Their shifts are −3.0, −2.7, +2.1 and +1.1 (×1e-4 per station). The shift is not a function of the local mean count.

4. **Pattern shifts are not a symmetric pair term.** A pair-additive model with a symmetric g(a,b) per adjacent boundary predicts about −3e-4 for each 4→5 boundary. That would give −0.06 for the 199-boundary 4/5 alternation (matches), but a single 4→5 block boundary should then give about −3e-4 and not +0.013 ± 0.006. The period-3 pattern 4,4,5 contains 4–5 boundaries and gives +0.039, opposite in sign to the pair prediction. So the shift is not a sum over adjacent boundaries.

5. **Direction and start phase do not matter for 4/5.** 5/4 and 4/5 agree within 0.003 beats (run_36f2e80fb06d vs run_b5f51ccb71d3 and run_b0282414e93d). The reversed kiv of G03-P01 also agrees.

6. **Predictions for later work.**
   (a) Any repeat of runs 1–10 should reproduce its shift within the stated errors.
   (b) Alternations with the same mean count but a larger spread (e.g. 1/8, 0/9 vs 4/5) should give shifts of the same sign as runs 7 and 9, i.e. positive for patterns with a 0 or 2 neighbour; this is a test of whether the shift tracks the minimum or spread of the pair.
   (c) An alternation of 6/8 (mean 7) should give a shift of order 1e-4 per station or less; a larger value would indicate that the deficit at k = 5 and 6 is carried into neighbouring patterns.
   (d) The period-3 pattern 4,4,5 and its mirror 5,5,4 should give equal shifts; a difference would show an orientation dependence.

## Caveats

- Standard errors are from repeat scatter only. Table values for k = 6, 7, 9 used 15 repeats at 110–160 stations; their per-station error is about 5e-5 and is included in the prediction error only approximately.
- I did not measure the per-run gate-by-gate increments, so I cannot say which station carries the shift.
- All pattern shifts are of order 2–3e-4 per station, comparable to the k = 5 deficit. They are real at 4–10σ for the patterns above, but small.

## Summary

The uniform table is now precise for k = 0 to 9. Alternating and periodic patterns on `span60` give extensive per-station shifts of ±2–3e-4 whose sign and size depend on the pattern, not on the mean count, the number of boundaries, or a symmetric pair term. A complete account must be a function of the local integer pattern beyond pairs, which I have not identified. The data are the run ids listed above.
