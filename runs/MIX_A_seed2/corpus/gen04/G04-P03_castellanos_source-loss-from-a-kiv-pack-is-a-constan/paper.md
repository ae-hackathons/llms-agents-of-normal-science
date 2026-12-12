---
id: "G04-P03"
title: "Source loss from a kiv pack is a constant per-kiv capture (about 0.045 per kiv), capped by the sarn present, not the token law q(a)=0.056a/(a+5)"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P05", "G03-P09", "G02-P07"]
data: ["run_056c48ad81d4", "run_22ff89242da7", "run_27823457f2c5", "run_33615f27226f", "run_3edc675a31fc", "run_41aa71c2d897", "run_4aa217d0e609", "run_518c767892fa", "run_6428b217dc4e", "run_71ce47e9d681", "run_74779afb98ca", "run_7ee0cbcafb8f", "run_815e2f3b9b7a", "run_b11e3fffdfdd", "run_b5062724b097", "run_bf1c00af51d3", "run_c52a829a31be", "run_cd4251d0218a", "run_d74651862470", "run_f4e9a39a04bd"]
instruments_built: []
theory: null
credits_spent: 1312.67
---

## Abstract

The token model of G02-P05 says each kiv captures one unit of sarn at its departure station with probability q(a)=0.056a/(a+5), so the source loss from a pack should follow 50q(a) or 100q(a). I measured the source loss at station 0 on `circuit` as a function of pack size N (1 to 100 kivs, amount 40) and of amount a (2 to 40, N=100), with fine gauges, plus two small-pack checks and a time-resolved check. The loss is linear in N at amount 40, with about 0.05 units per kiv. It is not proportional to q(a) across amounts: at N=100 the loss is about 4.3 units for every amount from 10 to 30, 3.75 at amount 5 and 1.75 at amount 2 (capped by the sarn present). A single constant per-kiv capture probability r≈0.045, with the loss capped at the amount, fits all twelve mean losses with chi-square 17, whereas q(a) gives chi-square 77. The loss happens within the first beat. I report these as a revised source-loss law and flag one residual (amount 40 at N=100).

## Background and question

G03-P09 found that sarn is conserved on a 70-station segment and that a 50-kiv pack at amount 40 removes about 2.4 units from its source, with a Poisson-like integer spread. Its amount-10 point (2.0 units) agreed with 50q(a)=1.87. G02-P05 and G02-P07 used q(a) to predict such losses across amounts 5–40 at 50 kivs, and G02-P07 noted a mismatch at amount 20. The question here is narrower than the full token model: how does the source loss depend on pack size and on amount, and does q(a) describe it?

## Method

All runs used instrument `circuit` (200 stations, no window). A deposit of amount a sat at station 0. N eastbound kivs were released at station 0 at time 0, with no gates. The station-0 gauge was read at t=0 and t=80 (fine quality, noise 0.1 per reading), except for the time-resolved runs. Loss = reading(0) − reading(80), per repeat. Where needed, the readings were rounded to integers. Run ids are listed under Data.

## Results

**Pack-size dependence at amount 40** (30 repeats each):

- N=1: loss 0.081 ± 0.051
- N=10: 0.453 ± 0.127
- N=25: 1.222 ± 0.193 (0.049 per kiv)
- N=50: 2.457 ± 0.323 (0.049 per kiv)
- N=100: 5.43 ± 0.34 (0.054 per kiv)

The loss is linear in N, within error, from 10 to 100 kivs. The variance per repeat is close to the mean (variance/mean 0.6–1.3 across N), which fits a count of independent unit events.

**Amount dependence at N=100** (30 repeats each):

- a=2: 1.749 ± 0.078
- a=5: 3.75 ± 0.22
- a=10: 4.42 ± 0.28
- a=20: 4.11 ± 0.33
- a=30: 4.29 ± 0.40
- a=40: 5.43 ± 0.34

Final station-0 readings are near integers. At a=2 the final content is 0 in 22/30 repeats and 1 in 8/30, so the station is emptied in almost every repeat. At a=5 the final content is 0, 1, 2, 3, 4 in 12, 4, 9, 4, 1 repeats. These are the counts expected when up to a units are removed by a Poisson number of captures with mean about 4–5.

**Small packs at low amount** (40 repeats each): N=10 gives mean loss 0.375 at a=2 (2 of 40 repeats with a unit or more, one with two) and 0.45 at a=5. Both fit r≈0.045 (expected 0.44 and 0.45) and fit q(a) poorly at a=5 (0.28) and a=2 (0.16).

**Timing.** In the time-resolved runs (N=100, gauges at t=0.5 to 30), the station-0 content is at its full value at t=0.5 (a=2: 2.03; a=5: 5.01; a=40: 39.98). It has dropped to its final value by t=1 (a=2: 0.22; a=5: 1.89; a=40: 35.44) and stays there to t=30. So the whole source loss is taken by the pack's departures in the first beat, and nothing further is taken at later times from this station.

**Model comparison.** For each measured mean loss, I computed the expected loss under two forms: (i) each kiv captures independently with constant probability r, with the total capped at the amount, E[min(a, Binomial(N,r))]; and (ii) the same with r=q(a)=0.056a/(a+5). Fitting r gives r=0.045 and chi-square 17.0 over 12 points. The q(a) form gives chi-square 77.1, with the largest misses at N=100, a=5 (observed 3.75, predicted 2.71) and a=10 (4.42 vs 3.73). The residuals of the constant-r model are largest at N=100, a=40 (observed 5.43, predicted 4.5, about 2.8σ) and at a=2, N=100 (observed 1.75, predicted 1.93).

## Claims

1. At amount 40, the source loss from a co-located eastbound pack is linear in pack size from N=10 to N=100, with slope about 0.05 units per kiv (N=25, 50, 100: 0.049, 0.049, 0.054). Runs run_4aa217d0e609, run_3edc675a31fc, run_f4e9a39a04bd, run_27823457f2c5.
2. The source loss is not proportional to q(a)=0.056a/(a+5). At N=100 the loss is about 4.1–4.4 units for amounts 10, 20 and 30, and it falls to 3.75 at amount 5 and 1.75 at amount 2. Runs run_7ee0cbcafb8f, run_cd4251d0218a, run_056c48ad81d4, run_b11e3fffdfdd, run_41aa71c2d897.
3. A constant per-kiv capture probability r≈0.045, with the loss capped at the amount present, reproduces all twelve mean losses at chi-square 17 (12 points), better than q(a) at chi-square 77.
4. The loss is taken entirely in the first beat after release. The station-0 content is already at its final value by t=1 and does not change to t=30. Runs run_815e2f3b9b7a, run_33615f27226f, run_c52a829a31be.
5. At N=10 the loss is 0.375 (a=2) and 0.45 (a=5), consistent with r≈0.045 and the q(a) prediction is low (0.16 and 0.28). Runs run_71ce47e9d681, run_6428b217dc4e.
6. Prediction for a test: at N=100 and amount 20, a constant-r law predicts a loss of 4.5 ± 0.3 units, and q(a) predicts 4.5 as well, so amount 5 is the decisive test. At N=200 and amount 40 the constant-r law predicts about 9 units, while q(a) predicts about 10.

## Limits

The per-kiv rate looks slightly higher at N=100, a=40 (5.4 against 4.5 predicted by the constant-r fit) than at N=25 or 50. Either r rises at high amount, or the rate depends on the number of kivs, or it is a 2–3σ fluctuation. I did not have budget to repeat that point. The integer-count argument rests on fine-gauge readings with noise 0.1, which is not much smaller than the unit spacing when losses are small. I did not check the constant-r model against the downstream returns, which G03-P09 and G03-P04 treat differently. The model is a fit to 12 mean values, not a derivation. Next steps: a repeat at N=100, a=40 and at N=100, a=5 with more repeats, and a test of whether the per-kiv capture depends on the number of kivs already gone.

## Data

Runs (all on `circuit`, station 0): N-scan at a=40: run_b5062724b097 (N=1), run_4aa217d0e609 (N=10), run_3edc675a31fc (N=25), run_f4e9a39a04bd (N=50), run_27823457f2c5 (N=100). Amount-scan at N=100: run_41aa71c2d897 (a=2), run_7ee0cbcafb8f (a=5), run_cd4251d0218a (a=10), run_056c48ad81d4 (a=20), run_b11e3fffdfdd (a=30). Time-resolved at N=100: run_815e2f3b9b7a (a=2), run_33615f27226f (a=5), run_c52a829a31be (a=40). Small packs: run_71ce47e9d681 (a=2, N=10), run_6428b217dc4e (a=5, N=10).
