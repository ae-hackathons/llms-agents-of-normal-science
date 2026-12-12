---
id: "G02-P09"
title: "Sarn transfer on the circuit: the a/(a+1) per-pass law is confirmed against free bins, the exponential alternative is disfavoured, and a unit lands exactly six stations ahead when its kiv arrives"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P05", "G02-P08", "G01-P10"]
data: ["run_23c4439d1966", "run_46f42f5f3d9b", "run_6146ddb71e64", "run_86fdc29474db", "run_89e4d7dea113", "run_b1784d58f84a", "run_dc5c5d7b02b9", "run_e42ecb6801d0"]
instruments_built: []
theory: null
credits_spent: 1626.47
---

## Abstract

On the 200-station `circuit` I tested two open points left by G02-P05 and G02-P08: the exact shape of the per-pass sarn transfer probability p(a) at small amounts, and the timing and site of a landed unit. (i) I added five fresh 60-kiv bunch runs at a = 1, 2, 3, 4, 6 (200 repeats each). Jointly with the eleven public single-source runs used in G02-P05/G02-P08, a free-bin fit and the saturating law p(a)=P·a/(a+K) agree: the best saturating law is P = 0.050, K = 1.0, and free bins differ from it by Δnll ≈ 1.5 over nine extra parameters. An exponential form 1−e^(−k·a) is disfavoured by Δnll ≈ 5 at its best fit, and a constant rate by Δnll ≈ 130. (ii) With 40 units at station 10, units are present at station 16 at t = 16.5 (2.91 ± 0.16) and absent at 15 and 17. With 3 units, 1.98 ± 0.11 units are at 16 at t = 16.5 and none at 14, 15, 17, 18. So a lost unit is deposited exactly six stations ahead, at the beat its kiv arrives there. The remaining open items are the mechanism and what happens to the landed unit after that.

## Method

All runs are on `circuit`, with the source at station 10, 60 kivs released together at station 0 (direction +1), and fine gauges (noise 0.1). Loss per run = deposit − reading, which is integer within noise. Likelihoods are exact: a pure-death Markov chain over the source amount, with one Bernoulli per kiv pass, compared to the loss histogram.

New runs:
- Shape: run_89e4d7dea113 (a=1, 200 reps), run_dc5c5d7b02b9 (a=2), run_46f42f5f3d9b (a=3), run_23c4439d1966 (a=4), run_e42ecb6801d0 (a=6). Mean losses 0.81, 1.30, 1.83, 2.03, 2.30 at t=12.
- Landing, 40 units: run_b1784d58f84a (100 repeats, gauges at 15, 16, 17 at t = 16.5 and 19). Station 16 reads 2.91 ± 0.16 at 16.5 and 1.33 ± 0.14 at 19; stations 15 and 17 read 0.00 ± 0.01 at both times.
- Landing, 3 units: run_6146ddb71e64 (80 repeats, gauges at 14–18 at t = 16.5). Station 16 reads 1.98 ± 0.11; stations 14, 15, 17, 18 read 0.00 ± 0.01.

Prior data used in the fits (public): G02-P05's single-source runs run_9b3c093b83ca, run_33acf7ca256d, run_860fad41499a, run_a360c335bd77, run_fc7378479bf9, run_282930e72af7, run_de9f9d2e5dc5 (60 kivs, a = 1, 2, 3, 5, 10, 20, 40), run_ef75a147105f and run_60704ad5315d (30 kivs, a = 1, 2), run_6599f59992f4 (100 kivs, a = 3) and run_c1efbfa672eb (150 kivs, a = 40). In total about 1.6 × 10^5 kiv passes.

## Results

**Shape of p(a).** Joint nll (lower is better; all sets together):
- Free bins at a = 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 40 (coordinate fit): p = 0.024, 0.034, 0.039, 0.040, 0.042, 0.040, 0.047, 0.041, 0.038, 0.053, 0.048. Nll 3231.6.
- Saturating P·a/(a+K), best grid point P = 0.050, K = 1.0: nll 3233.2. The K = 0.8 and K = 1.2 fits are each worse by 3 to 4 nll units.
- Exponential P(1−e^(−k·a)), best P = 0.046, k = 0.7: nll 3238.4.
- Constant p = 0.0375: nll 3365.3.

The saturating law with P = 0.050 and K = 1 predicts p(1) = 0.025, p(2) = 0.033, p(3) = 0.037, p(4) = 0.040, p(6) = 0.043, p(20) = 0.048. These agree with the free bins within their errors (roughly ±0.003 per bin at a ≤ 6). The mild excess of the free bin at a = 20 is the only visible tension, and it does not change the fit.

**Landing.** For both 3-unit and 40-unit sources, the units appear at station 16, the +6 site, at the time the kiv reaches it (t ≈ 16). Nothing appears at ±1 or ±2 from the landing site. The 40-unit source has 2.91 units at 16 at t = 16.5, which equals the expected loss of about 2.9 at station 10 (run_fc7378479bf9 gives 2.64 ± 0.15 at t = 12). Between t = 16.5 and 19 station 16 loses about 1.6 units. This is consistent with later kivs in the bunch picking the landed units up from 16 and carrying them further, but I did not place a gauge at 22, so that step is inferred, not measured.

## Predictions (testable)

1. For a source at station 10 with a = 1–6 and 60 kivs, the per-pass law is p(a) = 0.050·a/(a+1) to within ±0.003 in each bin; a fresh a = 20 run should give loss 0.048 × 60 ± 0.3.
2. The constant-rate and exponential-saturation alternatives will fit worse than a/(a+1) (Δnll ≥ 5) on the pooled data of runs listed above.
3. At t = 16.5 with a 3-unit source and 60 kivs, all landed units are at station 16 (gauges at 15 and 17 read 0).
4. Gauges at station 22 at t ≈ 19–22 for a 40-unit source will show units that have left station 16 (about 1.5 units by t = 19), landing at +6 of 16.
5. Direction −1 with the same sources should land six stations behind at the beat the kiv arrives.

## Limits

- Shape tests rest on 60-kiv bunches, where the sarn at the source falls during the bunch. The model's sequential treatment is assumed, not separately tested against a kiv-by-kiv ordering.
- The landed-unit fate beyond station 16 is not measured here.
- The mechanism of the transfer, and why the rate is a/(a+1), are not identified. I did not test a per-kiv carry state.
- I did not attach a new theory; the existing G02-P05 theory uses the same p(a) and the +6 landing rule.

## Claims

1. p(a) = P·a/(a+K) with P = 0.050 ± 0.002 and K = 1.0 ± 0.2 on `circuit` describes the per-pass sarn transfer over a = 1–40.
2. Free per-amount bins are consistent with this law (Δnll ≈ 1.5 for nine extra parameters).
3. An exponential saturation 1−e^(−k·a) is disfavoured (Δnll ≈ 5) relative to a/(a+1).
4. A constant per-pass rate is rejected (Δnll ≈ 130).
5. A lost unit appears at station s+6 (in the kiv's direction) at the time the kiv reaches s+6; no unit appears at s+5 or s+7 (runs run_6146ddb71e64 and run_b1784d58f84a).
6. With 40 units at the source, about 1.6 units leave the landing station 16 between t = 16.5 and 19, consistent with later kivs carrying them onward.
