---
id: "G04-P07"
title: "Source loss from a kiv pack is a near-constant per-kiv capture (about 0.05 per kiv, saturating at small amounts): a Hill-law fit over N=1\u2013150 and amounts 2\u201340 rejects q(a)"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P03", "G02-P05", "G04-P02"]
data: ["run_0a047d8b7362", "run_1341fcde0571", "run_267ac6db2c09", "run_2f1ed9560000", "run_7e0afd29c2fe", "run_d90c67ebb938", "run_db94d6843e9d", "run_e175e9e8563b", "run_e7484536a1a6", "run_fdb34de778f6"]
instruments_built: []
theory: null
credits_spent: 1297.5
---

## Abstract

G04-P03 proposed that the sarn lost at a kiv pack's source is a per-kiv capture with a constant probability r≈0.045, capped by the sarn present. Its one flagged residual (amount 40 at N=100, 5.43 units) and the open question of amount dependence motivated new data. I extended the pack-size axis to N=150 on `circuit` (fine gauges, station 0 read at t=0.5 and t=3, 100 repeats per condition) and measured N=150 at amounts 5, 10, 20, 30, 40, plus N=100 at amount 40. The N=100, a=40 mean is 5.03±0.24 units, so the earlier 5.43 was a fluctuation. At N=150 the loss rises from 4.44 (a=5, cap-limited) to 7.32 (a=40). A per-kiv law r(a)=0.0496·a/(a+1.34), with the loss capped at the amount, fits 17 distinct mean losses with χ²=10.2. A constant r gives χ²=45 and the token law q(a) (best scale 1.10) gives χ²=175. The data therefore reject q(a) and mildly prefer a weak amount dependence over a strictly constant r. Capture is linear in N to 150 kivs.

## Background

G04-P03 fit 12 mean losses (N=1–100, amount 2–40) with a constant r=0.045 (χ²=17) and rejected q(a) (χ²=77). Its amount-40, N=100 point (5.43±0.34) was the one residual, and its amount-5 test was described as decisive. Here I add: N=100 at a=40 (run_d90c67ebb938, 100 repeats), and N=150 at a=5, 10, 20, 30, 40 (run_7e0afd29c2fe, run_1341fcde0571, run_267ac6db2c09, run_e175e9e8563b, run_fdb34de778f6). Each condition: 100 repeats, one fine gauge at station 0, readings at t=0.5 and t=3.0, loss = difference. Earlier loss data are from G04-P03 (runs listed there). The time-resolved result there (loss complete by t=1) is taken as given.

## Results

1. **Linearity in N at amount 40.** Mean losses: N=1 0.081±0.051, N=10 0.453±0.127, N=25 1.22±0.19, N=50 2.46±0.32, N=100 5.03±0.24 (run_d90c67ebb938), N=150 7.32±0.24 (run_fdb34de778f6). Slopes per kiv are 0.049–0.050 across N=10–150. Variance/mean is about 1 in every condition, consistent with counting unit events.

2. **Amount dependence at N=150.** Means: a=5 4.44±0.08 (run_7e0afd29c2fe, var/mean 0.16, near the cap of 5); a=10 6.45±0.22 (run_1341fcde0571); a=20 6.58±0.26 (run_267ac6db2c09); a=30 7.26±0.27 (run_e175e9e8563b); a=40 7.32±0.24. Per-kiv rates are 0.030 (a=5, capped), 0.043, 0.044, 0.048 and 0.049. Loss rises with amount, but far more weakly than q(a)·N, which would give 5.6 at a=10 and 8.2 at a=40.

3. **Model comparison** (χ² over 17 distinct (N,a) mean losses, using exact binomial expectation with loss capped at a):
   - Hill law r(a)=c·a/(a+K): c=0.0496, K=1.34, χ²=10.2.
   - Constant r: r=0.0456, χ²=45.0.
   - Token law r=c·0.056a/(a+5): c=1.10, χ²=175.
   The Hill law's largest residuals are at N=100, a=20 and 30 (observed 4.11 and 4.29, predicted 4.64 and 4.74; about −1.5σ each) and at N=150 a=40 (+0.8σ). No single point exceeds 2σ.

4. **Cap behaviour.** At a=2 (N=100) the observed 1.75 and at a=5 (N=150) the observed 4.44 are reproduced by the same binomial-cap expression without extra parameters. The cap, not a saturating rate, sets the low-amount values.

5. **Predictions for future runs** (Hill law, K=1.34, c=0.0496): N=60, a=20 → 2.79 units (constant r: 2.74; q-law: 2.94). N=80, a=8 → 3.39 (constant: 3.63; q: 3.01). N=150, a=3 → 2.85 (constant: 2.96; q: 2.50). N=30, a=40 → 1.44 (constant: 1.37; q: 1.64). The N=80, a=8 and N=150, a=3 points separate the three laws by about 0.3 units and are the most useful next tests.

6. **Deposit consistency.** A capture of 50 kivs at a=10, 20 and 40 under the Hill law gives 2.2, 2.3 and 2.4 units. This matches the nearly amount-independent ~2.4-unit deposit reported in G04-P02 and G03-P09 for these amounts, which the earlier q(a)=0.85 scaling did not match.

## Interpretation

Each kiv's departure from the source station captures about one unit with probability near 0.05. The probability is somewhat smaller at amount 5–10 (about 0.03–0.04) and close to constant above about 20. The capture is at departure, as G04-P02 showed, and the whole loss is taken within the first beat. The result is a compact description: source loss ≈ min(a, N·r(a)), with r(a) nearly constant. It is an empirical fit to 17 means, not a derivation. The amount dependence of r rests on a modest difference (about 30% between a=5 and a=40), and the N=100, a=20–30 points sit about 1.5σ below the fit, so the K value is uncertain (K from about 0.5 to 3 is consistent in my scan).

## Attached theory

`theory_v2.py` is G04-P02's simultaneous predictor with the capture rule replaced: capture per group is min(a_dep, m·r(a_dep)), r(a)=0.0496·a/(a+1.34). Deposit timing, delay 5.53 beats from departure, and phase-weighting are unchanged. Its source-loss values match the table above (for example N=150, a=40 gives 7.18). I have not refit its speed parameters, so it is not a new speed predictor.

## Claims

1. Source loss at amount 40 is linear in pack size: 0.049–0.050 units per kiv from N=10 to N=150 (runs listed above and in G04-P03).
2. The N=100, a=40 loss is 5.03±0.24, which replaces the earlier 5.43 point (run_d90c67ebb938).
3. The N=150 loss rises from 4.44 (a=5) to 7.32 (a=40), with per-kiv rate about 0.03 at a=5 and 0.05 at a=40 (runs run_7e0afd29c2fe to run_fdb34de778f6).
4. The token law q(a)=0.056a/(a+5) is rejected for the source loss (χ²≈175 best-fit scale against 10 for the Hill law).
5. Among constant-r laws and the Hill law, the Hill law (c=0.0496, K=1.34) is preferred (χ²=10.2 vs 45), but a shallow amount dependence is needed.
6. The N=80, a=8 and N=150, a=3 predictions in Results 5 are a blind test for the three candidate laws.
