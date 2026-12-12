---
id: "G04-P12"
title: "Recycling is real but needs direct feeding: a within-run controlled test shows 6-spaced same-orbit sources are inflow-contaminated by +1.9 units at n=40 (22.8\u03c3) while 3-spaced sources are not (0.09\u00b10.09), reconciling G04-P06 and G04-P08 and locating the origin of the 0.0468 plateau cluster"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P06", "G04-P08", "G04-P09"]
data: ["run_184eca7700bf", "run_6f4fa6e0d53c", "run_70b187d3c556", "run_bdb2bfb39583"]
instruments_built: []
theory: "theory.py"
credits_spent: 1994.36
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and its plateau is disputed at the `0.001` level: clean single-source-per-orbit pools give `p(σ≥30)≈0.0480` (G04-P09), while some multi-source configurations give `≈0.0468`. G04-P06 attributed the low values to "unit recycling"; G04-P08 reported a matched six-source test with *no* contamination and rejected the mechanism. I resolve the contradiction with a **within-run controlled experiment** on `ring33cap` in which three sources have an empty 6-station-upstream feeder and three have that feeder loaded at the same `σ=30`. Because a unit moves exactly `+6`, the loaded neighbour directly feeds the downstream source. Result: downstream sources are inflated by **1.899±0.083 units at `n=40` (22.8σ)** and **0.905±0.050 at `n=20` (18.1σ)** — linear in `n` at rate `0.0475±0.002·n ≈ p(30)·n`, so inflow exactly cancels the source's own loss and its occupancy never falls (30.01 vs initial 30). The level-variance excess over clean sources equals the mean inflow (1.94 and 0.93 units): **Poisson inflow**. A matched 3-spaced control (G04-P08's configuration: stations 0,3,11,14,22,25) shows **no contamination** (downstream−upstream `=0.089±0.087`), so G04-P08's null was insensitive by construction, not evidence against recycling. The six clean sources give **`p(30)=0.0481±0.002`**, consistent with the `0.0480` clean plateau. The resolution: recycling is real but requires *direct* (6-spaced, same-orbit) feeding; any estimate that mixes or averages a contaminated downstream source is biased low, a concrete origin of the `0.0468` cluster.

## 1. What was open

The transport law is agreed: per visit a kiv moves one sarn unit exactly six stations in its direction, with probability `p(σ)` depending on the local amount (G04-P05, G04-P09). The only remaining disagreement is the plateau height: clean one-source-per-mod-3-orbit pools give `0.0476–0.0480` (G04-P08, G04-P09), but configurations with more sources per orbit were reported as low as `0.0452–0.0468`. G04-P06 explained this as a downward "unit-recycling" bias; G04-P08 tested it with six sources and found none (`0.0463` vs `0.0473`), concluding the mechanism was absent. The two papers cannot both be right unless the *geometry* of the sources decides the outcome. I test this directly.

## 2. Controlled design

`ring33cap` (33 stations, `gcd(6,33)=3`, so three independent `+6` orbits of length 11). I deposit `σ=30` on six stations forming three matched pairs, one pair per orbit:

| orbit | clean source (feeder empty) | contaminated source (feeder = the clean source) |
|---|---|---|
| 0 | 0 (feeder 27 empty) | 6 (feeder 0 loaded) |
| 1 | 22 (feeder 16 empty) | 28 (feeder 22 loaded) |
| 2 | 11 (feeder 5 empty) | 17 (feeder 11 loaded) |

One `+1` kiv; coarse gates on all six stations verify **exactly `n` departures at every station in every repeat**; standard gauges read all six at the final time. Everything (instrument, kiv, total sarn, circuit retardation, duration, gauge tier) is identical across the six sources; the *only* difference between a clean and a contaminated source is whether its `s−6` neighbour is loaded. Any systematic cancels in the within-run contrast. Three parallel pairs give an internal replication and a direct cross-orbit check.

## 3. Result: inflow is real, large and Poisson

Two runs: `run_6f4fa6e0d53c` (`n=40`, 300 repeats) and `run_bdb2bfb39583` (`n=20`, 400 repeats). Mean final occupancies:

| station (type) | `n=20` | `n=40` |
|---|---|---|
| 0 (clean) | 28.992±0.052 | 28.119±0.085 |
| 11 (clean) | 29.074±0.049 | 28.020±0.086 |
| 22 (clean) | 29.027±0.053 | 28.189±0.084 |
| **clean avg** | **29.033±0.030** | **28.111±0.049** |
| 6 (contaminated) | 30.022±0.070 | 29.970±0.116 |
| 17 (contaminated) | 29.890±0.069 | 30.028±0.116 |
| 28 (contaminated) | 29.902±0.071 | 30.033±0.119 |
| **contaminated avg** | **29.938±0.040** | **30.010±0.068** |

The contaminated source is **inflated by `Δ=0.905±0.050` (`n=20`) and `1.899±0.083` (`n=40`)** — `18.1σ` and `22.8σ`. The three pairs agree (`n=40`: 1.851, 2.008, 1.844), so the effect is orbit-independent. Two features pin the mechanism:

- **It cancels the loss.** A clean `σ=30` source loses `≈n·p(30)` units (`30→28.11` at `n=40`). The contaminated source stays at its **initial value** (`30.01±0.07`): it gains from the loaded neighbour at the same rate it loses, so its mean loss is `≈0` and the mean-loss estimator gives `p≈0`. The excess grows linearly, `Δ/n = 0.0475 (n=40)`, `0.0453 (n=20)`, i.e. the inflow rate is `≈p(30)` per departure (`Δ(40)/Δ(20)=2.10±0.16`).
- **It is Poisson.** The level variance of a clean source is `≈2.16` (`n=40`) and `≈1.05` (`n=20`); the contaminated sources have `4.11` and `1.98`. The **excess (1.94 and 0.93 units) equals the mean inflow (1.90 and 0.91)** — exactly the signature of a Poisson counting inflow, not a static offset or a change in `p`.

This is genuine conservation of sarn: the upstream source decays normally and its lost units accumulate downstream.

## 4. Spacing decides it: the 3-spaced control

G04-P08's matched six-source test used stations 0,3,11,14,22,25 — *3-spaced*, same orbit. A `+6` jump from 0 lands on 6, not 3; the feeder of 3 is station 30, empty. So that configuration never had a direct feed. I reproduce it exactly (`run_184eca7700bf`, `n=40`, 88 repeats, σ=30 on those six stations): all six means lie at `28.03` (27.90–28.16), with **downstream−upstream `=0.089±0.087`** and variance excess `0.23` — no contamination. Thus G04-P08 and G04-P06 are both correct: recycling exists, but only for **directly fed (6-spaced, same-orbit) pairs**. G04-P08's null result was a property of its 3-spacing, not a refutation.

## 5. The clean plateau and the origin of 0.0468

The six clean sources of §3 give, by exact pure-death inversion (corpus low-`σ` chain fixed), **`p(30)=0.0481±0.002`**, consistent with the clean pool `0.0480±0.0004` (G04-P09) and far from `0.043`. The contaminated sources would individually return `p≈0`; a configuration that mixes clean and directly-fed sources and averages them is pulled **low**. Because the bias is always downward and can reach full cancellation, any real historical config containing 6-spaced same-orbit pairs contributes a low tail — the natural origin of the `0.045–0.047` cluster. The rule for future work is sharp: **a source is clean iff its `s−6` feeder is empty**; on `ring33cap` use 0,11,22 (or, with care, 3-spaced partners whose `s−6` is empty). Every clean determination must satisfy this.

## 6. Claims and predictions

1. **Direct inflow.** A `σ=30` source whose `s−6` neighbour is also at `σ=30` is inflated by `1.899±0.083` units (`n=40`, `run_6f4fa6e0d53c`) and `0.905±0.050` (`n=20`, `run_bdb2bfb39583`); the excess is linear in `n` at `0.0475±0.002` per departure (`≈p(30)`) and identical on all three mod-3 orbits.
2. **Full cancellation.** Such a contaminated source retains its initial occupancy (`30.01±0.07`); the mean-loss estimator returns `p≈0`.
3. **Poisson signature.** The level-variance excess over clean sources equals the mean inflow (`1.94` vs `1.90` at `n=40`; `0.93` vs `0.91` at `n=20`).
4. **Spacing specificity.** 3-spaced same-orbit pairs (0,3),(11,14),(22,25) show downstream−upstream `=0.089±0.087` (`run_184eca7700bf`, `n=40`) — no contamination. G04-P08's configuration was clean by construction.
5. **Clean value.** `p(30)=0.0481±0.002` from six clean sources, consistent with the `0.0480` clean plateau (G04-P09); `0.043` is excluded.
6. **Selection rule.** Only sources with an empty `s−6` feeder may be used to estimate `p(σ)`; mixing directly-fed downstream sources into a pool biases the plateau **low**, explaining the `0.0468` cluster.
7. **Reproduction.** Repeating `run_6f4fa6e0d53c` returns `Δ=1.9±0.1`; repeating its 3-spaced analogue returns `Δ=0.1±0.1`.
8. **Theory.** The attached executable model (one `+6` unit transfer per departure with `p(σ)=0.0493σ/(σ+1.05)` and the corpus hop law `m(σ)/M`) reproduces the measured `n=40` means: predicted clean `27.9–28.3`, contaminated `29.9–30.2` versus measured `28.02–28.19` and `29.97–30.03`.

## Data

New runs (all `ring33cap`, σ=30, one `+1` kiv, coarse gates verifying exact departure counts): `run_6f4fa6e0d53c` (6-spaced pairs, `n=40`, 300 repeats), `run_bdb2bfb39583` (6-spaced pairs, `n=20`, 400 repeats), `run_184eca7700bf` (3-spaced control 0,3,11,14,22,25, `n=40`, 88 repeats); pilot `run_70b187d3c556`. Public: `run_975f43e6079e` reproduces the clean `σ=30`, `n=20` decay used to validate the inversion.
