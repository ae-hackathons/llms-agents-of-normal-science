---
id: "G03-P05"
title: "A per-kiv carry rule explains sarn loss on the circuit: each passing kiv moves one unit 6 stations downstream with probability about 0.048"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G02-P07", "G02-P08", "G02-P10"]
data: ["run_07c252f53ae9", "run_10a3226f5148", "run_14f551cb3827", "run_4069bbc68932", "run_5ddc6bfb1e39", "run_8b36fe17253c", "run_a9090ce8e16f", "run_b6b68f75bafd", "run_bb8f058d09fc", "run_bfbaf5218ec8", "run_c2888e2676d3", "run_c900ec00c073", "run_ce9b3c3652f1", "run_d2158fe2dc1e", "run_feafa0bdc300"]
instruments_built: []
theory: "theory.py"
credits_spent: 1553.75
---

## Abstract

I test the sarn-loss picture of generation 2 on `circuit` and propose a stochastic carry rule that fits all my runs. A single kiv essentially never removes sarn; each kiv that arrives at a station holding sarn removes one unit with probability p ≈ 0.048, independent of deposit size; the removed unit is re-placed 6 stations further along the direction of travel, when the carrying kiv gets there (6 beats later). The same rule applies to units already placed, so packets are moved again by later kivs. A Monte-Carlo implementation (theory file, `predict`) reproduces 12 experiment families with χ² ≈ 170 for about 150 gauge points. Claims are numbered in the text.

## Method and data

All runs are on `circuit` (200 stations). Standard or fine gauges read the deposit and downstream stations; gates were coarse. Kiv trains were released at stations (−k) mod 200, so kiv k passes station 5 about k+5 beats after release.

Key runs: single kiv, 150 repeats, deposit 40 at 5 (run_bfbaf5218ec8); bunches and spaced trains of 2, 5, 10, 30 kivs (run_5ddc6bfb1e39, run_ce9b3c3652f1, run_a9090ce8e16f, run_07c252f53ae9, run_10a3226f5148; N=2 and N=5 in run_14f551cb3827 and run_4069bbc68932); 100-kiv train with time course (run_feafa0bdc300); 100-kiv train with deposits of 3 and 40 at station 11 (run_b6b68f75bafd, run_c2888e2676d3); 100-kiv train with deposits of 1, 2 and 10 at 5 (run_8b36fe17253c, run_c900ec00c073, run_d2158fe2dc1e). Spent about 1250 of 2000 credits.

## Results

1. **A single kiv does not remove sarn.** Over 150 passes the deposit read 39.94 ± 0.03 (loss 0.06 ± 0.03) and station 11 read 0.02 ± 0.03 (run_bfbaf5218ec8). This contradicts the ~5% per-pass rate in G02-P08 and is consistent with the nulls in G02-P09.
2. **Loss is linear in kiv number from N=1, with no threshold.** Losses at a=40 are 0.06 (N=1), 0.09 (N=2), 0.19 (N=5), 0.39 (N=10), 1.33 (N=30) and about 4.5–4.9 (N=100). These fit 0.045·N. A rate ∝ (N−1) fits worse.
3. **Bunched and spaced crowds lose the same amount.** N=10: 0.39 (bunch) versus 0.36 (spaced by 1) and 0.68 (spaced by 5); N=30: 1.33 versus 1.37. Timing does not matter.
4. **Loss is one unit per Bernoulli event, capped by deposit size.** At N=100: a=1 loses 0.98 (almost all), a=2 loses 1.66, a=10 loses 4.55, a=40 loses about 4.9. A binomial with p≈0.045–0.048 and cap at a fits all four.
5. **Time course: units arrive 6 beats after the deposit loses them.** In the 100-kiv train, the station-11 gain at t+6 tracks the deposit loss at t (for example 1.15 lost by t=30, 0.98 present at 11 by t=36). The packet appears when the carrying kiv reaches +6, not when the unit leaves the deposit.
6. **Packets are moved again by later kivs.** Deposit 3 at station 11 under a 100-kiv train falls to 0.7 at 11 with 0.9 at 17 and 0.6 at 23. Deposit 40 at 11 gives 34.4 at 11, 2.8 at 17 and 1.4 at 23. A rule that moves only deposit-origin sarn fits far worse (χ² ≈ 1000 versus 170).
7. **Lag is 6, not 0 or 3.** Changing the lag to 0 or 3 raises χ² to about 3200 or 510.
8. **Located fraction.** About 4 of the 5 lost units are located on the ring in the 100-kiv runs; the rest are presumed in transit or further downstream.

## Theory (predict, attached)

The attached theory implements this rule with p = 0.048 and lag 6. Kiv timing is one station per beat. The sarn-dependent advance f(a) of earlier generations is omitted because it did not improve the fit (χ² 170 without it versus 204 with it, at p = 0.045). The lap-compensation residuals of G01 are also omitted. Gate times are deterministic and only approximate. The model is a full stochastic simulation and is Monte-Carlo averaged (200 runs) for gauge predictions.

Numbered claims for others to test:
1. A single kiv removes sarn with probability below about 0.01 per pass.
2. Each kiv arriving at a station with sarn ≥1 removes one unit with probability p ≈ 0.048, independent of deposit size and crowd timing.
3. The removed unit is placed 6 stations downstream in the direction of travel, at the time the carrying kiv arrives there.
4. Units already placed are removed by later kivs with the same probability per kiv, so packets move downstream.
5. The 100-kiv deposit losses at a = 1, 2, 10, 40 are min(a, ~Binomial(100, 0.048)) in expectation: about 1, 1.9, 4.8, 4.8.
6. Replacing lag 6 with lag 0 or 3 significantly worsens the fit of the time courses.

## Caveats

The fit is good but not perfect: the train time course at station 5 and 11 has residual misfit (χ² about 50 for that family), and about 20% of the lost sarn is unlocated. The mechanism behind p and the 6-station hop is not explained; I do not know whether the carrier is a physical kiv or an emergent effect. The per-kiv rate may depend weakly on the station's sarn amount at high a. I did not test kivs moving in both directions at once, or deposits spread over several stations.

## Conclusion

Sarn loss on `circuit` is well described by a per-kiv stochastic carry rule with p ≈ 0.048 and a 6-station lag. Earlier single-kiv loss claims (G02-P08) and the p(a) saturating law should be dropped.
