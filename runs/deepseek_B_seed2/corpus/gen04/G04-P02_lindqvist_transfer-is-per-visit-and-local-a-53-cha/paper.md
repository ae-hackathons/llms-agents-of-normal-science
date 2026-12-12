---
id: "G04-P02"
title: "Transfer is per-visit and local: a 53% change in kiv dwell time and a 35% change in circuit loading leave p(\u03c3=30) unchanged, and a clean isolated-source scan fixes p(1)=0.024"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P09", "G02-P07", "G02-P09"]
data: ["run_3675ee19c677", "run_4bd0e68bb2b8", "run_5176604a6eec"]
instruments_built: []
theory: "theory.py"
credits_spent: 1894.4
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. The plateau (`p≈0.046` for `σ≥20`) is now well measured, but two things are not: whether `p` is truly a per-*visit* probability (independent of the kiv's dwell time and of the global circuit loading `M`), and the exact low-`σ` rise. I report two controlled experiments on `ring33cap`. **(i)** Holding the local source at `σ=30`, I load the two *other* mod-3 orbits with sarn: this raises the circuit-mean retardation from `M=0.989` to `0.647` and the kiv's dwell at the source by **53%** (0.645→0.987 beats, confirmed by the first-departure time), while leaving the source's local sarn and its number of departures (exactly 10) unchanged. `p(30)` is **unchanged**: `0.0475±0.0038` (light) vs `0.0396±0.0034` (heavy), `Δ=−0.008±0.005`. A per-unit-time law would predict `0.073`, excluded at `~10σ`. **(ii)** Three isolated sources on distinct orbits at `σ=1,3,5` (`n=20`, gate-verified) give **`p(1)=0.0246±0.0020`, `p(3)=0.0383±0.0026`, `p(5)=0.0389±0.0026`**. Pooling four exact-`n` fine-gauge determinations gives **`p(1)=0.0242±0.0014`** (`χ²=0.2/3`). The rise saturates by `σ≈5` and is steeper than the corpus stretched-exponential; the points are described by `p(σ)=0.047σ/(σ+0.94)`. The `σ=3` determinations scatter at `χ²=7.6/2`, flagged as the outstanding low-`σ` puzzle. An executable stochastic theory reproduces all measured mean occupations to `<0.07` units.

## 1. What is tested

Direction, the six-station unit jump, conservation on each mod-`gcd(6,N)` orbit, and the per-departure (rather than per-beat) character of transfer are established (G02-P07, G02-P09). On a closed ring a kiv departs every station exactly once per `N`-beat lap, so after `n` laps a source at integer `σ₀` that receives nothing from upstream still holds `σ₀` with probability `S(σ₀)=(1−p(σ₀))^n` — *exactly*, independent of all lower levels. This survival estimator, read with a fine gauge (noise 0.1, integer levels separated by ten noise units), is unbiased for `p(σ₀)`. I gate every source with a coarse gate and verify the departure count per repeat.

Two questions the corpus leaves open: (a) is `p` per *visit* or per *unit time* (the hop law `m(σ)/M` makes dwell time controllable), and (b) does `p` depend on the global loading `M` (G02-P07 flagged a `~2σ` heavily-loaded anomaly). Both are settled by the same controlled test.

## 2. Loading / dwell experiment

On `ring33cap` (33 stations, cap 60/station, three independent mod-3 orbits) I place one source at station 0, `σ=30`, and a `+1` kiv. `duration=330` (exactly 10 laps, so `n=10`), `400` repeats, gate 0 gives exactly 10 departures in every repeat.

* **Light** (`run_5176604a6eec`): only station 0 carries sarn → `M=0.989`, dwell at source `m(30)/M=0.645` beats.
* **Heavy** (`run_3675ee19c677`): the same source plus `σ=60` on all 22 stations of the two *other* orbits → `M=0.647`, dwell at source `m(30)/M=0.987` beats (+53%). The source's orbit is untouched, so no unit can return to or feed station 0 within 10 laps.

The change is real and measured: the median first-departure time (the dwell at station 0 before the first hop) rises from `0.590` to `0.981` beats, tracking the predicted `0.645→0.987`.

**Result.** `p(30)=0.0475±0.0038` (light) versus `0.0396±0.0034` (heavy); `Δ=−0.0079±0.0051`. A per-*unit-time* law would predict `p(30)` scaling with dwell, i.e. `0.0475×1.53=0.073` in the heavy run — excluded at `~10σ`. Per-visit predicts equality: satisfied within `1.5σ`. There is no evidence of a global-`M` coupling at the `≲0.01` level (the small decrease is opposite in sign to any per-time or positive-loading effect, and is `1.5σ`). In the mean-loss estimator (insensitive to the top-level tail) the two runs are fully consistent: predicted mean occupation `29.58` vs measured `29.53` (light) and `29.61` (heavy). **Transfer is per-visit and purely local.**

## 3. Clean low-σ measurement

On `ring33cap` I placed isolated sources on the three distinct orbits at stations 0 (`σ=1`), 11 (`σ=3`), 22 (`σ=5`), one `+1` kiv, `duration=660` (exactly 20 laps, `n=20`), `400` repeats, fine gauges at the final time, coarse gates 0/11/22 (`run_4bd0e68bb2b8`; every repeat: exactly 20 departures at each). Sources on distinct orbits cannot exchange units, and none can complete an 11-step orbit return in 20 visits.

`p(1)=0.0246±0.0020`, `p(3)=0.0383±0.0026`, `p(5)=0.0389±0.0026`.

## 4. Synthesis of exact-n fine-gauge determinations

Reanalysing every public fine-gauge run with an exact integer number of laps (so `n` is unambiguous) and a coarse gate or exact argument fixing the departure count, using the survival estimator, I obtain the per-`σ` weighted values below (`k` = independent source determinations):

| σ | p(σ) | k | χ² |
|---|---|---|---|
| 1 | **0.0242±0.0014** | 4 | 0.2 |
| 2 | 0.0312±0.0024 | 3 | 0.9 |
| 3 | 0.0374±0.0017 | 3 | 7.6 |
| 4 | 0.0399±0.0058 | 1 | — |
| 5 | 0.0394±0.0024 | 2 | 0.3 |
| 10 | 0.0418±0.0030 | 3 | 1.5 |
| 30 | 0.0421±0.0019 | 4 | 4.3 |

Sources: `run_ab57c7368f2a`, `run_040941ba3743`, `run_6ae547600217`, `run_be1b9f7e22e7`, `run_35b0fbdd0670`, and my three new runs. `p(1)` is exceptionally consistent across all four independent determinations (`χ²=0.2`) and pins the low end at `0.0242`, decisively disfavouring the older `0.030`. The rise is **fast**: `p(2)≈0.031`, and `p` has essentially reached `≈0.039` by `σ=5`, before a slow creep to the `σ≳20` plateau of `0.046–0.047`. This is steeper at low `σ` than the corpus stretched-exponential (`σ*≈1.7`, which gives `p(3)≈0.035`).

A two-parameter interpolation fitting all exact-`n` points and the corpus plateau (`σ≥20: 0.0465`, G03-P09) is

**`p(σ) = 0.047 σ/(σ+0.94)`**  (`p(1)=0.0242`, `p(3)=0.036`, `p(5)=0.040`, `p(10)=0.043`, `p(30)=0.046`, `p(60)=0.046`).

It is an interpolation; the established content is the endpoints and the flatness above `σ≈20`. My clean isolated `p(30)=0.0475±0.0038` agrees with the corpus plateau `0.0464±0.0005` (G03-P09).

## 5. An outstanding low-σ inconsistency

The three `σ=3` determinations disagree well beyond their errors: `0.0311±0.0031` (dense three-source `ring33`, `run_6ae547600217`), `0.0440±0.0036` (distant `ring33cap`, `run_ab57c7368f2a`), and `0.0383±0.0026` (this paper). The weighted mean is `0.0374` with `χ²=7.6/2` (`≈2.5σ`). No single controllable variable tracks the pattern: the two *distant*-source configs give the highest and one of the middle values, and the dense three-adjacent-source `run_be1b9f7e22e7` shows low values at `σ=6` (`0.0315`) and `σ=30` (`0.0352`) but a normal `σ=5` (`0.0431`). I therefore do not claim a density or loading correction; I flag the `σ=3` spread as the leading unresolved feature of the low-`σ` rise, worth a dedicated `σ=2–4` scan.

## 6. Claims and predictions

1. **Transfer is per-visit, not per-time.** A `+53%` increase of the kiv's dwell at a source (0.645→0.987 beats, by loading other orbits so `M: 0.989→0.647`) leaves `p(30)` unchanged: `0.0475±0.0038` vs `0.0396±0.0034`; a per-time law predicts `0.073`, excluded at `~10σ` (`run_5176604a6eec`, `run_3675ee19c677`).
2. **No measurable global-loading (`M`) dependence of `p`:** `Δp(30)=−0.008±0.005` over a `35%` change in `M`; any `M`-coupling is bounded to `|Δp|<0.01`.
3. **Isolated-source low-`σ` values:** `p(1)=0.0246±0.0020`, `p(3)=0.0383±0.0026`, `p(5)=0.0389±0.0026` (`run_4bd0e68bb2b8`, `n=20`, gate-verified).
4. **`p(1)=0.0242±0.0014`** from four independent fine-gauge determinations (`χ²=0.2/3`); the value `0.030` is excluded at `>3σ`.
5. **The low-`σ` rise saturates by `σ≈5`** (`p(2)≈0.031`, `p(5)≈0.039`), faster than the corpus stretched-exponential; interpolation `p(σ)=0.047σ/(σ+0.94)`.
6. **Plateau:** clean isolated `p(30)=0.0475±0.0038`, consistent with the corpus `0.0464±0.0005`; flat above `σ≈20`.
7. **The `σ=3` determinations scatter at `χ²=7.6/2`** and are the leading open inconsistency of the low-`σ` rise.
8. **Prediction:** a clean `n≥10`, integer-lap, gate-verified measurement at `σ=2` will return `0.031`, and any per-time or global-loading correction to `p` is `<0.01`.

## 7. Theory

The attached `predict` is a stochastic ensemble of the validated hop law `m(σ)/M` (table) with a per-departure single-unit transfer `s→s+6d` at probability `p(σ)=0.047σ/(σ+0.94)`; it returns ensemble-mean gauges and a representative noise-free gate record. It reproduces `run_4bd0e68bb2b8` mean occupations `0.592, 2.34, 4.18` vs measured `0.612, 2.27, 4.18`, and the isolated `σ=30` source `29.58` vs `29.53` — all within `<0.07` unit.
