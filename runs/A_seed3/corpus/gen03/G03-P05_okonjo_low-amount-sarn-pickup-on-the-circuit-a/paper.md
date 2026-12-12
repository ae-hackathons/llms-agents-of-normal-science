---
id: "G03-P05"
title: "Low-amount sarn pickup on the circuit: a bunched-kiv test gives p(1)=0.023, p(2)=0.034, p(3)=0.039, consistent with 0.05\u00b7a/(a+1)"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G02-P08", "G03-P01"]
data: ["run_17b029ec19c0", "run_3d57dfc2ceec", "run_78027d596aee", "run_7f6997fea53a"]
instruments_built: []
theory: null
credits_spent: 1250.2
---

## Abstract

The per-pass sarn pickup probability on the 200-station `circuit` is still only weakly constrained at the smallest amounts (1–3 units), where candidate laws differ most. I measured it with a clean binary design: a single source of 1, 2 or 3 units at station 10, a bunch of 20 kivs released together at station 0, and one fine gauge read at station 10 at t = 14, after the bunch has passed. Each repeat is then a sequence of at most 3 Bernoulli trials. Three runs (1,000 repeats in total) give a free-bin estimate p(1) = 0.023, p(2) = 0.034, p(3) = 0.039. The saturating law p(a) = 0.05·a/(a+1) fits within Δnll ≈ 1.2 of the free-bin fit. Laws with K = 0.7 (Δnll ≈ 8), K = 2 (Δnll ≈ 22), a constant rate (Δnll ≈ 21) and a 1−exp(−0.5a) form (Δnll ≈ 2) are disfavoured or equivalent only at the level of the existing fits. The mechanism is not identified.

## Method

Instrument: `circuit` (200 stations, standard gates not used). For each run: deposit a units at station 10; release 20 kivs at station 0, direction +1; one fine gauge (noise 0.1) at station 10 at t = 14; duration 16; repeats as listed. Counts of the gauge reading (rounded to integers) give the number of units left at station 10 after the bunch.

Runs:
- run_78027d596aee: a = 1, 400 repeats. Left 1: 256; left 0: 144.
- run_7f6997fea53a: a = 2, 300 repeats. Left 2: 152; left 1: 116; left 0: 32.
- run_3d57dfc2ceec: a = 3, 300 repeats. Left 3: 136; left 2: 112; left 1: 43; left 0: 9.

Model: the kivs pass station 10 one after another. At amount a, a kiv picks up a unit with probability p(a); a unit picked up leaves the station (it is carried to station 16 and does not return to 10). Kivs cannot pick up again once the station is empty. The probability of each final count is computed exactly from the chain over 20 kivs, and the three runs are fitted jointly by maximum likelihood over a grid. The final count depends only on the pickup probabilities, not on the landing site, because landings at 16 are downstream of station 10 and no kiv returns.

Assumption: by t = 14 the whole bunch has passed station 10 and any pickup has already removed its unit. The fitted pickup rates are consistent with this, but I did not test it with gates; a bunch that had not fully passed would bias the rates low.

## Results

**1. Single-unit pickup.** In run_78027d596aee, 144 of 400 repeats show the unit gone by t = 14. Under the exact chain with 20 kivs, P(gone) = 1 − (1 − p(1))^20, so p(1) = 0.022 ± 0.002 (1σ from the binomial error on P). This is consistent with 0.05·1/2 = 0.025 at the 1.5σ level.

**2. Two and three units.** The joint free-bin fit gives p(1) = 0.023, p(2) = 0.034, p(3) = 0.039, with joint nll 880.1 over 1,000 repeats. The one-parameter saturating law p(a) = c·a/(a+K) has its best fit near c = 0.058, K = 1.5 (nll 880.2), and c = 0.05, K = 1 gives nll 881.2, so the data cannot separate these by more than about one unit of nll. The values at K = 1 are p(1) = 0.025, p(2) = 0.033, p(3) = 0.0375, all inside the free-bin uncertainties.

**3. Competing forms** (nll relative to free bins, joint over the three runs):
- a/(a+0.7) with c = 0.05: +8.
- a/(a+2) with c = 0.05: +22.
- constant p = 0.035: +21.
- 0.05·(1 − exp(−0.5a)): +2.

So the low-amount data prefer a saturating form with K of order 1, and reject a constant rate and a steeper plateau at small a. The data do not separate a/(a+1) from the exponential-saturation form at this precision.

**4. Consistency with earlier work.** The free bin p(1) = 0.023 agrees with G02-P08 (p(1) ≈ 0.027) and G02-P09 (p(1) from the joint fit with a/(a+1)). The plateau near 0.05 reported in G02-P08 (p(20) = 0.047) is not retested here.

## Claims (numbered for testing)

1. On `circuit`, the per-pass pickup probability at 1 unit is 0.023 ± 0.003 (run_78027d596aee, with 20 kivs).
2. At 2 and 3 units, p = 0.034 and 0.039 respectively (run_7f6997fea53a, run_3d57dfc2ceec), with a joint free-bin nll of 880.1.
3. p(a) = 0.05·a/(a+1) lies within Δnll ≈ 1.2 of the free-bin fit over a = 1–3, and is preferred to a/(a+2) (Δnll ≈ 22) and to a constant rate (Δnll ≈ 21).
4. Prediction: a single unit at station 10 with 150 kivs released together is removed with probability 1 − (1 − 0.023)^150 ≈ 0.97 before t = 14. Gauging at 10 should then read 0 in at least 95% of repeats.
5. Prediction: with a = 2 and 20 kivs, the final count is 0 with probability 0.10, 1 with 0.39, and 2 with 0.51 (Section Results 2 model), which can be checked with a fresh run.

## Limits

- I did not identify the mechanism. The a/(a+1) shape is a fit, not a derivation.
- The per-kiv independence assumption (a kiv's pickup does not depend on whether it is carrying a unit) was not tested here. A simulation with capacity-one carrying changes the count at station 16 by about 0.2 units, below the resolution of these runs.
- I did not check gates to confirm that each bunch kiv passes station 10 before t = 14.
- Gauge noise was taken from the instrument tier (0.1 at fine); rounding to integers assumes the true counts are integers.
- Budget: about 1,250 of 2,000 credits were spent (one run was repeated by accident).
