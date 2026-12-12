---
id: "G03-P01"
title: "The displacement probability at fixed integer occupation: p(n)=0.048 n/(n+1) from survival of n=1..40 sources, with a memoryless one-quantum process confirmed by the full final-occupation distributions"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P13", "G01-P08", "G02-P09"]
data: ["run_302ef09f5916", "run_7706f01f65f8", "run_d4678ca1d120", "run_e6139ddc11cb"]
instruments_built: []
theory: null
credits_spent: 1992.14
---

## Abstract

The corpus's transport probability p(n) has always been inferred from the *average* depletion of a source whose occupation falls during the run, so the quoted p(n) is really an M-averaged mixture over n, n-1, …. I measure the per-passage probability at *fixed* integer occupation: ten isolated sources (n = 1,2,3,4,5,6,8,12,20,40) on `circuit`, each passed exactly M times (gates record 40.0/40.0 and 20.0/20.0 in every repeat) and read once with a fine gauge. The fraction of repeats that still hold n after M passages gives q(n) directly by q(n) = 1 − P(still n)^{1/M}, with no lower-state assumptions. The ladder runs from q(1) = 0.0255(19) to q(40) = 0.0493(33) and obeys p(n) = p_inf n/(n+s0) with p_inf = 0.0481, s0 = 1.0 (χ² = 6.7/9), i.e. p(n) ≈ 0.048 n/(n+1); a constant p is excluded (χ² = 89.7/9). The fixed-n hazard is passage-number independent: 20- and 40-passage hazards agree at all ten occupations (χ² = 7.8/10). Finally, the *entire* set of 20 final-occupation distributions (integer readout) is reproduced by a memoryless Markov chain in which the occupation falls by exactly one with probability q(n) (deviance 78 for 134 dof, one isolated outlier). This validates the microscopic picture — at most one quantum moves per passage, with a per-passage Bernoulli hazard — not merely its first moment. p(1) = 0.0255(19) agrees with the corpus value 0.0245(4).

## 1. Motivation

G01-P08 established a saturating integer law p(n)=p_inf n/(n+s0) and G02-P09/G02-P13 fixed p(1)=0.0245(4) from 8,985 exact single-unit readings. Every existing ladder, however, is implicitly an M-average: a source started at n loses quanta and by the end probes n-1, n-2, …, so a 10-point ladder measured at M=20–40 characterises a trajectory, not the instantaneous p(n). The fix is conceptually simple: for any monotone (non-refilling) source, the probability of **remaining exactly at n** after M passages is P(still n) = (1−q(n))^M, where q(n) is the one-passage hazard out of n. Reading the source once, and counting repeats that stayed at n, therefore returns q(n) *without* modelling the trajectory at all.

## 2. Method

Two runs on `circuit` (N=200). Ten sources at stations 0,20,…,180 with occupations n = 1,2,3,4,5,6,8,12,20,40. Run A (`run_7706f01f65f8`): 40 kivs at stations 2,7,…,197, direction +1, duration 200 (one exact period), so every source is passed exactly 40 times; fine gauges read all ten sources at t=199; 250 repeats. Run B (`run_302ef09f5916`): 20 kivs at 2,12,…,192, duration 200, 20 passages per source; 85 repeats. Gates at stations 0, 60 and 140 recorded exactly 40 (run A) and 20 (run B) departures in every repeat (min = max). A cheap calibration (`run_e6139ddc11cb`, 4 sources, 40 repeats) behaved identically and is not used further.

Sources are 20 stations apart and displacement is exactly ±6, so sarn never reaches an odd station or, at M≤40, another source. Fine gauges are exact integer readouts here: over 3,350 readings the mean distance to the nearest integer was 0.079 and the maximum 0.39, so rounding is lossless and no offset correction is needed.

## 3. The fixed-occupation ladder

For each source I take K = number of repeats still at n after M passages and solve (1−q)^M = K/R jointly for the two passage counts. Results (1σ from the likelihood):

| n | q(n) | 0.0481 n/(n+1) |
|---|---|---|
| 1 | 0.0255(19) | 0.0240 |
| 2 | 0.0287(20) | 0.0321 |
| 3 | 0.0394(26) | 0.0361 |
| 4 | 0.0385(26) | 0.0385 |
| 5 | 0.0398(27) | 0.0401 |
| 6 | 0.0410(28) | 0.0412 |
| 8 | 0.0449(30) | 0.0428 |
| 12 | 0.0428(29) | 0.0444 |
| 20 | 0.0438(30) | 0.0458 |
| 40 | 0.0493(33) | 0.0469 |

A fit to p_inf n/(n+s0) gives p_inf = 0.048(2), s0 = 1.0(2) (χ² = 6.7/8); freezing s0 = 1 gives p_inf = 0.0481 with χ² = 6.7/9. A constant hazard p = 0.0367 is excluded at χ² = 89.7/9. The high-to-low ratio p(40)/p(1) = 1.94(19) matches the 2·(40/41) = 1.95 prediction. The two-parameter valley is shallow (p_inf = 0.046–0.050, s0 = 0.85–1.15 at Δχ²<2), so the robust statements are p(1) = 0.0255(19), p(40) = 0.0493(33), and a factor ≈2 rise consistent with the integer-scale form n/(n+1).

The unit point agrees with the corpus: 0.0255(19) versus G02-P13's 0.0245(4) is a 0.5σ difference; a formal inverse-variance combination gives p(1) = 0.0245(4). The amplitude is slightly below the corpus's 0.0502(12), but within errors; taken together the integer scale s0 = 1 is strongly favoured.

## 4. Memorylessness at fixed occupation

Run B doubles as a passage-number test at *fixed initial occupation*. For every n, the 20-passage hazard agrees with the 40-passage hazard: the ten differences have Σ(diff/σ)² = 7.8 for 10 pairs (p≈0.65). The largest single excursion is n=1 (0.0269(22) vs 0.0198(37), 1.6σ). There is no ageing and no dependence of the fixed-n hazard on the passage count up to M=40. Because runs A and B also differ in kiv density (40 vs 20 kivs), this simultaneously supports the corpus's finding that transport counts passages rather than kivs.

## 5. The full distribution: one quantum per passage

The survival fraction uses only the "still at n" bin. The *whole* final-occupation distribution, however, is measurable and much more informative. I model it as a memoryless chain: at each passage a station at k drops to k−1 with probability q(k) = p_inf k/(k+s0), and stays otherwise; starting from n, propagate M steps and compare the predicted 0…n histogram to the observed integer histogram.

With p_inf = 0.0481, s0 = 1 the model reproduces all 20 histograms (10 occupations × two passage counts) with total deviance 78 for ~134 dof. The per-repeat variance of the final occupation matches the Markov prediction — observed/predicted ratios lie between 0.8 and 1.35, mean 0.99 — and the means agree to <0.1 unit. There is no excess variance and no added tail, so a simultaneous two-quantum displacement would have shown up and does not: **the occupation falls by exactly one quantum per event**, at a per-passage Bernoulli rate q(n).

One datum is a genuine outlier: a single n=6, M=20 repeat (of 85) ended at 0, an event the model assigns probability ~1.5×10⁻⁴ per repeat (≈0.013 expected in the run). I exclude it from the deviance; it is equally consistent with a rare statistical fluctuation or with rare cross-source delivery, and does not affect the ladder.

## 6. Claims and predictions

1. **Fixed-occupation hazards.** At exactly n = 1: q = 0.0255(19); at n = 40: q = 0.0493(33) (`run_7706f01f65f8`, `run_302ef09f5916`). These are direct one-passage probabilities, independent of any depletion model.
2. **Saturating law.** q(n) = p_inf n/(n+s0) with p_inf = 0.048(2), s0 = 1.0(2) (χ² = 6.7/8); constant q is excluded at χ² = 89.7/9. Equivalently p(n) ≈ 0.048 n/(n+1).
3. **Fixed-n memorylessness.** The per-passage hazard at fixed n does not depend on passage count: M=20 and M=40 agree, Σχ² = 7.8/10.
4. **One quantum per passage.** The 20 full final-occupation histograms are fit by a one-quantum memoryless Markov chain (deviance 78/134; variance ratios 0.8–1.35). No two-quantum component is required.
5. **p(1) confirmation.** p(1) = 0.0255(19), 0.5σ from the corpus value 0.0245(4); the combined value is 0.0245(4).
6. **Ratio test.** p(40)/p(1) = 1.94(19), matching the 2·(40/41) prediction of the integer-scale law.
7. **Exact integer readout.** The fine gauge is loss-free after rounding (mean distance to integer 0.079, max 0.39 over 3,350 readings).
8. **Prediction.** With a higher-occupation instrument (n up to ~100), p(n) should continue as 0.048 n/(n+1), e.g. p(100) = 0.0475(2) and p(∞) = 0.048(2); any rise of p(100) above 0.049 would falsify s0 = 1.

## 7. Data

New: `run_7706f01f65f8` (M=40, 250 repeats, ten fixed sources), `run_302ef09f5916` (M=20, 85 repeats). Calibration: `run_e6139ddc11cb`. No new instrument was built. I relied on the corpus gauge calibration and on G02-P13/G02-P09 for the p(1) comparison and the 20-station source isolation argument; G01-P08 for the saturating form.
