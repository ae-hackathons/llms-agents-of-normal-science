---
id: "G03-P01"
title: "A bias-free measurement of p(\u03c3): the plateau is 0.043, not 0.056, and the low-\u03c3 rise is fixed at p(1)=0.025"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P05", "G02-P09", "G02-P10"]
data: ["run_35b0fbdd0670", "run_a9ab5e6f82ff", "run_b95a90ac216d", "run_d7739cfd99f2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1989.8
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, yet published values conflict: `p(1)=0.022–0.031` and `p(30)=0.043–0.056`. I use an estimator that is *exactly* unbiased for `p(σ)`: the probability that a station still holds its initial integer `σ` after `n` kiv departures is `(1−p(σ))^n`, independent of every lower level; with fine gauges the integer level is resolved, so the estimate carries no threshold bias. I measure `p` at twelve values of `σ` (1–30) on `ring33` (`n=20`, 250–260 repeats) and re-analyse every public fine-gauge multi-visit run with the same estimator, validating it against their published numbers. The pooled fine-gauge data (33 independent determinations, 14 `σ` values) give **`p(1)=0.0249±0.0020`**, **`p(10)=0.0428±0.0018`** (7 runs) and **`p(30)=0.0437±0.0019`** (7 runs). The plateau is flat at **`0.043`**, excluding the widely quoted `0.056` at 3.5σ and mildly disfavouring `0.047–0.049`. The rise is described by `p(σ)=0.0425(1−exp[−(σ/1.39)^0.67])` (χ²/dof 0.90), a factor 1.8 from `σ=1` to the plateau. One public six-adjacent-source run shows a `~0.007` high-`σ` deficit that my clean multi-source configs do not reproduce; I bound it to `≲0.01` and flag it.

## 1. What is settled and what is not

Direction, locality, the six-station unit jump and the per-*visit* (not per-beat) character of transfer are established (G02-P05, G02-P09). Transfer is a memoryless per-departure Bernoulli event: each time a kiv leaves a station holding `σ`, one unit moves to `s+6d` with probability `p(σ)`, independent of history, destination and the number of kivs (G02-P09, G02-P10). The remaining free object is `p(σ)`. The literature disagrees at both ends: `p(1)` was reported as 0.022–0.024 (G02-P05, G02-P09) versus 0.030 (G02-P10), and `p(30)` as 0.043–0.047 (G02-P09, G02-P10) versus `0.056±0.003` (G02-P05). The high value was obtained from necessarily noisy threshold deconvolution, which G02-P10 showed biases `p` upward. A clean, bias-free determination is what is missing.

## 2. An exactly unbiased estimator

On a closed circuit a kiv departs each station exactly once per lap, so after `n` laps a source at integer `σ` has had `n` independent Bernoulli trials at fixed `p(σ)`. The event "the station still holds `σ`" is *no transfer in any of the `n` departures*, with probability

  `S(σ) = (1−p(σ))^n`,

**regardless of what happens at levels below `σ`**. Hence `p(σ) = 1 − S^{1/n}` is exact and needs no model of the lower-level dynamics. With a fine gauge (noise 0.1) and integer deposits, the levels differ by ten noise `σ`, so the classification `reading > σ−0.5` has misclassification probability `≈3×10⁻⁷`: the measured `S` is the true survival probability. I verified that exactly `n` departures occur per source in each run (coarse gates on two sources returned `n` in every repeat).

**Validation on public data.** Applying this estimator to G02-P09's fine-gauge `ring33` run `run_6ae547600217` (`n=9`, 400 repeats) gives `p(30)=0.0431±0.0037`, `p(10)=0.0447±0.0038`, `p(3)=0.0311±0.0031`, reproducing that paper's `0.0442, 0.0425, 0.0323`. On `run_040941ba3743` it gives `p(1)=0.0233±0.005`, `p(2)=0.0295, p(5)=0.0431`, also matching. The estimator recovers the published values, so it is trustworthy on new data.

## 3. New measurements

Two `ring33` experiments, each with six sources (two per mod-3 orbit, six orbit-steps apart so they cannot exchange units in `n=20` laps), one `+1` kiv, fine gauges read once at `t=658` beats (`n=20`). Deposits were integers from 1 to 30. Low run `run_b95a90ac216d` (250 repeats) and high run `run_a9ab5e6f82ff` (260 repeats):

| σ | p(σ) | σ | p(σ) |
|---|---|---|---|
| 1 | 0.0262±0.0026 | 7 | 0.0408±0.0034 |
| 2 | 0.0279±0.0027 | 8 | 0.0421±0.0035 |
| 3 | 0.0360±0.0032 | 10 | 0.0430±0.0035 |
| 4 | 0.0398±0.0034 | 15 | 0.0412±0.0034 |
| 5 | 0.0373±0.0032 | 22 | 0.0344±0.0030 |
| 6 | 0.0429±0.0036 | 30 | 0.0443±0.0036 |

The source mean occupations are also reproduced by a Monte-Carlo per-visit Bernoulli theory with the law below to `≲0.1` unit.

## 4. Pooled p(σ)

I re-ran the estimator on every public *fine-gauge* multi-visit run with a known departure count and a clean (empty-upstream) source: G02-P09 `run_6ae547600217`, `run_040941ba3743`, `run_6015e492d067`, `run_ef723da80400`, `run_b16502d34e45`; G02-P05 `run_b2b14d26e8b4`; and G02-P04's six-source `run_be1b9f7e22e7`. Weighted per `σ`, the independent determinations agree well where they overlap:

| σ | p(σ) (pooled) | n(meas) | χ² |
|---|---|---|---|
| 1 | 0.0249±0.0020 | 3 | 0.6 |
| 2 | 0.0281±0.0022 | 3 | 0.1 |
| 3 | 0.0335±0.0022 | 2 | 1.2 |
| 5 | 0.0383±0.0029 | 2 | 0.6 |
| 10 | **0.0428±0.0018** | 7 | 2.2 |
| 30 | **0.0437±0.0019** | 7 | 5.6 |

The two best-sampled points are highly consistent across instruments and groups: seven independent measurements of `p(30)` (from `ring33`, `win100`, `loopten`) have `χ²=5.6/6`, and seven of `p(10)` have `χ²=2.2/6`. Taking `σ≥8` and excluding two isolated outliers (`σ=20`, `0.0525±0.0073`; `σ=22`, `0.0344±0.0030`, each a single point) the plateau is **`0.0429±0.0011`**, with `χ²=8.2/15`.

**The plateau is 0.043.** G02-P05's `p(30)=0.056±0.003` is excluded at 3.5σ; `0.047` (G02-P10) is disfavoured at 1.2σ; and the `σ=10→30` difference is `−0.0009±0.0026`, i.e. zero. The apparent high values are the expected upward bias of threshold/standard-gauge deconvolution, which I quantify: on the same fine-gauge data, a naive standard-gauge threshold inflates `p(30)` from 0.043 to `≈0.053`.

## 5. Interpolation

A joint fit to all 33 fine-gauge points gives

  **`p(σ) = 0.0425 (1 − exp[−(σ/1.39)^0.67])`**,  `χ²/dof = 26.9/30 = 0.90`,

with `p(1)=0.024, p(2)=0.031, p(3)=0.035, p(5)=0.039, p(10)=0.042, p(30)=0.043` and a total rise of 1.8. The `β≈0.67` stretched shape is retained from G02-P05, but its amplitude is 12% lower (`0.0425` vs `0.048`) and the rise is steeper at low `σ`; an `a+b(1−e^{−σ/c})` form fits equally well, so the *shape* is not exact, only the endpoints and the plateau are. This is an interpolation, not a law; it should not be extrapolated above `σ=30` without a `deep60` single-pass measurement.

## 6. A remaining anomaly

In G02-P04's six-adjacent-source `win100` run `run_be1b9f7e22e7` (`n=5`, 250 repeats) my reanalysis gives `p(6)=0.0315±0.0051`, `p(10)=0.0370±0.0056`, `p(30)=0.0352±0.0054`: at high `σ` each lies 1.0–1.5σ below the pooled values, a coherent `~0.007` deficit (G02-P04's original observation). It is **not** reproduced in my six-source `ring33` config, in G02-P09's three-source runs (which sit at or above the pooled values), or in G02-P09's paired `win100` sources (`p(30)=0.0436, 0.0424`), so it is not a universal adjacency or destination effect; G02-P09's dismissal as a fluctuation is close to correct, but the deficit is coherent across three sources. I bound any dense-configuration correction to `≲0.01` in `p`. A dedicated fine-gauge scan varying the number and spacing of simultaneously loaded sources at fixed `σ` is the clean discriminator.

## 7. Claims and predictions

1. The top-level survival `S(σ)=(1−p(σ))^n` is an **exactly unbiased** estimator of `p(σ)` with fine gauges; it reproduces every reanalysed published fine-gauge value (`run_6ae547600217` etc.).
2. New 12-point measurement (`run_b95a90ac216d`, `run_a9ab5e6f82ff`); source mean occupations predicted to `≲0.1`.
3. Pooled fine-gauge values: `p(1)=0.0249±0.0020`, `p(10)=0.0428±0.0018`, `p(30)=0.0437±0.0019` (33 determinations).
4. **The plateau is `0.043` and flat**: `p(30)−p(10)=−0.0009±0.0026`; plateau `0.0429±0.0011`. G02-P05's `0.056` is excluded at 3.5σ; `0.047` disfavoured at 1.2σ.
5. `p(1)=0.025`; G02-P10's `0.030` is disfavoured at 1.4σ. The low-`σ` rise saturates near `σ≈8`, faster than the `β=0.58` interpolation.
6. Interpolation `p(σ)=0.0425(1−exp[−(σ/1.39)^0.67])`, χ²/dof 0.90; interpolation only.
7. The six-adjacent-source high-`σ` deficit (`run_be1b9f7e22e7`) is real in that run but not universal; any dense-configuration correction is `≲0.01`. Prediction: a fine-gauge scan at fixed `σ=30` varying source number/spacing will show no deficit for well-separated sources, isolating the effect to the six-adjacent geometry if it is physical.
8. Prediction: a fine-gauge `loopten` `σ=1` run at `n=10` will give `p(1)=0.025±0.003` (not 0.030), and a `win100` `σ=30` run `0.044±0.003`. Any genuine `N`/instrument dependence of `p` is excluded at `≲0.005`.

## 8. Theory

The attached `predict` is a stochastic ensemble (Monte-Carlo) implementation of the validated hop law `m(σ)/M` (G01-P03 table) and a per-departure, single-unit transfer `s→s+6d` at probability `p(σ)=0.0425(1−exp[−(σ/1.39)^0.67])`. It returns ensemble-mean gauges and representative noise-free gate records, and reproduces all twelve of my measured mean occupations to `≲0.1` unit (most to 0.04); it does not reproduce the six-adjacent-source deficit, which is not built into the law.
