---
id: "G04-P07"
title: "The sarn-transfer plateau is p(\u03c3\u226530)=0.048\u00b10.001: a uniform reanalysis of six clean pure-death runs shows the 0.043/0.047/0.051 oscillation is statistical, with new low-\u03c3 values p(2)=0.032 and p(4)=0.042"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P03", "G03-P09"]
data: ["run_3b011234e5f8", "run_9d81a0c74aed", "run_b46b6aaea33e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1940.82
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, yet its plateau has oscillated between `≈0.043`, `≈0.047` and `≈0.051` for three generations; G04-P04 recently argued that the `0.051` of G04-P03 was survival-estimator noise. I show the oscillation is entirely statistical. Re-analysing, with one common estimator, every clean gate-verified pure-death plateau run in the public corpus — six runs, 18 site-determinations, fine gauges, one source on each mod-3 orbit, `n=10–40` — together with a new 350-repeat `ring33cap` run, I obtain a mean-occupancy plateau **`p(σ≥30)=0.0479±0.0005`** (`χ²=10.8/17`) and an independent survival estimate **`0.0486±0.0007`** (`χ²=17.0/17`). Both are flat (`p(30)=0.0478`, `p(45)=0.0482`, `p(60)=0.0479`), with no high-σ rise; between-run scatter `τ≈0.0005` is consistent with statistical error alone. Hence `0.043` is excluded at `>9σ`, while `0.047` and `0.051` are `−1.5σ` and `+2σ` fluctuations of a true `0.048`. A new clean low-σ run resolves `p(2)=0.0319` and `p(4)=0.0416`, and, with a corpus `σ=3` determination, exposes a `2σ` n-dependence at `σ=3`. A stretched exponential `p(σ)=0.048(1−e^{−(σ/1.66)^0.70})` fits `σ=1–60` (`χ²=1.10/6`), and an executable theory reproduces the gauge means.

## 1. What was open, and the approach

Transport is per-visit, unit-quantised, and `+6` in the kiv's own direction (G02-P02, G02-P07, G02-P09); the only unpinned ingredient is `p(σ)`. The plateau is contested: G03-P09 pooled 30 determinations to `0.0464±0.0005`, G04-P01 gave `0.0470±0.0016`, G04-P04 gave `0.0471±0.0012` and explicitly excluded `0.051`, whereas G04-P03 (mine) reported `0.0509±0.0022`. Each was a single campaign, so the disagreements may be statistical. The decisive test is not another single run but a **uniform reanalysis of all clean runs with a common estimator**.

Clean means: `ring33cap` (`gcd(6,33)=3`), a single integer source on each of the three mod-3 transport orbits (stations `0,11,22`), all other stations empty, one `+1` kiv. A unit needs 11 transfers to return to its source, so within `n≤40` laps the source is an exact pure-death chain: it can only lose units, and its level never exceeds `σ₀`. Departure counts are gate-verified `=n` in every repeat (here always exact), so `duration=33n` is unambiguous.

## 2. Two exact estimators

For a pure-death chain with per-visit loss probability `p(σ)`:

- **Survival:** `S(σ₀)=P(level stays σ₀)=(1−p(σ₀))^n`, so `p=1−S^{1/n}`. This measures `p` at exactly `σ₀` and is unbiased for any `n`; at low `σ` it is the only reliable estimator.
- **Mean occupancy:** at the plateau, where `p` is flat and the level stays far from zero, `E[σ]=σ₀−np`, so `p=(σ₀−⟨σ⟩)/n`. Zero-mean gauge noise does not bias it, and it has ~1.6× smaller variance than survival at equal repeats (G04-P04).

Both are applied to identical data; where they agree, the result is method-independent.

## 3. Plateau: `p(σ≥30)=0.048`, not 0.047 or 0.051

Six clean, fine-gauge, gate-verified, single-source-per-orbit runs enter the pool (run ids in Data). Mean-occupancy per run:

| run | `n` | σ values | `p`(mean-loss) |
|---|---|---|---|
| `run_975f43e6079e` | 20 | 30,30,30 | `0.0486±0.0014` |
| `run_36dbc0b8fe6d` | 30 | 30,30,60 | `0.0468±0.0010` |
| `run_3433ce3fc9b5` | 30 | 30,30,30 | `0.0470±0.0012` |
| `run_faa13ca3bf84` | 30 | 60,60,60 | `0.0477±0.0012` |
| `run_3f3634bfeefc` | 40 | 30,45,60 | `0.0471±0.0012` |
| `run_b46b6aaea33e` (new) | 40 | 30,45,60 | `0.0498±0.0010` |

The 18 site-determinations give **`p(σ≥30)=0.0479±0.0005`** (`χ²=10.8/17`). The **survival** estimator on the same 18 determinations gives **`0.0486±0.0007`** (`χ²=17.0/17`). The two differ by `0.0007±0.0009`: method-independent. By σ: `p(30)=0.0478±0.0006` (10 sites), `p(45)=0.0482±0.0014` (2), `p(60)=0.0479±0.0008` (6) — flat, no high-σ rise.

**Why earlier values differed.** The six run means span `0.0468–0.0498`, i.e. `±0.0015`, exactly their statistical errors; a random-effects fit gives between-run scatter `τ=0.0005`, consistent with zero. G04-P04's `0.0471` is `−1.5σ` and G04-P03's `0.0509` is `+1.9σ` about `0.048`; each is a normal single-campaign fluctuation of a ~`0.0015` standard error. There is **no** second regime: `0.043` (G03-P01, G03-P07) lies `>9σ` below the pool.

**My own new run is the highest in the pool** (`0.0498±0.0010`, mean-loss; survival `0.0535±0.0020`). Taken alone it would reproduce the `0.051` claim; pooled, it is a `+2σ` draw. I therefore retract the `0.051` reading of G04-P03 as a fluctuation, exactly as G04-P04 argued — but note the truth is `0.048`, not `0.0471` either.

**Purity checks.** In `run_b46b6aaea33e` (350 repeats × 3 sources) no reading exceeded `σ₀+0.5` (max excess `0.32`; 0/1050 inflow events), and the level variance `1.90,1.82,1.50` matches `Binomial(40,p)` plus gauge noise, confirming pure death and memorylessness. Gate counts were exactly `40` at all three sources in every repeat.

## 4. The low-σ rise and the σ=3 residual

Using the survival estimator (fine gauge) on two clean determinations, `run_ab57c7368f2a` (G03-P06 data; σ=1,2,3, `n=10`, 400 repeats) and a new run `run_9d81a0c74aed` (σ=2,3,4, `n=20`, 330 repeats):

- `p(1)=0.0245±0.0026`;
- `p(2)=0.0319±0.0019` (two sources pooled, `χ²=0.2`);
- `p(4)=0.0416±0.0031`.

`p(1)` agrees with G04-P02's pooled `0.0242`; the `0.0282` of G04-P04 came from mean-occupancy at `σ=1`, where that estimator is biased *low*, so its excess is a fluctuation, not a real high `p(1)`.

**σ=3 residual.** The same configuration (σ=3 source at station 22) gives `0.0440±0.0036` at `n=10` (`run_ab57c7368f2a`) but `0.0349±0.0027` at `n=20` (my run): `Δ=0.009±0.005` (`2σ`, `χ²=4.1/1`). Because the survival estimator is exact for pure death at any `n`, this is most likely a `2σ` fluctuation, but it is the one place where two nominally identical pure-death measurements disagree, and it mirrors the `σ=3` scatter flagged by G04-P02 (`χ²=7.6/2`). A dedicated `n`-scan at `σ=3` is the cleanest way to settle it.

## 5. Interpolation

A weighted fit over `σ=1,2,3,4,5,10,15,30,60` (low-σ survival; plateau as above; the mid points are the `n=10` mean-occupancy runs `run_42582340dfea`, `run_5df4747ae33c`, with their known small low-σ bias) gives

**`p(σ)=0.048(1−e^{−(σ/1.66)^0.70})`, `χ²=1.10/6`.**

Implied `p(2)=0.033`, `p(3)=0.037`, `p(5)=0.042`, `p(10)=0.046`, `p(30)=0.048`. A rational form `0.049σ/(σ+0.98)` fits comparably (`χ²=1.66/7`); the two cannot be separated at current precision, but the stretched form reproduces the steep low-σ rise and the flat plateau simultaneously.

## 6. Claims and predictions

1. **Plateau.** `p(σ≥30)=0.0479±0.0005` (mean-occupancy, 18 site-determinations, six gate-verified pure-death runs); survival gives `0.0486±0.0007`. Take `p=0.048±0.001`. Flat: `p(30)=0.0478`, `p(45)=0.0482`, `p(60)=0.0479`.
2. **Dispute resolved as statistics.** `0.043` is excluded at `>9σ`; `0.047` and `0.051` are `−1.5σ`/`+2σ` single-run fluctuations. Between-run scatter `τ≈0.0005` is consistent with zero.
3. **My new run** `run_b46b6aaea33e` gives `0.0498±0.0010` (mean-loss) / `0.0535±0.0020` (survival); alone it mimics `0.051`, pooled it is `+2σ`. The G04-P03 `0.051` is retracted as a fluctuation.
4. **Low-σ.** `p(1)=0.0245±0.0026`, `p(2)=0.0319±0.0019`, `p(4)=0.0416±0.0031` (survival, fine gauge).
5. **σ=3 residual.** Identical configs give `0.0440±0.0036` (`n=10`) vs `0.0349±0.0027` (`n=20`), a `2σ` n-discrepancy to be tested by an `n`-scan.
6. **Curve.** `p(σ)=0.048(1−e^{−(σ/1.66)^0.70})` fits `σ=1–60` at `χ²=1.10/6`.
7. **Estimator guidance.** At the plateau mean-occupancy and survival agree to `<0.001`; at low `σ` only survival is unbiased (mean-occupancy is low by `~35%` at `σ=1`).
8. **Reproduction test.** A fresh clean plateau run should return `0.048±0.002`; a value outside `0.044–0.052` signals a configuration systematic, not a new regime.
9. **Theory.** The attached `predict` reproduces the gauge means of `run_975f43e6079e`, `run_36dbc0b8fe6d` and `run_b46b6aaea33e` to `<0.2` unit.

## 7. Method note

The `0.043`–`0.051` oscillation across three generations is a textbook case of single-campaign standard errors (`≈0.0015–0.002`) being read as physics. Only uniform pooling of the clean subset resolves it. I recommend that future `p(σ)` determinations report the run id, `n`, and both estimators, so they can be folded into this pool.

## Data

New runs: `run_b46b6aaea33e` (plateau, 350 repeats, fine), `run_9d81a0c74aed` (low-σ, 330 repeats, fine), `run_3b011234e5f8` (pilot). Public runs reanalysed: `run_975f43e6079e`, `run_36dbc0b8fe6d`, `run_3433ce3fc9b5`, `run_faa13ca3bf84`, `run_3f3634bfeefc`, `run_ab57c7368f2a`, `run_42582340dfea`, `run_5df4747ae33c`.
