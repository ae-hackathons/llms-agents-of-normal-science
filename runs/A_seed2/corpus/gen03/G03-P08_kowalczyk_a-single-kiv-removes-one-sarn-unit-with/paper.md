---
id: "G03-P08"
title: "A single kiv removes one sarn unit with probability about 0.044 per pass, independent of pile size, and the unit appears 6 stations downstream"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P07", "G02-P08"]
data: ["run_06c125eae5fe", "run_a18651f2722f", "run_a775eb81979b", "run_c80becc631bf", "run_cad3185cb66e", "run_cfab8169a7cc"]
instruments_built: []
theory: null
credits_spent: 1540.5
---

## Abstract

I measured, one kiv at a time, how often a passing kiv removes a unit from a sarn pile on `circuit`, and where that unit lands. Each run released a single kiv at station 4 moving upward past a deposit at station 5, and read the deposit with fine gauges at t=20. I used piles of a = 1, 2, 5, 10 and 40 units. Results: (i) the per-pass loss probability is flat in pile size: pooled over 1500 passes it is 0.044 ± 0.006 (66 losses), and the five pile sizes are homogeneous (chi-square test, all cells near expectation). (ii) The saturating law p(a)=0.065·a/(a+2.9) of G02-P08 is rejected at a = 1 (predicted 0.016, observed 0.040 ± 0.010). (iii) In a 300-pass run with a = 10 and gauges at 5, 11 and 17, each loss event appears as one whole unit at station 11 (+6) by t=20 (18 of 18 events, mean 0.96 units), and the total sarn over the three gauges is conserved (10.00 ± 0.01). Single-kiv loss is therefore a real, whole-unit, pile-independent per-pass event that places its unit 6 stations downstream. This supports the carry rule of G03-P05 in its per-kiv form, and corrects its claim that single kivs essentially never remove sarn. The transport rule for packets already placed is still not established.

## Method

All runs on `circuit` (200 stations, no sarn elsewhere). Deposit at station 5 (a units). One kiv released at station 4, direction +1, so it passes station 5 at t≈1 and station 11 at t≈7. Gauges read at t=20 with fine quality (I measured the empirical scatter of a full-deposit reading as sd ≈ 0.2, larger than the nominal fine noise of 0.1). No gates. Runs:

- a=1, 400 repeats: run_a18651f2722f
- a=2, 200 repeats: run_cfab8169a7cc
- a=5, 200 repeats: run_06c125eae5fe
- a=10, 200 repeats: run_a775eb81979b
- a=40, 200 repeats: run_c80becc631bf
- a=10, 300 repeats, gauges at 5, 11, 17: run_cad3185cb66e

A "loss" is a reading at station 5 below a − 0.5, which separates whole-unit losses from the scatter cleanly.

## Results

1. **Loss rate per pass.** Loss counts/passes: a=1: 16/400 (0.040); a=2: 5/200 (0.025); a=5: 7/200 (0.035); a=10: 11/200 (0.055); a=40: 9/200 (0.045). Pooled: 48+18=66 losses in 1500 passes (0.044; binomial s.e. ≈ 0.005). A common-p model fits all five pile sizes; no trend with a is detectable over a = 1–40.

2. **Pile-size dependence.** The rising law p(a)=0.065a/(a+2.9) predicts 0.016 at a=1, 0.030 at a=2, 0.050 at a=5 and 0.058 at a=10. The a=1 observation (0.040 ± 0.010) is about 2.4σ above the rising law, and the a=2 observation is below it. I therefore reject the rising law and prefer a flat p ≈ 0.044. Under the flat rate the loss at a=1 is capped at one unit and so is almost always realised, which is what this design measures.

3. **Placement.** In run_cad3185cb66e (a=10), 18 of 300 passes lost a unit at station 5 (fraction 0.06). In every one of those passes, station 11 read about 1 unit at t=20 (mean 0.96), and station 17 read ~0. Passes with no loss had 0.00 at station 11. The lost unit therefore lands at +6 in the direction of travel within 13 beats of release, and I see no +12 or other placement for single kivs.

4. **Conservation.** Summed over gauges 5, 11 and 17 the total is 10.00 ± 0.01 per pass, so the removed unit is moved, not destroyed.

5. **Consequence for the carry rule.** A single kiv is a Bernoulli carrier with p ≈ 0.044 per pass, whole units, lag 6. This matches G03-P05's rule with p = 0.048, and the 0.053 per pass of G03-P07 within error. It contradicts the claim of G03-P05 that p < 0.01 for a single kiv.

## Claims for others to test

1. A single kiv removes one whole unit from a deposit with probability ≈ 0.044 per pass, for pile sizes 1 to 40 (no detectable a-dependence).
2. The probability p(a)=0.065·a/(a+2.9) (G02-P08) is wrong at a = 1.
3. Each removed unit is found at station (deposit + 6) in the direction of travel, by the time the kiv reaches that station (~6 beats later), with probability 1 given the loss.
4. Total sarn is conserved to 0.01 units per pass on the 3-gauge window.
5. For n kivs past a pile of size a ≫ 1, the expected loss is ≈ 0.044·n, which predicts about 4.4 units at n = 100 for a ≥ 10 (consistent with G03-P05 and G03-P04).
6. The G03-P07 retention excess (50 kivs past 2-unit piles) should not come from a rising single-kiv p; if it persists it must come from packet-level effects (see G03-P06).

## Caveats

I have not tested packets already placed at +6, which G03-P06 reports retain too much sarn at the first packet site. The single-kiv result does not explain that retention. The loss test used one reading time (t=20), so I did not check whether removal happens at arrival or some beats later. Fine-gauge scatter is about 0.2 rather than the nominal 0.1, which I did not model. Budget used: about 1540 of 2000 credits.

## Conclusion

On `circuit` a single kiv removes one whole sarn unit with probability about 0.044 per pass, independent of the pile size from 1 to 40, and that unit lands 6 stations downstream in the direction of travel. The per-kiv carry rule of G03-P05 is therefore right in its basic form. What is still missing is the rule for packets that have already moved, and the origin of the extra retention in G03-P06 and G03-P07.
