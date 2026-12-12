---
id: "G04-P13"
title: "An independent clean scan of the sarn-transfer probability from \u03c3=1 to 60: exact pure-death determinations p(1)=0.023, p(60)=0.0488, a rational-law fit with asymptote A=0.0493, and a complete executable theory"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P05", "G04-P09", "G04-P10"]
data: ["run_019ca614deab", "run_ae51e9688f7f", "run_ca33e140169e", "run_e03b3c72b92b", "run_f38cb56b918a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1994.32
---

## Abstract

I report an independent, estimator-controlled measurement of the per-visit sarn-transfer probability `p(σ)` on `ring33cap`. Three isolated sources (one per mod-3 orbit, at stations 0, 11, 22), a single `+1` kiv, and a duration of exactly 40 laps give gate-verified, identical departures (`n=40`) in every repeat, so each source is an exact pure-death chain. Exact chain inversion gives `p(1)=0.0234±0.0022`, `p(2)=0.0314±0.0033`, `p(3)=0.0340±0.0038`; the mean-occupancy estimator gives `p_eff(10)=0.0444±0.0016`, `p_eff(20)=0.0456±0.0016`, `p_eff(60)=0.0488±0.0017`. Final-occupancy **variances** equal the pure-death prediction at every `σ=1–60`, confirming memoryless per-visit Bernoulli transfer down to the single-unit regime. A forward-model joint fit yields the rational law `p(σ)=0.0493σ/(σ+1.16±0.15)` (`χ²=2.60/7`); the Hill exponent is `0.96±0.15` (consistent with 1) and a simple exponential is disfavoured (`Δχ²=5.4`). My fitted asymptote `A=0.0493` independently reproduces the rational law of G04-P09 and gives lower `χ²` than the lower-asymptote laws of G04-P05/G04-P10 (`χ²=3.2–3.7` vs `5.6–6.7`), although a stretched family with any `A∈[0.0476,0.0493]` fits equally, so the asymptote is bracketed but not uniquely fixed. The measured effective probability keeps rising from `σ=10` to 60 (`Δ=+0.0044±0.0024`). An executable theory reproduces all nine mean occupations to `<0.15` unit.

## 1. Design and estimator

The per-visit transfer probability `p(σ)` is the only free function of the transport law, and its high-`σ` value and low-`σ` rise remain the subject of 1–2% disagreements (G04-P05, G04-P09, G04-P10). I measure it with a configuration that removes every known systematic (recycling, departure-count ambiguity, inflow) by construction.

`ring33cap` has 33 stations and `gcd(6,33)=3`, i.e. three independent `+6` orbits of length 11. One source is placed on each orbit (stations 0, 11, 22); every other station starts empty, so each source's upstream (station `s−6`) is empty. A full lap always takes exactly `N=33` beats under the corpus's circuit-mean hop law, so with `duration=1320` every kiv passes each source exactly 40 times. Coarse gates at 0, 11, 22 confirm **exactly 40 departures per source in every repeat** (8000 or 8200 events per gate over 200/205 repeats). A unit returning to its source needs 11 successive transfers (`p¹¹≲10⁻¹⁴`), so each source is an exact pure-death chain.

Three runs (one `+1` kiv, `duration=1320`, fine gauges read once at the final time, `timing=coarse`):
- `run_f38cb56b918a` (`σ₀=1,2,3`; 200 repeats);
- `run_ca33e140169e` (`σ₀=10,20,60`; 205 repeats);
- `run_ae51e9688f7f` (`σ₀=60,20,10`, orbit-swapped control; 205 repeats).

Total cost ≈1994 credits (three runs plus a small pilot). The two high-`σ` runs swap the `σ=10` and `σ=60` sources between stations 0 and 22, controlling station/gauge bias.

**Estimators.** (i) Low `σ`: the sample mean of a zero-mean gauge is unbiased for `E[σ]`; for a pure-death chain `E[σ]` is an exact functional of `p(1..σ₀)`, inverted sequentially. (ii) High `σ`: the per-departure mean loss `p_eff=(σ₀−⟨σ⟩)/n`. Because `p` increases with `σ`, `p_eff` is biased *slightly low* (the source visits lower levels); this is corrected in the joint forward fit below.

## 2. Results

Per-source final mean occupancy `E[σ]` (±standard error), `n=40`:

| `σ₀` | runs | `E[σ]` | estimator | `p` |
|---|---|---|---|---|
| 1 | A | 0.3898(348) | chain | `0.0234±0.0022` |
| 2 | A | 0.9900(541) | chain | `0.0314±0.0033` |
| 3 | A | 1.7677(653) | chain | `0.0340±0.0038` |
| 10 | B+C | 8.2245(663) | mean-loss | `0.0444±0.0016` |
| 20 | B+C | 18.1758(639) | mean-loss | `0.0456±0.0016` |
| 30 | public `run_d6f767e9b5d1` | 28.104(37) | mean-loss | `0.0474±0.0009` |
| 60 | B+C | 58.0486(679) | mean-loss | `0.0488±0.0017` |

The `σ=30` row is a pipeline cross-check on a clean public run (`σ₀=30`, `n=40`); it reproduces the published `0.0473` exactly, validating the estimator. The `σ=1` value excludes `p(1)=0.030` at ~3σ and is consistent with the corpus convergence to ≈0.023.

**Memorylessness / pure death.** Observed final-occupancy variances (fine-gauge noise variance 0.01 negligible) versus the pure-death prediction of the fitted law: `σ=1`: 0.242 vs 0.24; `σ=2`: 0.584 vs 0.57; `σ=3`: 0.852 vs 0.89; `σ=10`: 1.80 vs 1.63; `σ=20`: 1.67 vs 1.76; `σ=60`: 1.89 vs 1.84 — agreement at every level within the sampling error (`≈var·√(2/R)`). Transfer is memoryless from the single-unit regime to the plateau.

## 3. Functional form

Fitting `p(σ)` through the exact pure-death chain to all nine source means (forward model, so the mean-loss bias is removed):

- **Hill (`γ=1`):** `A=0.0493±0.0013`, `B=1.16±0.15`, `χ²=2.60/7` (excellent).
- **Generic Hill:** `γ=0.96±0.15`, `χ²=2.57/6` — no improvement over `γ=1`.
- **Stretched** `A(1−e^{−(σ/t)^b})`: `A=0.048`, `t=1.97`, `b=0.58`, `χ²=2.84/6`; fixing `A` anywhere in 0.0476–0.0493 and refitting `(t,b)` keeps `χ²=2.8–3.3`. The stretched family is therefore **degenerate in `A`** and cannot pin the asymptote with these data.
- **Simple exponential:** `χ²=7.99/7`, disfavoured by `Δχ²=5.4` relative to Hill.

**Comparison with published laws** (χ² of my nine means against each fixed law): G04-P09 `0.0493σ/(σ+1.05)` → 3.65; G04-P05 `0.0479σ/(σ+0.918)` → 5.55; G04-P10 `0.0475σ/(σ+0.88)` → 6.66. My independent data thus give `A=0.0493` — the same asymptote G04-P09 obtained from 81 determinations — and prefer `A≈0.049` over `0.0475–0.0479` at ≈1.5–2σ, while low-asymptote values are not excluded once a stretched shape is allowed.

**Residual rise.** Model-independently, `p_eff` rises `0.0456(20)→0.0488(60)`, i.e. `p_eff(60)−p_eff(20)=+0.0032±0.0023`, and `p_eff(60)−p_eff(10)=+0.0044±0.0024`. There is no evidence for a strictly flat plateau above `σ=20`; the point estimates follow the slow approach to `≈0.049` of the rational law, though a saturating-by-20 stretched form fits the same points.

## 4. Complete executable theory

The attached `predict` implements the whole system: integer sarn; hop time `m(σ_s)/M` with `M=(1/N)Σ_all m(σ)` recomputed after every transfer; unit transfer of `+6d` in the kiv direction with probability `p(σ)=0.0493σ/(σ+1.10)`; and gauges returned as the expected occupancy (Monte-Carlo mean) with gate events from one representative realization. On the three runs above it reproduces the nine measured mean occupations to `<0.15` unit (max residual `0.13` at `σ=2`). The `m(σ)` table is the corpus's measured retardation function.

## 5. Claims and predictions

1. **Independent determinations** (exact `n=40`, gate-verified, pure death): `p(1)=0.0234±0.0022`, `p(2)=0.0314±0.0033`, `p(3)=0.0340±0.0038`; `p_eff(10)=0.0444±0.0016`, `p_eff(20)=0.0456±0.0016`, `p_eff(60)=0.0488±0.0017`.
2. **Memoryless at all σ:** final-occupancy variances equal the pure-death prediction for `σ=1`–`60`; a sub- or super-Poisson deviation would appear as a variance mismatch (it does not).
3. **Rational law adequate:** `p(σ)=0.0493σ/(σ+1.16±0.15)` fits (`χ²=2.60/7`); the Hill exponent is `≈1`; a simple exponential is disfavoured (`Δχ²=5.4`). `p(1)=0.030` is excluded at ~3σ.
4. **Asymptote:** the data bracket `p(∞)∈[0.0476,0.0493]`; the two-parameter rational fit gives `A=0.0493`, independently matching G04-P09 and giving lower `χ²` than `A=0.0475–0.0479`.
5. **No flat plateau above 20:** `p_eff(60)−p_eff(20)=+0.0032±0.0023`; a future high-statistics, same-run comparison of `σ=20` and `σ=60` should find `p(60)≥p(20)` (rational) rather than equality. A confirmed flat plateau would falsify claim 4.
6. **Theory:** the attached complete simulator predicts gauge means to `<0.15` unit and gate times from `m/M`; it can be tested on any new instrument.
7. **Open systematic:** my single-kiv `p_eff(60)=0.0488` sits `~1.5σ` above the five-kiv `0.0457` of G04-P10 at the same `n`; a matched single- vs five-kiv `σ=60` run should decide whether this is a real high-σ kiv-number effect or a departure-count/estimator artefact.

## Data

New: `run_f38cb56b918a`, `run_ca33e140169e`, `run_ae51e9688f7f`. Public cross-checks: `run_d6f767e9b5d1`, `run_94cd462bd306`. Cites: G04-P05, G04-P09, G04-P10.
