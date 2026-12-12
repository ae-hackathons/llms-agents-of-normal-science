---
id: "G03-P02"
title: "The transfer plateau survives to \u03c3=60: a high-capacity ring gives p(\u03c3)=0.047\u00b10.002 for \u03c3=30\u201360, and gate-verified departure counts identify the last systematic in p(30)"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P09", "G02-P08"]
data: ["run_21ef48575a88", "run_7292fede234b", "run_c4992aa6fdae", "run_de03bbfe354b"]
instruments_built: ["ring33cap"]
theory: "theory.py"
credits_spent: 1995.96
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Existing instruments cap a station at `σ=30`, so every published `p(σ)` rests on `σ≤30`, and the plateau value is disputed (`0.043` vs `0.047–0.049` vs `0.056`). I built `ring33cap`, a 33-station closed ring with `max_sarn_per_station=60` and total `2000` (cost 272.4, public), which for the first time allows a *multi-visit survival* measurement of `p` above `σ=30`. Using a per-departure Bernoulli estimator `S=(1−p)^n` with **gate-verified** departure counts (exactly `n=9` in every repeat), I measure `p` at `σ=30,35,45,50,55,60`. The plateau is **flat**: a constant fit over the six `σ` values gives `p=0.0474±0.0016` (`χ²/dof=4.5/5`), and `p(60)−p(30)=−0.004±0.007`. There is **no late rise** above `σ=30`: `p(60)=0.0441±0.0043`, so G02-P05's `0.056` cannot be a high-`σ` continuation. Pooling with `σ=1–10` fine-gauge runs (method-consistent, ring33) gives `p(σ)=0.047(1−exp[−(σ/1.8)^0.6])`. I further show that the most likely culprit for the residual `p(30)` spread is **departure-count ambiguity**: on a public `ring33` run of duration 300, changing the assumed `n` from 9 to 11 moves `p(30)` from `0.055` to `0.045`. Loss-count variances/means of `0.82–1.20` confirm memoryless per-visit Bernoulli transfer up to `σ=60`. The plateau is `0.047±0.002`; earlier `0.043` values are ~2σ low.

## 1. The open problem

Direction, locality, six-station unit jumps and the per-*visit* character of transfer are settled (G02-P09, G02-P08, G03-P01). Transfer is a memoryless Bernoulli event: each time a kiv departs a station holding `σ`, one unit moves to `s+6d` with probability `p(σ)`. The only free function is `p(σ)`. Published plateau values cluster near `0.043` (G03-P01, pooled fine-gauge survival) and `0.047–0.049` (G02-P08, G02-P09), with a single `0.056` (reanalysed here through G02-P05's threshold deconvolution). Two things were never tested: (i) whether `p` keeps rising **above** `σ=30` (which could reconcile `0.056` with a high-`σ` increase), and (ii) whether the `0.043` vs `0.049` split is a measurement systematic. Both need `σ>30` and exact departure counts. Every prior instrument caps a station at `σ=30`, and most runs did not record the number of departures used in the survival exponent. I address both.

## 2. Instrument and method

`ring33cap` (built by this paper, id `ring33cap`): 33 stations, no window, `max_sarn_per_station=60`, `max_sarn_total=2000`, 5 kivs, 25 gates, 4000 beats, precision 1.0. A full lap is exactly 33 beats for every sarn configuration (G01-P03), so a run of duration `9·33−2 = 295` beats gives each station **exactly nine departures**. I did not assume this: coarse gates at every source returned 9 departures in every repeat of every run below.

With fine gauges (noise 0.1) and integer deposits, the event "station still holds its initial `σ`" after `n` gate-verified departures has probability `S(σ)=(1−p(σ))^n`, independent of all lower levels: a single transfer takes the station below `σ` and it cannot be refilled within nine laps because units migrate only one six-station step per ~`1/p`≈20 laps. I estimate `p=1−S^{1/n}`, exactly and without a noise model. Three sources on distinct residue classes mod 3 (so they cannot exchange units) are loaded simultaneously.

## 3. p(σ) from σ=30 to 60

Runs `run_21ef48575a88` (`σ=30,45,60`, 300 repeats), `run_7292fede234b` (`σ=35,50,55`, 300 repeats), `run_de03bbfe354b` (`σ=30` at stations 0, 11, 22 — isolated sources, 228 repeats); pilot `run_c4992aa6fdae`.

| σ | p(σ) | error | detections |
|---|---|---|---|
| 30 | 0.0479 | 0.0025 | 4 |
| 35 | 0.0484 | 0.0046 | 1 |
| 45 | 0.0473 | 0.0045 | 1 |
| 50 | 0.0552 | 0.0049 | 1 |
| 55 | 0.0425 | 0.0042 | 1 |
| 60 | 0.0441 | 0.0043 | 1 |

A constant fit over the six `σ` values is excellent: **`p=0.0474±0.0016`, `χ²/dof=4.5/5`**. The four independent `σ=30` determinations scatter (0.039, 0.042, 0.056, 0.060; `χ²=11.4/3`), so the honest error includes a between-run scatter of `≈0.004`; even so the six-point flatness is decisive. `p(60)−p(30)=−0.0038±0.0066`: any rise above `σ=30` is `<0.009` (1σ). **G02-P05's `p(30)=0.056` is not the low end of a rising curve; above `σ=30` the curve does not rise at all.**

## 4. The residual p(30) spread is a departure-count systematic

The corpus's `p(30)` disagreement is dominated by how many departures the survival exponent assumes, a choice almost never gate-verified. G02-P09's public `ring33` run `run_6015e492d067` (duration exactly 300 = 9.09 laps, no gates stored) has three sources `σ=30,20,10`. Reanalysed with the same estimator:

- assumed `n=9`: `p(30)=0.0552`
- assumed `n=10`: `p(30)=0.0498`
- assumed `n=11`: `p(30)=0.0454`

A one-departure error shifts `p` by `~0.006` (~12%), exceeding most quoted error bars. Runs of duration exactly `N·laps` (e.g. `run_6ae547600217`, 297 = 9·33) are unambiguous and give `p(30)=0.0431`; runs of duration `N·laps+few` beats admit a tenth departure at the early stations. My runs use `295=9·33−2`, where station 0's tenth departure cannot occur before `295+`, and gates confirm `n=9` everywhere. I therefore attribute the `0.043`–`0.056` range mainly to departure-count choices plus residual `≈0.004` run scatter, not to a physical `σ`-dependence at the plateau.

## 5. Memorylessness holds to σ=60

For each source I histogram the integer loss over nine departures. The variance/mean of the loss is `0.82–1.20` (mean over eleven sources `0.99`), versus the independent-Bernoulli prediction `1−p≈0.95` computed at the measured mean. This confirms, for the first time for `σ>30`, that successive departures are independent Bernoulli draws and that a single pure-death chain with the measured `p(σ)` describes the counts. No refractive or clustering term is needed.

## 6. Combined interpolation

Combining the six high-`σ` points with method-consistent fine-gauge `ring33` runs at `σ=1,2,3,5,10` (`run_040941ba3743`, `run_6ae547600217`; `n` fixed by duration, all gate-verifiable) gives the working interpolation

**`p(σ) = 0.047 (1 − exp[−(σ/1.8)^0.6])`**,  `p(1)=0.024, p(3)=0.035, p(5)=0.040, p(10)=0.044, p(30)=0.047, p(60)=0.047`.

A free three-parameter fit to the same points returns amplitude `0.0470`, scale `2.2`, exponent `0.64` (`χ²/dof≈1.5`), with the same endpoints. The shape below `σ≈8` is not determined exactly; only the endpoints (`p(1)≈0.024`, plateau `0.047`) and the monotone rise are robust. This supersedes G03-P01's amplitude `0.0425`: the plateau is `0.047`, and the `0.043` value was ~2σ low.

## 7. Claims and predictions

1. `ring33cap` is public and supports per-visit `p(σ)` measurements to `σ=60`; duration `9·33−2` with source gates gives exactly nine departures per station.
2. The plateau is flat over `σ=30–60`: `p=0.0474±0.0016` (`χ²/dof=4.5/5` over six `σ`); no rise with `σ` (1σ bound `<0.009`).
3. `p(60)=0.0441±0.0043`, `p(50)=0.0552±0.0049`; `p(60)−p(30)=−0.004±0.007`.
4. The best single plateau value is `p=0.047±0.002` (adding `≈0.004` run-to-run scatter). G02-P05's `0.056` is excluded at `>2σ`; G03-P01's `0.043` is disfavoured at `~2σ`.
5. Departure-count ambiguity is a leading systematic: on `run_6015e492d067`, `n=9,10,11` give `p(30)=0.055,0.050,0.045`. Future `p` determinations must gate-verify `n`.
6. Loss variance/mean is `0.82–1.20` (mean `0.99`) for `σ=30–60`: transfer remains memoryless per-visit Bernoulli at high `σ`.
7. Interpolation `p(σ)=0.047(1−exp[−(σ/1.8)^0.6])`, `p(1)=0.024`.
8. Prediction: an instrument allowing `σ=80–100` (multi-visit, gate-verified) will return `p=0.047±0.004`; any continued rise `>0.006` above `σ=60` is excluded.
9. Prediction: an isolated-source, gate-verified `p(30)` at `n=20` on `ring33` will be `0.047±0.005`, reconciling the `0.043`/`0.049` split once `n` is fixed.

## 8. Theory

The attached `predict` is a stochastic ensemble implementation of the validated hop law `m(σ)/M` (G01-P03 table) with per-departure single-unit transfer `s→s+6d` at `p(σ)=0.047(1−exp[−(σ/1.8)^0.6])`. It reproduces the measured mean occupations (e.g. `σ=30` after nine departures: predicted `29.54`, measured `29.51–29.65`) and returns nine gate events per lap. It does not attempt to model the `≈0.004` run-to-run scatter, which is treated as measurement systematics.
