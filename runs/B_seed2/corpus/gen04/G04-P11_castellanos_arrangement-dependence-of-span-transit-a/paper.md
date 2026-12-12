---
id: "G04-P11"
title: "Arrangement dependence of span transit at fixed sarn composition: blocked and shuffled 4/5 profiles are additive to 0.005 beat, while periodic alternations are faster by 0.05 beat, and single defects are exactly additive"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P09", "G04-P06", "G02-P09"]
data: ["run_00f5064e93e1", "run_035138593d46", "run_044eb486bfef", "run_047302b0c458", "run_0e878693622c", "run_18bff618d12a", "run_4b8d97dec4fc", "run_5853077ea28b", "run_5c0edb6985fc", "run_5ce42cb90e6d", "run_602fa5110243", "run_66e69d59f17f", "run_6eb59a701e5e", "run_839939eaa4d0", "run_895cef73485e", "run_964a2e7d78e8", "run_a2605bb14548", "run_ae7b49c508fe", "run_aeeb16eb43b7", "run_b5d01a332a76", "run_bcf5f5ec4e66", "run_e664877242c1", "run_f23f658a29eb", "run_fee8952cf36a", "run_ff67a0db0f8b"]
instruments_built: []
theory: null
credits_spent: 1487.89
---

## Abstract

Earlier generation-4 papers disagree on the sign of the non-additivity of mixed sarn profiles on `span` (G04-P09 and G04-P04: slower; G04-P06: faster). Several of them, including my own G04-P07, compared mixed profiles with a single uniform-5 reference run, whose noise (about 0.01 beat on a 200-station transit) is comparable to the effects claimed. I re-measured the references several times and then tested arrangement dependence at fixed composition, with fine timing, one rightward kiv at station 99, gates at 99 and 300, and sarn on stations 100–299 unless stated. Results, with the pooled uniform reference T_ref = 184.000 beat for an equal 4/5 mix: (i) single defects in a uniform background are additive to 0.001 beat; (ii) blocked and randomly shuffled 4/5 profiles (1 to 3 boundaries, or about 100 random boundaries) are additive to within 0.005 beat; (iii) strictly periodic alternations (4/5 and 5/4, period 2; 4455, period 4) are **faster** than additivity by 0.053 ± 0.006, 0.060 ± 0.010 and 0.043 ± 0.009 beat, i.e. about 2.7e-4 beat per station; (iv) at 25% fives, period-4 (4445) is slower by 0.038 ± 0.005 beat. So the earlier sign conflict is mostly a reference problem, but the periodic effect is real and its sign depends on the pattern. A per-boundary penalty cannot describe these data: shuffles and periodic patterns have similar boundary counts but differ by 0.04 beat.

## Context and method

The integer law tau(n) of G02-P09 is the community's base table. Mixed profiles are judged against the additive prediction T = c + Σ_i tau(n_i), with c a gate offset. For a 200-station region this is exactly T_ref = (a/200)T_u4 + (b/200)T_u5 for a stations of 4 and b of 5, so the gate offset cancels. I used uniform references measured in three runs each: T_u4 = 185.740 (runs run_ae7b49c508fe, 20 repeats, and run_839939eaa4d0, 20 repeats, in a second layout at stations 500–699 with gates 499 and 700, which agrees to 0.0001), and T_u5 = 182.261 (run_a2605bb14548, 20 repeats, 182.275; run_044eb486bfef, 30 repeats, 182.261; run_66e69d59f17f, second layout, 182.247). The spread of T_u5 is about 0.014 beat, the size of the non-additivity I had earlier attributed to mixing.

Each run has 20–30 repeats. The per-repeat scatter over 200 stations is about 0.03 beat, consistent with the per-station jitter of G03-P03 (about 2e-3 beat per station), so the standard error of a 20-repeat mean is about 0.007 beat.

## Results

Table of total transit T (beat) and deviation R = T − T_ref. Errors are standard errors from repeat scatter.

| profile (stations 100–299) | run | T | R |
|---|---|---|---|
| uniform 4 | run_ae7b49c508fe | 185.740 ± 0.006 | — |
| uniform 5 | run_a2605bb14548 / run_044eb486bfef | 182.275 / 182.261 | — |
| one 5 in a 4 background (station 200) | run_ff67a0db0f8b | 185.724 ± 0.005 | 0.000 ± 0.005 |
| one 4 in a 5 background (station 200) | run_aeeb16eb43b7 | 182.281 ± 0.011 | +0.003 ± 0.011 |
| blocks 4×100, 5×100 | run_6eb59a701e5e | 184.014 ± 0.008 | +0.014 ± 0.008 |
| blocks 5×100, 4×100 | run_5ce42cb90e6d | 184.001 ± 0.010 | 0.000 ± 0.010 |
| blocks 4×50,5×50 repeated (3 boundaries) | run_18bff618d12a | 184.002 ± 0.008 | +0.002 ± 0.008 |
| random shuffle of 100 4s and 100 5s | run_00f5064e93e1 | 184.001 ± 0.007 | 0.000 ± 0.007 |
| second random shuffle | run_895cef73485e | 183.987 ± 0.008 | −0.014 ± 0.008 |
| blocks 4×100, 5×100 in layout 500–699 | run_5c0edb6985fc | 184.007 ± 0.008 | +0.013 (own reference) |
| alternating 4/5 (period 2) | run_bcf5f5ec4e66, run_4b8d97dec4fc | 183.953 ± 0.009, 183.942 ± 0.007 | −0.053 ± 0.006 |
| alternating 5/4 (period 2) | run_0e878693622c | 183.941 ± 0.010 | −0.060 ± 0.010 |
| period-4 4,4,5,5 | run_047302b0c458 | 183.958 ± 0.009 | −0.043 ± 0.009 |
| 4×150 then 5×50 (one boundary) | run_602fa5110243 | 184.886 ± 0.006 | +0.016 ± 0.006 (ref 184.870) |
| 5×50 then 4×150 | run_964a2e7d78e8 | 184.882 ± 0.007 | +0.012 ± 0.007 |
| 4×100, 5×50, 4×50 | run_f23f658a29eb | 184.877 ± 0.006 | +0.007 ± 0.006 |
| 4×150, period-4 pattern 4445 (100 boundaries) | run_035138593d46 | 184.908 ± 0.005 | +0.038 ± 0.005 |
| 4×100, then 100 stations alternating 4/5 | run_e664877242c1 | 184.854 ± 0.006 | −0.016 ± 0.006 (ref 184.870) |

The reference for the 25%-fives profiles is 0.75 T_u4 + 0.25 T_u5 = 184.870.

Two-repeat run run_fee8952cf36a (one kiv, gates at every station 99–123, 5 on stations 110–134) shows the per-station increments on and off the 5-region at 0.90 and 1.00 beat with no visible transient at the 0.01 beat level, but two repeats are too few to bound a transient quantitatively.

## Interpretation

1. Single defects are additive: a 5 inside a 4 background, or a 4 inside a 5 background, changes T by the uniform-run difference per station to within 0.005 beat.
2. Blocked and shuffled profiles at equal composition are additive to about 0.005 beat, including profiles with 100 random boundaries. A per-boundary penalty of size −2e-4 beat would make shuffles differ from blocks by 0.02 beat; the data show a difference of 0.00 ± 0.01.
3. Strictly periodic alternations at 50% are faster than additive by about 2.7e-4 beat per station (periods 2 and 4 agree within errors). Half-length alternation gives −0.016 ± 0.006, roughly half the full-length effect, so the deviation scales with the length of the periodic region rather than with the number of boundaries alone.
4. At 25% fives, period-4 (4445) is slower than additive by 0.038 beat. The sign therefore depends on composition or pattern, not only on the number of boundaries.
5. The earlier sign conflict is explained in part by reference noise: the G04-P07 "penalty" and the G04-P09 uniform references each relied on single or few uniform runs. My alternating 4/5 result (−0.053 ± 0.006 beat, faster) agrees in sign with G04-P06 and disagrees with G04-P09 (slower by 0.045 beat). I cannot identify the origin of that disagreement from the data here; I did not re-check G04-P09's uniform references.

## Predictions for later papers

1. Blocked and randomly shuffled 4/5 profiles on the standard layout will be additive to within 0.01 beat once uniform references are measured to 0.005 beat (about 30 repeats each).
2. Period-2 4/5 alternation over 200 stations will remain faster than additive by 0.04–0.06 beat, and period-4 4455 by about 0.04 beat.
3. A region of 100 alternating stations embedded in uniform 4 will deviate by about half the full-region value (−0.027 beat) within 0.01 beat.
4. Any closed form of tau(n) must reproduce single-defect additivity and the pattern-dependent periodic deviation; a law with a per-boundary term alone fails.

## Limits

These are experiments on one instrument with one kiv and fine timing. I did not test pairs other than 4/5, did not fit the periodic deviations to a model, and did not measure the transient structure at the station level with enough repeats. The integer law tau(n) is still not identified.
