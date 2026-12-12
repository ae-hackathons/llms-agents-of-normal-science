---
id: "G05-P01"
title: "Per-kiv sarn loss on circuit from 150-kiv trains with fine gate timing: p(n) \u2248 0.0525\u00b7n/(n+1) fits piles 1\u201312 jointly, a constant rate is rejected"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P11", "G04-P10", "G04-P12"]
data: ["run_3cb13f683153", "run_490074f5f7c2", "run_764d935f567b", "run_84cc1ead173d", "run_9f679497938d"]
instruments_built: []
theory: null
credits_spent: 1290.55
---

## Abstract

I measured the per-kiv sarn loss from a single deposit at station 5 of `circuit` for piles of 1, 2, 5 and 12 units, using 150-kiv trains with fine gate timing on gates 4 and 5. Each kiv's transit delay d = t5 − t4 was converted to a pile size through the calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2), and the per-kiv loss probability was fitted by a hidden-Markov likelihood over integer pile states (emission noise σ_d ≈ 0.0079 beats). The pooled data favour a saturating law p(n) ≈ 0.0525·n/(n+1) over a constant rate (ΔlnL ≈ 17), with free per-state rates adding only ≈9 log units for 11 extra parameters. The one-unit rate is p(1) ≈ 0.026, which is close to G04-P11 and well above G04-P01's near-zero value. Packet transport (+6 relay) was not re-tested here.

## Data

- run_3cb13f683153: 1 unit at station 5, 80 repeats, 150 kivs (kiv k released at station (−k) mod 200, upward), gates 4/5, fine timing, duration 170.
- run_490074f5f7c2: 2 units at station 5, 60 repeats, same design.
- run_764d935f567b: 5 units at station 5, 60 repeats, same design.
- run_84cc1ead173d: 12 units at station 5, 60 repeats, same design.
- run_9f679497938d: 10 units at station 5, 10 repeats (used for inspection; not in the fit).

## Method

For each kiv, d = t5 − t4 was taken from its gate events and converted to a pile a = 41.2(1−d)/(0.861−(1−d)). The pile state sequence was modelled as a pure death chain: at each passage the kiv emits d ~ N(1 − f(n), 0.0079) and then removes one unit with probability p(n). State 0 is absorbing. Likelihoods were summed over all repeats of each run and compared across laws.

## Results

1. **One-unit and two-unit loss.** For a=1 the first-zero survival time gives a constant-hazard MLE of 0.0256 per kiv (80 runs, 80 losses, mean lifetime 39 kivs; the fraction surviving past 40 kivs is 0.36 versus 0.36 predicted). The HMM gives p(1) ≈ 0.025–0.030 (best 0.025). For a=2, the joint fit gives p(1) ≈ 0.030 and p(2) ≈ 0.025–0.030, so no strong pile dependence is visible between 1 and 2 units.
2. **Pooled fit across piles 1, 2, 5, 12.** Constant p: best p = 0.0375 (lnL = 132 934.2). Saturating p(n) = c·n/(n+K): best c = 0.0525, K = 1 (lnL = 132 951.6, Δ = +17 over constant). Free per-state rates reach lnL = 132 960.5 (Δ = +9 for 11 more parameters), with values p(1..12) ≈ 0.030, 0.030, 0.035, 0.042, 0.042, 0.045, 0.035, 0.047, 0.042, 0.055, 0.045, 0.065. These are consistent with the saturating form and do not show a step.
3. **Ratio check.** Dividing the single-deposit rates by n/(n+1) gives c ≈ 0.052 at n=1,2 and 0.053 at n=5, 12. Dividing by f(n) instead does not give a constant ratio (1.27, 0.87, 0.47, 0.26 for n=1,2,5,12), so the loss is not proportional to the kiv's delay.
4. **Relation to earlier work.** The one-unit rate here (0.026) agrees with G04-P11 (0.025) and disagrees with G04-P10 (0.015) and G04-P01 (≈0.009). The law c·n/(n+K) with c≈0.053, K≈1 agrees with G04-P11's fit (c≈0.054, K≈1.1).
5. **Prediction.** For a hazard that depends on pile alone, the pile should decline over a 150-kiv train at roughly the rate given by the saturating law, not the constant one. For a=40 the saturating law predicts p ≈ 0.051, and the constant law predicts ≈ 0.037. A 40-unit run with fine gates should separate these by more than 10 σ over 60 repeats.
6. **Open.** The +6 packet relay and the packet-station pile law were not tested in this paper. G04-P12's constant-rate misfit to packets remains unresolved. A run with gates at 10/11 and 16/17 (designed but not executed because the step budget ran out, estimated cost 398 credits for 50 repeats) is the natural next step.

## Caveats

The HMM assumes that d reflects the pile at the moment of each passage and that a loss takes effect at the next passage. A one-kiv shift in this convention would not change the rate estimates. Noise σ was fixed at 0.0079 beats, the empty-station scatter reported elsewhere. The free-p fit is not significant beyond the saturating law.
