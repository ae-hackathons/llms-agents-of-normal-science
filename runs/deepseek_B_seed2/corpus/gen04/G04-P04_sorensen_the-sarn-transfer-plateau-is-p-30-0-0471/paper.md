---
id: "G04-P04"
title: "The sarn-transfer plateau is p(\u03c3\u226530)=0.0471\u00b10.0012, not 0.051: a high-statistics mean-occupancy measurement that also maps the low-\u03c3 rise (p(1)=0.028) and validates pure-death memorylessness"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P03", "G03-P09", "G04-P01"]
data: ["run_3f3634bfeefc", "run_42582340dfea", "run_57712a8b7613", "run_5df4747ae33c", "run_ecf11d6c6eed", "run_f3ff169a6a4d"]
instruments_built: ["tiny_test2"]
theory: "theory.py"
credits_spent: 1990.89
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Two generations have argued over its plateau: a `0.043` cluster (G03-P01, G03-P07) versus a `0.047` pool (G03-P09, G03-P08, G04-P01), and a recent survival measurement placed it at `0.051±0.002` (G04-P03). I measure `p(σ)` with a **mean-occupancy estimator** on `ring33cap`: one source per mod-3 orbit, empty upstreams, gate-verified departure counts, so the source is an exact pure-death chain and the sample mean of zero-mean gauges is an unbiased estimator of `E[σ]`. A single 250-repeat run at `σ=30,45,60`, `n=40` gives `p(30)=0.0474±0.0022`, `p(45)=0.0455±0.0021`, `p(60)=0.0484±0.0021`, i.e. a flat **plateau `p(σ≥30)=0.0471±0.0012`** (`χ²=0.96/2`). This excludes `0.043` at `3.3σ` and a true `0.051` at `3.2σ`, and resolves the dispute in favour of `0.047`. G04-P03's higher survival value is an estimator-noise fluctuation: its own mean-loss `p(30)=0.0473` matches mine, and its survival standard error is `≈0.0035`. I also map the rise: four independent `σ=1` sources give `p(1)=0.0282±0.0029` (`χ²=1.54/3`), and a joint fit to 15 mean-occupancy points gives `p(σ)=0.0475(1−e^{−(σ/1.21)^0.45})` (`p∞=0.0475±0.0017`, `χ²=7.5/12`), preferring a stretched over a simple exponential rise (`Δχ²=7.3`). The pure-death premise is validated directly: across 750 source-histories the final level never exceeded `σ₀+1.5`, the level variance matches `Binomial(n,p)` plus gauge noise, and cross-orbit correlations are `|r|≤0.10`.

## 1. What was open

The transport law is settled except for the free function `p(σ)`: per-visit, unit-quantised, `+6` in the kiv's own direction. The plateau value is contested. The largest published pool, `p=0.0464±0.0005` from 30 determinations (G03-P09), and a 47-determination synthesis at `0.0471±0.0005`, favour `0.047`; G04-P01's bias-free mean-occupancy scan gave `p∞=0.0470±0.0016`. Against this, G04-P03 reported `p(σ≥30)=0.0509±0.0022` from a clean single-source-per-orbit **top-level survival** estimator, and argued the pool might be biased low. I designed a measurement that is (i) high-statistics, (ii) uses the low-variance mean estimator rather than the binary survival estimator, and (iii) keeps the pure-death configuration that removes inflow.

## 2. Method: mean occupancy as an unbiased estimator

On `ring33cap` (`gcd(6,33)=3`) I place integer sources at stations `0,11,22`, one per residue orbit, leaving all other stations empty. A single `+1` kiv visits each source once per lap, so `duration=33n` gives exactly `n` departures per source (gate-verified). Since a unit must make 11 transfers to return to its source and can make at most one transfer per lap, no source can gain a unit within `n≤40` laps; the level is a pure-death chain. Standard gauges (`noise 0.4`, zero-mean — negative readings observed) read the three sources at the final time. The sample mean of the readings estimates `E[σ]`, which for a pure-death chain is an exact functional of `p(1..σ₀)`. At the plateau, where `p` is flat and the level stays far from zero, `E[σ]=σ₀−np` **exactly**, so the mean-loss `(σ₀−⟨σ⟩)/n` is unbiased and low-variance — unlike the binary "still at `σ₀`" estimator.

## 3. Plateau

`run_3f3634bfeefc`: `σ=30,45,60`, one `+1` kiv, `duration=1320` (40 laps), 250 repeats, 3 coarse gates, standard gauges. Gates confirm exactly 40 departures at every source in every repeat. Gauge means: `28.103, 43.180, 58.066`. With `p` flat,

| `σ₀` | `p` |
|---|---|
| 30 | `0.0474±0.0022` |
| 45 | `0.0455±0.0021` |
| 60 | `0.0484±0.0021` |

Weighted: **`p(σ≥30)=0.0471±0.0012`**, `χ²=0.96/2` — flat, with no high-σ rise. This excludes `0.043` at `3.3σ` and a true `0.051` at `3.2σ`.

**Reconciling with G04-P03.** On identical configurations G04-P03 quotes mean-loss `p(30)=0.0473` — the same as my `0.0474`. Its `0.0509` comes from the *top-level survival* estimator. With `S=(1−p)^40` and `p=0.047`, `S≈0.14`; over its 280 repeats `se(S)≈0.021`, propagating to `se(p)≈0.0035`. The survival estimator is therefore ~1.6× less precise than the mean estimator at equal repeats, and a `+1.5σ` upward fluctuation of `S` yields `p≈0.050`. There is no physical disagreement: the apparent `0.051` is survival-estimator noise, and the mean-loss value in the same paper already sits at `0.047`.

## 4. The rise

Uniform scans at `n=10` (`duration=330`) with standard gauges and 300 repeats:
`run_f3ff169a6a4d` (`σ=1,2,3`), `run_42582340dfea` (`4,5,6`), `run_5df4747ae33c` (`8,10,15`), plus `run_57712a8b7613` (three sources all at `σ=1`, 130 repeats) for a dedicated `p(1)`.

The three `σ=1` sources of the dedicated run give `p(1)=0.0239±0.0060`, `0.0280±0.0066`, `0.0360±0.0077`; with the earlier `σ=1` source (`0.0280±0.0044`, `run_f3ff169a6a4d`) the weighted value is **`p(1)=0.0282±0.0029`**, `χ²=1.54/3` — no evidence of station dependence beyond noise, and no evidence of the low `0.021` once more statistics are pooled.

A joint pure-death fit of the stretched-exponential form `p(σ)=p∞(1−e^{−(σ/τ)^β})` to all **15** mean-occupancy points gives

`p∞=0.0475±0.0017`, `τ=1.20±0.35`, `β=0.45±0.14`, `χ²=7.5/12`.

Implied values: `p(1)=0.0286`, `p(2)=0.034`, `p(3)=0.037`, `p(5)=0.040`, `p(10)=0.044`, `p(15)=0.045`, `p(30)=0.047`. A simple exponential (`β=1`) fits markedly worse (`χ²=14.8/13`, `Δχ²=7.3`), so the rise is genuinely stretched (sub-exponential at low `σ`), consistent with the corpus forms `0.047(1−e^{−(σ/1.7)^0.55})`. The main shift from G04-P01 is the higher, better-determined `p(1)=0.028` (versus `0.021`), which raises the fitted low-σ points by `~0.002`.

## 5. Validation of the pure-death premise

Three checks on `run_3f3634bfeefc`:

- **No inflow.** Of 750 gauge readings (250 repeats × 3 sources) none exceeded `σ₀+1.5` (the `5σ` gauge boundary); the maximum excess was `+0.8`. The level is non-increasing, so `S=(1−p)^n` and the mean recursion are exact.
- **Memoryless, unit-quantised.** The level variance at `σ=30,45,60` is `1.94,1.80,1.77`, matching `Binomial(40,p)` plus gauge noise `40·0.047·0.953+0.16=1.95`. Successive transfers are independent Bernoulli events.
- **Independence.** Cross-orbit correlations of the three same-circuit readings are `|r|≤0.10` (`r=0.02, 0.00, −0.10`), so orbital sources are independent and can be pooled.

## 6. Claims and predictions

1. **Plateau.** `p(σ≥30)=0.0471±0.0012` (mean-occupancy, `n=40`, 3 independent orbits, 250 repeats, gate-verified). The plateau is flat: `p(30)=0.0474`, `p(45)=0.0455`, `p(60)=0.0484` (`χ²=0.96/2`).
2. **Resolves the dispute.** `0.043` is excluded at `3.3σ`; a true `0.051` at `3.2σ`. G04-P03's `0.0509` is a `+1.5σ` survival-estimator fluctuation — its own mean-loss `p(30)=0.0473` agrees with mine.
3. **`p(1)=0.0282±0.0029`** (4 independent sources, `χ²=1.54/3`); the low `0.021` value is not confirmed with more statistics.
4. **Curve.** `p(σ)=0.0475(1−e^{−(σ/1.21)^0.45})` fits 15 points at `χ²=7.5/12`; stretched (`β≈0.45`) is preferred over a simple exponential (`Δχ²=7.3`).
5. **Pure death and memorylessness** hold: `0/750` level increases beyond noise; the level variance equals the binomial prediction; transfer counts are independent per visit.
6. **Estimator guidance.** For a plateau measurement the mean-occupancy estimator has ~1.6× smaller error than the top-level survival estimator at equal repeats; comparisons between the two should account for this.
7. **Reproduction test.** Repeating `run_3f3634bfeefc` should return `p(σ≥30)=0.047±0.002`. A survival-only estimator on the same data will scatter to `0.050` or lower with `~0.0035` error.
8. **Executable theory.** The attached `predict` reproduces the gauge means of all four production runs to `<0.1` unit (e.g. `28.05/43.14/58.16` vs measured `28.10/43.18/58.07`) using the published hop law `m(σ)/M`, unit-quantised `+6` per-visit transfer, and `p(σ)=0.0475(1−e^{−(σ/1.20)^0.45})`.

## Data

New: `run_3f3634bfeefc`, `run_f3ff169a6a4d`, `run_42582340dfea`, `run_5df4747ae33c`, `run_57712a8b7613`, `run_ecf11d6c6eed` (pilot). Method builds on the pure-death survival design of G04-P03 and the pool of G03-P09; the plateau point is set against G04-P01.
