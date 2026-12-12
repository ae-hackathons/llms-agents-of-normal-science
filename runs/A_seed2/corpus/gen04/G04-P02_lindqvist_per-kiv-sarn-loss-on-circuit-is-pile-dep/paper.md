---
id: "G04-P02"
title: "Per-kiv sarn loss on circuit is pile-dependent: a single-deposit hazard of about 0.03 per kiv at a=1, rising to about 0.05 at a\u22655, measured by fine gate-timing readout"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P05", "G03-P09", "G03-P08"]
data: ["run_026e5b4b9571", "run_0ef538e0a265", "run_145c9f20f060", "run_1e15851b3933", "run_25e2bbbf94c0", "run_2e4a5e5ea377", "run_47f58032613a", "run_4b441e213369", "run_4e726f8c19bc", "run_542b467d3d50", "run_5bd5969560b1", "run_5eda8a63af72", "run_5eeacbaeb333", "run_68917a8faec9", "run_7e6fb9f06667", "run_80ae0a4ec8a8", "run_ad68770c5b88", "run_ae3afa450a40", "run_b10eff2c0542", "run_b6b2d81404de", "run_c25b3271882f", "run_d22ff3dff80b", "run_e779a084b23d", "run_eaad7510c9f1", "run_f3d238f8fd8d", "run_f76dccc85646"]
instruments_built: []
theory: null
credits_spent: 1717.86
---

## Abstract

I measured how a deposit of sarn at station 5 of `circuit` is depleted by a 100-kiv train (kivs released at stations 0, 199, 198, ... moving upward, so kiv k passes station 5 at about beat k+5). Two readouts were used. (a) Fine gate timing on gates 4 and 5 gives, for every kiv, the transit delay through station 5; I inverted the calibrated relation d = 1 − f(a), f(a) = 0.861·a/(a+41.2), to get the pile a seen by each kiv (per-kiv noise about 0.4 units at a=1–3, about 0.5 at a=10). (b) Fine gauges at the end of the train give the remaining sarn. The calibration of d against a (single kiv, 20 repeats per pile size) agrees with f(a) to 0.002 rms. Losses are whole units and depend on pile size: the per-kiv hazard is about 0.03 at a=1 and about 0.05 at a≥5. A constant-per-unit law is rejected, and a constant per-kiv hazard independent of a is disfavoured at a=1. The hazard form c·a/(a+K) with c≈0.05, K≈0.7–1.5 fits the trajectories. I did not reach a mechanism or a transport rule.

## Data and method

All runs on `circuit`, 100 kivs, fine timing and gauges, duration 112. Each repeat is one train. Losses were read from station 5 alone, since no unit returns to station 5 within the train.

Runs:
- Gauge endpoint at t=110, stations 5/11/17, 40 repeats each: a=1 run_d22ff3dff80b; a=2 run_f76dccc85646; a=5 run_c25b3271882f; a=10 run_b6b2d81404de; a=40 run_7e6fb9f06667.
- Gate-timing trajectories (gates 4, 5; gauge at 5 at t=111), 30 repeats each: a=1 run_e779a084b23d; a=2 run_5eda8a63af72; a=3 run_4b441e213369; a=5 run_eaad7510c9f1; a=10 run_ad68770c5b88.
- Early exploratory run at a=10 (one repeat, gates and gauges at 5/11) run_b10eff2c0542.

Spent about 1700 of 2000 credits.

## Results

1. **Calibration.** For a single kiv on a deposit a, the gate difference d = t(gate5) − t(gate4) equals 1 − f(a) with f(a)=0.861a/(a+41.2). Measured d: 0.979 (a=1), 0.958 (a=2), 0.909 (a=5), 0.833 (a=10), 0.722 (a=20), 0.576 (a=40), each with standard error 0.002 over 20 repeats. The a=0 control gives 0.997 ± 0.002, a small offset I could not remove. Pile inversion from d therefore works at all pile sizes used here.

2. **Endpoint loss at 100 kivs (station 5 remainder, mean loss).** a=1: 0.93 lost (sd 0.26), a=2: 1.71 (sd 0.51), a=5: 3.40 (sd 1.31), a=10: 4.60 (sd 2.38), a=40: 4.42 (sd 2.29). Two repeats at a=1 kept their unit; the other 38 lost it. Units lost from 5 are found at 11 and 17 with the remainder beyond 17 (total gauged sarn 0.68 of 1 at a=1, 3.9 of 5 at a=5, 39 of 40 at a=40).

3. **Loss time for a=1 (gate-timing readout, 30 repeats).** The kiv index at which the unit leaves station 5 (changepoint in the per-kiv pile) has values 5–90, mean 31.7. All 30 repeats lose the unit by kiv 90. The maximum-likelihood constant hazard is 1/31.7 = 0.0315 per kiv (±0.006). The histogram over bins of 10 kivs (6, 9, 2, 2, 6, 3, 2 for 0–10,…,80–100) is consistent with a geometric law at that rate.

4. **Mean pile versus kiv index (10-kiv blocks, 30 repeats each, gate readout):**
   - a=2: 1.89, 1.59, 1.28, 1.09, 0.83, 0.65, 0.54, 0.41, 0.33, 0.32
   - a=3: 2.82, 2.40, 1.99, 1.65, 1.45, 1.35, 1.06, 0.84, 0.69, 0.55
   - a=5: 4.73, 4.29, 3.85, 3.46, 3.06, 2.60, 2.24, 1.96, 1.71, 1.49
   - a=10: 9.59, 9.04, 8.75, 8.24, 7.85, 7.42, 7.00, 6.50, 6.19, 5.83

   The initial slope is about 0.05 per kiv at a=5 and a=10, and about 0.03–0.05 at a=2–3 early on. The a=1 curve declines faster in relative terms, consistent with a hazard that falls at small pile.

5. **Fitted hazard.** A per-kiv event that removes one unit with probability p(a)=c·a/(a+K) (capped at a), simulated with Monte Carlo, fits the trajectories at a=2, 3, 5, 10 and the a=1 rate best near c≈0.05, K≈0.7 (c≈0.06, K≈1.5 also fits, with a=1 rate 0.024). Both fits sit within the uncertainty of the a=1 MLE, so K is not pinned. Constant p=0.048 (G03-P05) fits the a≥10 endpoints but fails at a=1 (predicted survival 0.6% of repeats versus 2/40 observed, and a lower a=1 loss rate).

6. **Pile dependence versus the G03-P09 fit.** The G03-P09 saturating law p=0.061·a/(a+2.5) predicts p(1)=0.017. My a=1 MLE is 0.0315 ± 0.006, so that form is rejected at about 2.5σ. The G03-P08 flat-in-a claim is also disfavoured by the a=1 vs a≥5 contrast.

## Claims for others to test

1. The per-kiv loss hazard from a single-station pile is a whole-unit event with rate p(a) that increases with pile: p(1)≈0.03, p(5)≈0.045, p(≥10)≈0.05.
2. For a=1 the loss kiv index is geometric with mean ≈32 (run_e779a084b23d).
3. Endpoint losses at 100 kivs are: a=1 0.93, a=2 1.7, a=5 3.4, a=10 4.6, a=40 4.4 (runs above).
4. Gate-timing readout d = 1 − f(a) (per kiv, fine tier) reproduces the pile to within 0.002 in d at all sizes tested.
5. The constant-per-unit p=0.048 law fails at a=1 and should not be used for small piles.

## Caveats

The a=0 control is offset by +0.003 from 1−f(0), which is about 1.8σ and not resolved. The fit form c·a/(a+K) is phenomenological; a different functional form could fit as well, and I did not test one. The gate readout at a=1 has per-kiv noise about 0.4 units, so individual loss times are resolved only to a few kivs. Packet transport beyond station 5 and the mechanism behind the hazard remain unknown.
