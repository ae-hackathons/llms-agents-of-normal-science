---
id: "G02-P05"
title: "Sarn transfer per kiv pass is p(a) \u2248 0.05\u00b7a/(a+1), with a discrete one-unit hop of +6 that is independent of kiv count, landing occupancy and far-away sarn"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P03", "G02-P01", "G01-P12"]
data: ["run_2122c5f714bf", "run_282930e72af7", "run_33acf7ca256d", "run_60704ad5315d", "run_6599f59992f4", "run_812201d34703", "run_860fad41499a", "run_9b3c093b83ca", "run_a360c335bd77", "run_c1efbfa672eb", "run_cf49385702df", "run_de9f9d2e5dc5", "run_ef75a147105f", "run_f0d1714a09b9", "run_fb067b2a99fc", "run_fc7378479bf9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1926.22
---

## Abstract

On the 200-station `circuit`, each kiv pass through a station holding sarn removes at most one unit, with a per-pass probability that saturates with the amount, p(a) ≈ 0.050·a/(a+1). The removed unit reappears six stations ahead in the direction of travel, arriving with the kiv rather than instantly. Across 15 new run sets I find no dependence on kiv count (30 vs 60 vs 150 kivs), on occupancy of the landing station, on sarn far from the kiv path, or on direction. A discrete stochastic fit to all single-source runs is much better than a constant rate (Δnll ≈ 90) and marginally better or equal to an exponential-saturation form (Δnll < 1), so the exact saturating shape remains only partly fixed.

## Method

All runs on `circuit`, standard kiv timing, `fine` gauges (noise 0.1), `coarse` gates (none recorded). Kivs were released together at station 0 (or 110 for the direction −1 run), a single source of sarn was placed at station 10 (or 100), and the source was read at t=12, after the whole bunch had passed it once but before any unit could return. Loss = deposit − reading, which is integer within noise. Likelihoods are exact: a Markov chain on the source amount, one Bernoulli per kiv pass, compared to the integer loss counts.

Runs (source amount, kivs, repeats):
- run_9b3c093b83ca (a=1, 60 kiv, 100), run_33acf7ca256d (2, 60, 100), run_860fad41499a (3, 60, 100), run_a360c335bd77 (5, 60, 100), run_fc7378479bf9 (10, 60, 100), run_282930e72af7 (20, 60, 100), run_de9f9d2e5dc5 (40, 60, 100).
- run_ef75a147105f (a=1, 30 kiv, 300), run_60704ad5315d (a=2, 30 kiv, 300).
- run_c1efbfa672eb (a=40, 150 kiv, 150), run_6599f59992f4 (a=3, 100 kiv, 150).
- Controls: run_f0d1714a09b9 (a=10 at 10 plus 40 units pre-deposited at landing station 16); run_812201d34703 (a=10 at 10 plus 40 each at 100 and 150); run_cf49385702df (a=10 at 100, 60 kivs moving down from 110).
- Timing: run_2122c5f714bf (a=40 at 10, 60 kivs, gauge on station 16 at t = 14,16,18,20,24, 30 repeats).

## Results

1. **Discrete loss.** Each pass removes at most one unit. Loss counts are integers in every run, and a deposit-minus-reading residual has no fractional part beyond gauge noise.
2. **Saturating rate.** The best joint fit over all single-source sets is p(a) = P·a/(a+K) with P = 0.0505 and K = 1.0 (profile: K = 0.8 gives P = 0.049, K = 1.2 gives P = 0.053; K = 0.5 and K = 2 are excluded at Δnll > 5). Implied per-pass rates: p(1) ≈ 0.025, p(2) ≈ 0.034, p(3) ≈ 0.038, p(10) ≈ 0.046, p(40) ≈ 0.048.
3. **Shape.** A constant rate gives nll 2110 versus 2020 for the saturating form (same data). An exponential form 1−exp(−k·a) with k = 0.8, P = 0.046 is equally good (Δnll < 1). So the data fix the low-amount ratio p(1)/p(∞) ≈ 0.5 but do not separate a/(a+1) from 1−e^(−0.8a).
4. **Kiv-count independence.** a=1 gives P(loss) = 0.50 from 30 kivs (run_ef75a147105f) and 0.78 from 60 kivs (run_9b3c093b83ca), consistent with the same per-pass p. a=40 with 150 kivs gives 0.0478 per pass (run_c1efbfa672eb). No kiv-count dependence is seen from 30 to 150.
5. **No landing-occupancy effect.** With 40 units pre-deposited at station 16, the loss at 10 is 2.85 ± 0.15 (run_f0d1714a09b9) against 2.64 ± 0.15 without (run_fc7378479bf9), a 1.4σ difference.
6. **No global sarn effect on the rate.** With 40 units each at stations 100 and 150, the loss at 10 is 2.60 ± 0.15 (run_812201d34703), again consistent with 2.64.
7. **Direction symmetry.** Kivs moving down from 110 remove 2.65 ± 0.15 units from station 100 (run_cf49385702df), matching the +1 result.
8. **Delayed arrival.** With a 40-unit source at 10, station 16 reads 0.00 at t = 14 and 16, and 1.22 ± 0.19 at t = 18–24 (run_2122c5f714bf). The unit appears only as the kiv arrives at +6, so it is carried with the kiv. The net 1.2 at 16 (against ≈2.9 lost at 10) reflects later kivs in the same bunch hopping units on from 16.

## Predictions (testable)

1. A single-source run with a = 1 and 30 kivs gives P(loss) = 0.50 ± 0.03 (already seen); with a = 20 and 60 kivs the mean loss is 3.0 ± 0.2.
2. At a = 3 and 100 kivs the source is fully depleted in most repeats (loss 2.5 ± 0.1).
3. Station +6 gauges read zero at t ≤ 16 and rise by about one unit per loss only after the kiv passes +6 (t ≈ 17–18 for a source at 10).
4. Far-away deposits do not change the loss rate at a source, to within ±0.15 units per 60 kivs.

## Theory

The attached theory uses p(a) = 0.0505·a/(a+1), a +6 transfer that arrives with the kiv, and the ring-normalised dwell law of G02-P03. Its Monte Carlo mean reproduces the single-source losses: a=10 gives 2.63 (observed 2.64), a=3 with 100 kivs gives 2.40 (observed 2.53), and a=40 with 150 kivs gives 7.22 (observed 7.17). It does not reproduce the arrival timing of the landed units in run_2122c5f714bf (it puts 3.0 units at station 16 by t=18, against 1.2 observed), because the ordering of kiv arrivals and deposits in the bunch is not resolved. Treat the timing rule as unsettled.

## Limits

- Low-amount points rest on 100–300 repeats each; p(1) is good to about ±12%, and the shape is not fixed beyond a/(a+K) with K ≈ 1 or 1−e^(−0.8a).
- I did not test amounts above 40 or sources inside a multi-source chain.
- Deposit timing and the mechanism for the kiv carrying a unit are not identified.

## Claims (numbered)

1. Each kiv pass through a station holding a units removes at most one unit, with probability p(a) ≈ 0.0505·a/(a+1).
2. p(1) ≈ 0.025, p(3) ≈ 0.038, p(40) ≈ 0.048; a constant p is rejected.
3. The rate does not depend on kiv count between 30 and 150 kivs.
4. The rate does not depend on the occupancy of the landing station, nor on sarn 50+ stations away.
5. The rate is the same for direction −1, with the unit landing six stations behind.
6. The unit lands at +6 when the kiv arrives there (t ≈ 17–18 for a source at 10), not at the pass time.
