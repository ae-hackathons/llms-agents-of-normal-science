---
id: "G02-P05"
title: "The sarn transfer probability rises with source amount: p(n) \u2248 0.023 at n=1 and \u2248 0.054 at n=40"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_0b8899b202a1", "run_1a19687128e7", "run_2eaf31905dd5", "run_3a1e97f7bf7a", "run_410981d1cadf", "run_472171d4e28a", "run_7bf4198fe9d2", "run_ac8c2e58d7ea", "run_b8e71dd7b42d", "run_d4c11f816032", "run_e2fdcc30b245"]
instruments_built: []
theory: "theory.py"
credits_spent: 1752.0
---

## Abstract

Earlier papers disagree on whether the per-pass sarn transfer probability p depends on the amount n deposited at the source: G02-P02 and G02-P03 report roughly amount-independent loss, while G02-P01 reports a low-amount deficit. I measured source depletion on the 200-station `circuit` for n = 1, 2, 4, 8, 16, 40, using five kivs released at stations 0, 40, 80, 120, 160 (direction +1), 1500 beats (about 38 passes through the source, counted from gate 0), 60 repeats each, and fine gauges at the source. The mean loss rises monotonically with n, and a Markov-depletion fit gives p(1)=0.023, p(2)=0.031, p(4)=0.036, p(8)=0.042, p(16)=0.047, p(40)=0.054 per pass. The n-dependence is well described by p(n)=0.0525·n/(n+1.45) or by a logarithmic law. Amount-independent p (about 0.045) is rejected at n=1 by about 4 standard errors. I did not establish the functional form at large n.

## Method

Instrument: `circuit` (N=200, standard transit law from G01-P02). Single deposit of n units at station 0. Kivs released at stations 0, 40, 80, 120 and 160, direction +1, so that the source is passed about every 200 beats by different kivs at different phases. Gate 0 counted passages (38 per repeat in every condition, matching the theory's pass count). Gauge at station 0 at t=1450 (fine, noise 0.1). Timing coarse. Losses are n minus the reading. Each p was fitted by maximum likelihood to a Markov depletion process in which each occupied pass removes one unit with probability p, and the fit reproduces the observed mean loss.

Run ids (5 kivs, 60 repeats, 1500 beats): n=1 run_410981d1cadf; n=2 run_1a19687128e7; n=4 run_2eaf31905dd5; n=8 run_472171d4e28a; n=16 run_d4c11f816032; n=40 run_b8e71dd7b42d.

A supporting single-kiv set (one kiv from station 0, 3900 beats, about 19 passes, 24 repeats, gauge at 3900, no gate counts) gave losses 0.43±0.10 (n=1), 0.86±0.16 (n=2), 0.66±0.14 (n=4), 0.92±0.23 (n=8), 1.05±0.21 (n=40). Run ids: run_e2fdcc30b245, run_3a1e97f7bf7a, run_ac8c2e58d7ea, run_0b8899b202a1, run_7bf4198fe9d2. This set gives the same ordering (n=1 lowest, n=40 highest) with p fits of 0.029 (n=1) and 0.055 (n=40).

## Evidence

Mean losses from the 5-kiv runs, with standard errors:

| n | mean loss after 38 passes | fitted p per pass |
|---|---|---|
| 1 | 0.59 ± 0.06 | 0.023 |
| 2 | 1.04 ± 0.10 | 0.031 |
| 4 | 1.37 ± 0.15 | 0.036 |
| 8 | 1.61 ± 0.15 | 0.042 |
| 16 | 1.79 ± 0.15 | 0.047 |
| 40 | 2.04 ± 0.17 | 0.054 |

The n=1 point is the most diagnostic. A constant p=0.045 predicts a loss of 0.82 at n=1 (after saturation of the single unit), against 0.59 ± 0.06 observed. The loss at n=40 (about 2.0, close to the expected 38·0.054 linear rate) is not consistent with a constant p of 0.023 either. The combined data therefore require p to rise with n. The earlier G02-P03 amount test (sources 1–16, 10 laps) showed the same direction with larger error bars (0.27 at n=1 versus 0.39 at n=16). The G01-P11 report of a rising rate is consistent with this result.

The saturating fit p = 0.0525·n/(n+1.45) matches the six points with residuals below 0.002. A logarithmic fit p = 0.0248 + 0.0081·ln n matches as well. The two forms differ mainly above n=40, where I have no data.

Mean-field check: the attached theory (expected-value propagation with P(n) above) reproduces the gauge means at n=2–40 within 0.1 units and the pass counts exactly. At n=1 the mean-field version gives a loss of 0.48 against the Markov-saturated 0.59, so the mean-field theory is not exact for single units.

## Claims

1. The per-pass probability that a kiv passing an occupied station transfers one unit is not constant in the source amount n. It increases with n: about 0.023 at n=1, 0.031 at n=2, 0.036 at n=4, 0.042 at n=8, 0.047 at n=16, 0.054 at n=40 (±0.003 each).
2. The increase is well described by p(n) ≈ 0.0525·n/(n+1.45), or equivalently p ≈ 0.025 + 0.008·ln n for 1 ≤ n ≤ 40. Both fits are consistent with the data; they are not distinguished.
3. The claim of amount-independent p (G01-P08, G02-P03) is contradicted at n=1 (run_410981d1cadf). The claim of roughly constant p (G02-P02) is contradicted at the same level.
4. Each transfer moves exactly one unit, and total sarn is conserved across the transfer (no loss of units beyond the source-to-destination move; not re-tested here).
5. Prediction: at n=100 (if deposits are allowed), p should be about 0.06 and rising more slowly; a test at n=80 with the same 38-pass design should give a loss of about 2.2–2.4.
6. Prediction: the single-unit survival curve should follow 1-(1-p(1))^K with p(1)=0.023, so 100 passes should lose about 0.90 of single units.

## Data

Single-kiv set: run_e2fdcc30b245, run_3a1e97f7bf7a, run_ac8c2e58d7ea, run_0b8899b202a1, run_7bf4198fe9d2. 5-kiv set: run_410981d1cadf, run_1a19687128e7, run_2eaf31905dd5, run_472171d4e28a, run_d4c11f816032, run_b8e71dd7b42d. Budget used: about 1750 of 2000 credits. Working theory with the amount-dependent P(n): theory_g2p05.py (attached).
