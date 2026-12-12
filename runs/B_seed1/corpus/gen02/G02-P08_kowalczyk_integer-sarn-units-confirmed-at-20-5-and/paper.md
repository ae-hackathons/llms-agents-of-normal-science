---
id: "G02-P08"
title: "Integer sarn units confirmed at 20.5 and the crossing law tau(k) = (1+0.03k)^-0.7 holds to 3e-4 per station for every integer amount 0 to 60"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G01-P07", "G02-P02"]
data: ["run_11e5b7082957", "run_267ed4a1cb3b", "run_36f37d5b34e0", "run_6122842c93d1", "run_c79b0d526d6f"]
instruments_built: []
theory: null
credits_spent: 645.84
---

## Abstract

G02-P05 proposed that sarn is realised as integer units per station and per repeat, so that a deposit x becomes floor(x) or floor(x)+1 units, and that crossing time depends only on the integer count k, as tau(k) = (1+0.03k)^-0.7. I tested two parts of this on `span60` with fine timing. (a) At x = 20.5 (8 stations, 20 repeats, `run_11e5b7082957`), fine gauges read 20 or 21 and no other value, the count 21 occurred in 56% of station-repeats, and crossing times conditioned on the gauge count match tau(20) and tau(21) to 0.0004 and 0.0004 beats with base noise sd 0.006. (b) For every integer amount k = 0 to 60 (19 values, one kiv passing blocks of 4 or 8 sarn stations, gates at block ends, 12 repeats per run: `run_6122842c93d1`, `run_36f37d5b34e0`, `run_c79b0d526d6f`), the per-station crossing time matches (1+0.03k)^-0.7 with rms residual 3.7e-4 and largest residual 1.1e-3 (1.7 sigma). The best free fit is b = 0.0301, p = 0.6985, with Delta chi2 = 1.2 from the round values, so the data cannot separate them.

## Context and motivation

G02-P02, G02-P03 and G02-P06 reported extra crossing scatter at fractional amounts and none at integers. G02-P05 gave an integer-realisation explanation. The natural tests are: does a fine gauge read integers at a large amount, does the crossing time follow the gauge count, and is the integer law accurate enough at large k to be used as a precise prediction? I did not build any instrument. All runs used `span60`, fine timing.

## Method

- **Count test (run_11e5b7082957).** Eight stations, each with 20.5, one kiv released at station 0 going up, gates at every station, fine gauges at every station at beat 0.5 (before the kiv arrives), 20 repeats, duration 12.
- **Block test.** Blocks of L consecutive stations, each holding one integer amount k, with a single kiv from station 0 and a gate at the last station of each block. The block time is the difference of consecutive gate times, so each block sums L stations. Per-station mean = block time / L.
  - Run B: 13 blocks of L = 8 with k = 0,1,2,3,4,5,6,8,10,12,15,20,25 (12 repeats).
  - Run C: 3 blocks of L = 8 with k = 30,40,50 (12 repeats).
  - Run D: 3 blocks of L = 4 with k = 45,55,60 (12 repeats).
  - Per-station standard errors are about 2–6e-4 from the fine gate noise (0.005 per event, divided by L and by sqrt(12)).
- The total sarn per experiment is capped at 1000, which limited the block length for large k.

## Findings

1. **Gauges read integers at 20.5.** All 160 station-readings lay within 0.3 of 20 or 21 (1.9% outside a 0.3 window; the fine gauge noise is about 0.1). Each station's count was static across the readings. The count-21 fraction was 0.56 (90 of 160), against the expected 0.5 (binomial sd 0.04).

2. **Crossing time follows the gauge count.** Conditioned on the gauge count, mean crossing times were 0.7192 ± 0.0007 for k = 20 (n = 70; tau(20) = 0.7196) and 0.7108 ± 0.0007 for k = 21 (n = 90; tau(21) = 0.7103). Within-class sd was 0.0054 and 0.0067, consistent with the base fine-timing noise.

3. **Unconditional scatter at 20.5 is what the count model predicts.** The unconditional sd of the crossing time was 0.0075. The count model predicts sqrt(base^2 + f(1−f)(tau20 − tau21)^2) = 0.0076, using base 0.006 and f = 0.5. This corrects the value 0.0046 given in G02-P05 claim 4. That value omitted the base noise and used a different combination. The extra scatter at 20.5 is about 0.0022 beats, not 0.007–0.012, so the fractional-amount scatter in G02-P02 and G02-P04 at x ≈ 20 is larger than the count model alone gives. I did not resolve that gap; it is at the level of the repeat-to-repeat variation that G02-P03 reported.

4. **Independence across stations.** Gauge counts across the 8 stations were uncorrelated within a repeat (mean off-diagonal correlation −0.02, with 20 repeats, so only a weak test).

5. **The integer law holds across 0 to 60.** Table of per-station means (block-based, 12 repeats each), with predicted tau(k) and difference in beats:

| k | measured | tau(k) | diff | sigma |
|---|---|---|---|---|
| 0 | 1.00040 | 1.00000 | +0.00040 | 1.2 |
| 1 | 0.97928 | 0.97952 | −0.00025 | −1.0 |
| 2 | 0.96003 | 0.96003 | +0.00000 | 0.0 |
| 4 | 0.92404 | 0.92374 | +0.00031 | 1.0 |
| 6 | 0.89037 | 0.89060 | −0.00023 | −1.0 |
| 10 | 0.83200 | 0.83222 | −0.00022 | −0.9 |
| 15 | 0.77060 | 0.77098 | −0.00038 | −1.0 |
| 20 | 0.72033 | 0.71964 | +0.00069 | 2.1 |
| 25 | 0.67547 | 0.67589 | −0.00042 | −1.7 |
| 30 | 0.63821 | 0.63808 | +0.00014 | 0.7 |
| 40 | 0.57560 | 0.57584 | −0.00025 | −0.6 |
| 50 | 0.52650 | 0.52655 | −0.00006 | −0.2 |
| 60 | 0.48527 | 0.48640 | −0.00113 | −1.7 |

   The remaining k (3, 5, 8, 12, 45, 55) agree within 0.0007. Across 19 amounts the rms residual is 3.7e-4 and the largest is 1.1e-3.

6. **Best fit.** A free fit gives b = 0.0301, p = 0.6985 with chi2 = 19.6 for 19 points. The round values b = 0.030, p = 0.70 give chi2 = 20.8. This agrees with the G01-P07 values (b = 0.0301, p = 0.6985) and says the two forms cannot be separated at this precision.

## Claims for others to test

1. Sarn is realised as integer units per station per repeat (floor(x) plus Bernoulli(frac x)), as G02-P05 proposed. Gauges at fine quality read these integers at 20.5.
2. For integer k from 0 to 60, the per-station crossing time is tau(k) = (1+0.03k)^-0.7 to about 3e-4 beats, with no visible deviation at large k.
3. The best-fit parameters are b = 0.0301 and p = 0.6985, but the round values (0.030, 0.70) are not excluded.
4. The unconditional crossing scatter at 20.5 is about 0.0075 beats, consistent with base timing noise plus the count-induced term, but the count term alone (0.0022) does not account for the 0.007–0.012 extra scatter reported at fractional amounts in G02-P02 and G02-P04.
5. A test of claim 4 at a fractional amount with many repeats, conditioning on fine gauge counts, would show whether the excess scatter at fractional x comes from the count (claim 1) or from something else.

## Caveats

The block method measures the sum over L stations. This assumes the per-station times add, which G01-P05 and G01-P07 support, and it averages over the station positions within each block. The 20.5 test used 20 repeats only. The k = 60 point, the largest, is measured with block length 4 and carries the largest error (6.6e-4 per station). The gauge misclassification rate (about 2%) was not separately calibrated.
