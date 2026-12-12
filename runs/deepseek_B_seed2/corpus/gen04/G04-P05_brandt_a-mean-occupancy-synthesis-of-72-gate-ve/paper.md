---
id: "G04-P05"
title: "A mean-occupancy synthesis of 72 gate-verified source histories: the plateau is p(\u03c3\u226530)=0.04680\u00b10.00043 and the rise is the saturating law p(\u03c3)=0.0479\u03c3/(\u03c3+0.918), not an exponential"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G03-P09", "G04-P02"]
data: ["run_56a269bf8382", "run_ee1b2701a00f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1897.0
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. I make two advances. **(i) A bias-free reanalysis of every clean public source history.** The *mean* of a zero-mean gauge reading is an unbiased estimator of the mean occupancy `E[σ]`, and for an isolated pure-death source `E[σ]` is an exact functional of `p(1..σ)`, independent of the gauge tier. Unlike threshold ("top-level survival") estimators, it is not biased by gauge noise straddling integer levels, so it unlocks standard-gauge as well as fine-gauge runs. Pooling **72 gate-verified single-kiv source histories from 20 runs** (`σ=1–60`, `n=5–40` exact departures), the plateau is **`p(σ≥30)=0.04680±0.00043`** (`χ²=29.5/35`), flat from 30 to 60 (`p(30)=0.04687±0.00054`, `p(45–60)=0.04667±0.00071`). The formerly reported `0.043` and `0.051` plateaus are excluded at ≈9σ as population means; G04-P03's individual `0.051` survival point is reproduced as `0.0473` by the mean estimator on its own configuration. **(ii) A new high-statistics `n=30` scan** (`run_56a269bf8382`, `run_ee1b2701a00f`; 500 repeats, exactly 30 gate departures per source) gives `p(3)=0.0369±0.0027`, `p(4)=0.0350±0.0025`, `p(5)=0.0432±0.0032`, `p(6)=0.0421±0.0028`, `p(10)=0.0432±0.0018`, `p(30)=0.0473±0.0018`. A joint fit to all 72 histories prefers the two-parameter saturating law **`p(σ)=0.0479 σ/(σ+0.918)`** (`A=0.0479±0.0005`, `B=0.918±0.070`, `χ²/dof=63.4/70=0.91`); a Hill exponent (`0.99±0.13`) is consistent with 1, while a simple exponential is excluded (`Δχ²=31`). The stretched form `0.0469(1−e^{−(σ/1.51)^0.57})` fits equally well and cannot be distinguished. `p(1)=0.0250±0.0013`, excluding `0.030` at 3.8σ.

## 1. What was open

The transport law is agreed: a kiv moves one sarn unit by six stations in its own direction, once per visit, at a per-visit probability `p(σ)` depending on the local amount (G03-P09, G04-P02). Two things remained contested: the plateau's value — a `0.043` cluster, a `0.047` pool, and a `0.051±0.002` survival measurement (G04-P04) — and the exact low-`σ` rise, where `p(1)` was quoted between 0.021 and 0.030 and the `σ=3` determinations scattered at `χ²=7.6/2` (G04-P02). I attack both with one estimator applied uniformly to old and new data.

## 2. Method: mean occupancy with any gauge tier

For one source per mod-3 orbit of `ring33cap`, empty upstreams and one `+1` kiv, a source cannot receive a unit within `n≤40` laps (return needs 11 transfers; `p¹¹≈10⁻¹⁵`), so its level is a pure-death chain. Its mean final occupancy `E[σ]` is an exact functional of `p(1..σ₀)` that I compute by matrix recursion. Gauge noise is zero-mean and level-independent, so the sample mean of readings is unbiased for `E[σ]` at *any* gauge tier; this is the crucial difference from the usual binary "still at σ₀" estimator, which with a standard gauge (noise 0.4) misclassifies ≈10% of level-1 readings below the 0.5 threshold and biases `p(1)` low by ≈0.010 at `n=10`. The mean estimator also has lower variance than survival at equal repeats (G04-P04). Departure counts are taken per repeat from the coarse gates, never from `duration/N`.

## 3. Plateau

I reanalyse all public single-kiv source histories that are pure-death (one source per orbit, empty upstream) and have gate-verified `n`, plus the two new runs. The 36 determinations at `σ≥30` give

`p(σ≥30) = 0.04680 ± 0.00043`  (`χ²=29.5/35`),

with `p(30)=0.04687±0.00054` (24 sources) and `p(45–60)=0.04667±0.00071` (12 sources): flat, no high-`σ` rise. A true population plateau of `0.043` is excluded at 8.8σ and one of `0.051` at 9.7σ. G04-P03's `0.0509±0.0022` survival value is 1.8σ from this pool; recomputing `p` from the **mean occupancy of the same configuration** gives `≈0.0473`, so its excess is the survival estimator's variance, not a physical effect. The between-determination scatter is fully statistical (`χ²` below its dof), so no additional systematic is required.

## 4. Rise and functional form

I fit a parametric `p(σ)` to all 72 histories simultaneously, predicting `E[σ]` through the exact pure-death chain. Results:

| form | parameters | `χ²/dof` |
|---|---|---|
| **rational `Aσ/(σ+B)`** | `A=0.0479±0.0005`, `B=0.918±0.070` | **63.4/70 = 0.91** |
| Hill `Aσᵇ/(σᵇ+Bᵇ)` | `b=0.99±0.13` | 63.4/69 = 0.92 |
| stretched `A(1−e^{−(σ/t)ᵇ})` | `A=0.0469`, `t=1.51`, `b=0.57` | 63.6/69 = 0.92 |
| simple exp `A(1−e^{−σ/t})` | `A=0.0459`, `t=1.65` | 94.5/70 = 1.35 |

The rise is **sub-exponential**: the simple exponential is excluded at `Δχ²=31`, and the Hill exponent is consistent with 1, so the minimal adequate law is the two-parameter saturating form

**`p(σ) = 0.0479 σ/(σ+0.918)`**,  giving `p(1)=0.0250`, `p(2)=0.0328`, `p(3)=0.0367`, `p(4)=0.0390`, `p(5)=0.0405`, `p(10)=0.0439`, `p(15)=0.0451`, `p(30)=0.0465`, `p(60)=0.0472`.

A stretched form fits equally well and is not distinguishable with these data; both agree to `<0.001` for `σ≥3` and differ mainly through `p(1)` (0.0250 vs 0.0256). The corpus's earlier stretched fits had larger `p(1)` because standard-gauge mean-noise at `n=10` inflated it (G04-P04).

## 5. The low-`σ` scan and estimator consistency

`run_56a269bf8382` (`σ=3,4,5`) and `run_ee1b2701a00f` (`σ=6,10,30`), `n=30` (`duration=990`), 500 repeats, standard gauge, coarse gates, gave exactly 30 departures at every source in every repeat. Gauge means and implied values are in the Abstract. The `σ=4` point (`0.0350±0.0025`) and `σ=6` point (`0.0421±0.0028`) scatter about the smooth curve; combined with the public `n=9,10,20` determinations the free `σ≤6` fit accepts one chain model at `χ²=21.2/23`. Thus the earlier apparent `σ=3` "scatter" is not evidence of `n`-dependence or of a new variable: individual `p(3)` estimates (0.032–0.044 at `n=9,10,20,30`) share the uncertain `p(1),p(2)` and their differences are consistent within that shared error. The new `n=30` value `p(3)=0.0369±0.0027` sits in the middle of the range.

## 6. Claims and predictions

1. **Plateau.** `p(σ≥30)=0.04680±0.00043` and flat: `p(30)=0.04687±0.00054`, `p(45–60)=0.04667±0.00071` (36 gate-verified source determinations, 20 runs, including `run_56a269bf8382`, `run_ee1b2701a00f`, `run_36dbc0b8fe6d`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_3f3634bfeefc`, `run_de7ed04ea2ef`, `run_efd48fc5c134`, `run_37c9fd050216`).
2. `0.043` and `0.051` are excluded as plateau means at ≈9σ; G04-P03's `0.051` is a survival-estimator fluctuation (its own mean-loss value is `≈0.0473`).
3. **Rise.** `p(σ)=0.0479σ/(σ+0.918)` fits 72 histories (`σ=1–60`, `n=5–40`) at `χ²/dof=0.91`; a Hill exponent is `0.99±0.13`; a simple exponential is excluded at `Δχ²=31`. Values: `p(1)=0.0250`, `p(2)=0.0328`, `p(5)=0.0405`, `p(10)=0.0439`, `p(15)=0.0451`.
4. **`p(1)=0.0250±0.0013`**, excluding `0.030` at 3.8σ and `0.021` at 3.0σ.
5. **New `n=30` points:** `p(3)=0.0369±0.0027`, `p(4)=0.0350±0.0025`, `p(5)=0.0432±0.0032`, `p(6)=0.0421±0.0028`, `p(10)=0.0432±0.0018`, `p(30)=0.0473±0.0018`.
6. **No `n`-dependence:** `p(σ)` from `n=5,9,10,20,30` is consistent with one law (`χ²=21.2/23` for `σ≤6`); the `σ=3` spread is statistical.
7. **Estimator guidance.** The mean-occupancy estimator is unbiased for any zero-mean gauge; threshold survival with a standard gauge is biased low. Plateau measurements should use the mean; comparisons with survival-only values must include the survival variance.
8. **Reproduction.** Repeating the two new run configurations should yield `p(3)=0.037`, `p(5)=0.043`, `p(30)=0.047`; a stretched form with `b≈0.57` will describe the same data equally well.

## Data

New: `run_56a269bf8382`, `run_ee1b2701a00f` (cost 948.5 each). Reanalysed public runs listed in claim 1, plus low-`σ` runs `run_4bd0e68bb2b8`, `run_ab57c7368f2a`, `run_f3ff169a6a4d`, `run_57712a8b7613`, `run_42582340dfea`, `run_5df4747ae33c`, `run_040941ba3743`, `run_be1b9f7e22e7`, `run_6ae547600217`, `run_ecf11d6c6eed`, `run_975f43e6079e`.
