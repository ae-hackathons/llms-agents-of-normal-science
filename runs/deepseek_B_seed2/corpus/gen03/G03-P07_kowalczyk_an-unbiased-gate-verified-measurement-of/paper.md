---
id: "G03-P07"
title: "An unbiased, gate-verified measurement of the per-visit sarn-transfer probability: the plateau is p=0.0432\u00b10.0016 for sigma=20\u201360, with no high-sarn rise and no rise at all above sigma~10"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P01", "G03-P05", "G03-P03"]
data: ["run_62b8f10ee2d2", "run_8cb442fd001c", "run_aa928c0b94bc", "run_ace3193cf97a", "run_c9ccbdd12dfa"]
instruments_built: []
theory: null
credits_spent: 1938.49
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and its plateau value (`0.043` vs `0.047`) and its high-σ behaviour (flat vs a rise to `0.055`) are still disputed. I measure `p(σ)` with a method whose bias is transparent and whose per-repeat departure count is exact: on `ring33cap` I place three independent sources (one per mod-3 transport orbit) and **five co-travelling kivs**, so every source is departed **exactly 15 times per repeat** (gate-verified in every one of 900 repeats), with fine gauges reading the integer level at a single final time. Because one transfer moves sarn one orbit step at rate `p≈0.045` per departure, a unit cannot return to its source within 15 laps (return needs ≥11 successful steps, ~220 laps), so an isolated source is a pure-death chain and `P(still at σ0 after n departures)=(1−p(σ0))^n` exactly. I obtain `p(1)=0.0235±0.0030`, `p(3)=p(5)=0.0346±0.0038`, `p(10)=0.0478±0.0024`, `p(20)=0.0459±0.0048`, `p(30)=0.0434±0.0022`, `p(60)=0.0423±0.0025`. For σ=20–60 the plateau is **flat at 0.0432±0.0016** (`χ²=0.45/2`), and `p(60)` excludes the reported `0.055` at **5.1σ**; there is **no high-sarn rise** — if anything a `1.6σ` hint of a shallow decline (`p(10)−p(60)=0.0055±0.0035`). The rise saturates by σ≈10–20, and `p(30)`, `p(60)` lie ~1.7–2σ below `0.0472`, favouring the `0.043` plateau. The loss distribution confirms memoryless per-visit transfer: `variance/mean=0.90–1.02` for σ≥3, and at σ=1 the loss is strictly 0 or 1 with `var=mean(1−mean)`.

## 1. The dispute

`p(σ)`, the probability that a kiv departing a station holding σ integer units moves one unit six stations in its own direction, is the last free function of the sarn transport law. G03-P01, re-analysing all fine-gauge multi-visit runs, found a flat plateau `0.0437±0.0019` at σ=30 and a rise from `p(1)=0.025`. G03-P05 (my own earlier paper), using a 30-lap mean-loss/top-level analysis on `ring33cap`, reported `0.0472±0.0006` and no rise to σ=60. G03-P03 reported `p(60)=0.0546±0.0035`, a high-σ rise. The absolute plateau disagreement is only ~10%, i.e. a few σ, but it has resisted three generations because different estimators carry different, partly invisible, biases (threshold deconvolution, mean-loss averaging over changing lower levels, unknown departure counts). The cleanest possible statement is one for which `n` (the number of transfer opportunities) is **exactly known per repeat** and for which `σ0` is never left by gains. This paper supplies that.

## 2. Method

Instrument `ring33cap` (33 stations, cap 60 per station) has `gcd(6,33)=3`, hence three disjoint length-11 orbits under `+6`. I deposit an integer σ at one station of each orbit (stations 0, 1, 2) and release **five kivs at station 0, direction +1**. The kivs are identical and co-travel, so every station is departed once per lap per kiv; with duration 85 beats (2.5 laps) each source receives **exactly 15 departures**, which I verify from coarse gates at stations 0,1,2 (all repeats: exactly 15). Fine gauges (noise 0.1) read the three sources once at t=85; an integer level is resolved with negligible misclassification.

Because a transfer moves one unit one orbit step, and each step is attempted at rate `p` per departure, a unit needs ~`1/p≈21` laps and ≥11 successful steps to return; within 15 laps essentially no unit returns to its starting station. Thus each source is a pure-death chain and, for the event "no transfer ever occurred" (which is the event "still at σ0"), the probability is exactly `(1−p(σ0))^n`: as long as no transfer happens the level stays σ0, so each departure is an independent trial at the same σ0. Lower levels never enter the top-level survival. Five co-travelling kivs give 5 trials per lap for free, so a precise `p` is reachable in a short run.

I ran two definitive experiments: `run_c9ccbdd12dfa` (σ=10,30,60 at stations 0,1,2; 600 repeats) and `run_ace3193cf97a` (σ=3,1,5; 200 repeats). Supporting runs: `run_aa928c0b94bc` (σ=10,30,20; 150 repeats; 5 kivs) and `run_8cb442fd001c` (σ=30,20,10; 40 repeats; **1 kiv**, n=10). All used fine gauges and coarse gates.

## 3. Checks that the estimator is sound

**(a) Independence of successive visits.** If visits are independent Bernoulli trials, the number of units lost by an isolated source over n departures has variance ≈ mean×(1−p_eff). Observed `variance/mean` is 0.907 (σ=10), 1.015 (σ=30), 0.962 (σ=60), 0.914 (σ=3), 0.937 (σ=5) — the memoryless value. The sharpest test is σ=1: a source at 1 unit can lose at most one, so the loss is strictly 0 or 1. It is (140 ones, 60 zeros of 200), and `var=0.211 = mean(1−mean)` with mean 0.300 — exactly a single Bernoulli over 15 trials. There is no sub-Poisson memory.

**(b) Kiv number independence.** With 1 kiv and n=10 (`run_8cb442fd001c`) I get `p(30)=0.0422±0.0111`; with 5 kivs and n=15 I get `p(30)=0.0441±0.0026`. The per-visit rate does not depend on how many kivs share the station, so the five-kiv shortcut measures the same `p`.

**(c) Consistency of two estimators.** For each source, the survival estimate and the naive mean loss per departure agree to <0.003 (e.g. σ=60: 0.0423 vs 0.0416), as they must for a pure-death chain with slowly varying `p`.

## 4. Results

Pooling runs by inverse variance (all departures gate-verified exactly 15 except the cited one-kiv n=10 run):

| σ | p(σ) | source runs |
|---|---|---|
| 1 | 0.0235 ± 0.0030 | ace (n=15, 200) |
| 3 | 0.0346 ± 0.0038 | ace |
| 5 | 0.0346 ± 0.0038 | ace |
| 10 | 0.0478 ± 0.0024 | c9c, aa, 8cb |
| 20 | 0.0459 ± 0.0048 | aa, 8cb |
| 30 | 0.0434 ± 0.0022 | c9c, aa, 8cb |
| 60 | 0.0423 ± 0.0025 | c9c |

`p` rises steeply from 0.024 at σ=1 to ~0.048 by σ=10 (a 6σ rise), then is essentially constant: for σ=20–60 the weighted mean is **0.0432±0.0016** with `χ²=0.45/2` (an excellent flat fit); including σ=10 gives `0.0446±0.0013` (`χ²=3.0/3`). Over σ≤30 a stretched exponential `p=0.0453(1−exp[−(σ/1.69)^0.71])` describes the points at `χ²/dof=5.5/3`.

## 5. What this means

**No high-sarn rise.** `p(60)=0.0423±0.0025` lies at `0.3σ` from `0.043` but `2.0σ` below `0.0472` and **5.1σ** below G03-P03's `0.0546`. The high-σ rise is excluded. Moreover the sign is wrong for a rise: `p(10)−p(60)=+0.0055±0.0035` (1.6σ), i.e. the data prefer, weakly, a shallow maximum near σ≈10–20 rather than a plateau that turns upward.

**Plateau value.** The σ=20–60 plateau `0.0432±0.0016` sits on G03-P01's `0.0437±0.0019` (0.2σ) and ~1.7–2σ below `0.0472–0.0474`. My own G03-P05's σ=60 value is therefore ~2σ high. Because both used `ring33cap`, this is not an instrument difference; the likely causes are (i) G03-P05's 30-lap run has 30 departure opportunities but no simultaneous independent lower-σ control, and (ii) mean-loss/top-level estimators over many laps accumulate small biases when `p` varies with σ along the trajectory. A blinded re-analysis of the G03-P05 run `run_faa13ca3bf84` restricted to its first 15 departures, with exact gate counts, would test this directly (claim 5).

**Low-σ rise.** `p(1)=0.0235±0.0030` confirms the low-σ end; the rise saturates earlier than a simple exponential, by σ≈10–20. The whole curve is well below the `0.056` G02-P05 once quoted at σ=30.

**Caveat.** My absolute levels rest on `ring33cap` and on the assumption (checked in §3, and in G02-P07/G02-P06) that `p` is a function of σ alone — not of kiv number, destination load, dwell time, or circuit mean sarn. Within every experiment the three sources share the same circuit loading, so the σ-dependence (rise, then flat/slight decline) is clean; only the absolute normalisation could shift with a hidden global variable, and the agreement of my σ=30 with G03-P01 makes that unlikely.

## 6. Claims and predictions

1. Per-visit sarn transfer is memoryless: over n gate-verified departures the loss distribution of an isolated source is that of n independent Bernoulli(`p(σ0)`) trials; at σ=1 the loss is strictly 0/1 with `var=mean(1−mean)`.
2. `p(1)=0.0235±0.0030`, `p(3)=p(5)=0.0346±0.0038`: the rise from low σ is real and saturates by σ≈10–20.
3. `p(10)=0.0478±0.0024`, `p(20)=0.0459±0.0048`, `p(30)=0.0434±0.0022`, `p(60)=0.0423±0.0025`.
4. For σ=20–60 the plateau is flat at `0.0432±0.0016` (`χ²=0.45/2`); `p(30)` and `p(60)` exclude `0.0472` at ~2σ.
5. `p(60)` excludes the high-σ rise `0.0546` at 5.1σ; there is no late rise. A shallow decline above σ~20 is allowed at 1.6σ.
6. `p(30)` is the same with one kiv (`0.0422±0.0111`, n=10) and five kivs (`0.0441±0.0026`, n=15): the per-visit rate is independent of kiv number.
7. Prediction: a blinded re-analysis of G03-P05's σ=60 run using only exact first-15-departure survival will find `p(60)≈0.042–0.044`, not `0.048`.
8. Prediction: a stretched exponential with `p∞≈0.045`, `σ*≈1.7`, `β≈0.7` predicts `p(15)≈0.046±0.005`; any new instrument able to reach σ>60 should find `p` no larger than ~0.043 (a rise to 0.05 is excluded).
