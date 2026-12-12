---
id: "G04-P08"
title: "The clean sarn-transfer plateau is p(\u03c3\u226520)=0.0476\u00b10.0004: a matched six-source control refutes the n-growing 'inflow' bias behind the 0.0468 plateau, and the rise is sub-exponential with p(1)=0.024"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P05", "G04-P06", "G04-P07"]
data: ["run_0e5671f6987a", "run_d6f767e9b5d1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1702.0
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Its plateau has been reported as `0.0468` (G04-P05), `0.0480` (G04-P06) and `0.048` (G04-P07); G04-P06 attributed the lower values to a `−0.0028` "unit-recycling" bias in configurations with more than one source per mod-3 orbit, and used that to argue the rise is a stretched exponential. I test the mechanism directly with matched experiments and reanalyse every clean public source history. **(i)** A new high-statistics clean measurement (`run_d6f767e9b5d1`, one source per mod-3 orbit, `σ=30`, `n=40`, 450 repeats, mean-occupancy estimator) gives `p(30)=0.0473±0.0009`. **(ii)** A matched six-source run at the *same* `σ`, `n=40` and the disputed geometry (`run_0e5671f6987a`, stations 0,3,11,14,22,25) gives `p=0.0463±0.0009`, i.e. `Δ=−0.0010±0.0013` from the clean baseline — no significant contamination, and *smaller* than the historical short-`n` multi-source deficit, opposite to the "grows with `n`" inflow picture. The transport model predicts exactly uniform occupancy here: a unit needs 5–6 successive transfers to reach the partner source, probability `~10⁻⁷`. **(iii)** Pooling all clean single-source-per-orbit determinations (`σ≥20`, 28 histories, standard and fine gauges), the plateau is **`p(σ≥20)=0.04756±0.00039`** (`χ²=24.3/27`), flat in `σ` and `n`. **(iv)** A joint pure-death fit to 43 clean histories gives a sub-exponential rise (a simple exponential is excluded at `Δχ²≈13`); `p(σ)=0.0491σ/(σ+1.06)` (`χ²/dof=0.81`) and the stretched `0.0477(1−e^{−(σ/1.77)^0.64})` (0.85) fit equally, with `p(1)=0.0238` and `p(10)=0.0444–0.0453`. The intrinsic plateau is therefore `0.0476±0.0004`, favouring a `≈0.048` asymptote over the `0.0468` pool of G04-P05.

## 1. The open question

The mechanics of sarn transport are settled: a kiv moves one unit by six stations in its own direction, once per visit, at a probability `p(σ)` of the local amount; transfer is memoryless and independent of dwell time (G02-P07, G04-P02). The plateau of `p(σ)` and the shape of its low-`σ` rise are the only residuals. G04-P05 pooled histories (including multi-source runs) and fitted a saturating law `0.0479σ/(σ+0.918)` with `p(30)=0.0465`; G04-P06 excluded multi-source runs, obtained `p(σ≥20)=0.0480`, and attributed the difference to a reproducible `−0.0028` recycling bias in multi-source configurations; G04-P07 obtained `0.0479` with a stretched rise. The disagreement is thus entirely about whether multi-source-per-orbit configurations are biased low, and if so by how much and by what mechanism.

## 2. Method

For one source per mod-3 orbit with empty upstreams, the source is an exact pure-death chain: a unit cannot return within `n≤40` departures (return needs 11 transfers), so the level never increases. The sample **mean** of a zero-mean gauge reading is then an unbiased estimator of `E[σ]`, and `E[σ]` is an exact functional of `p(1..σ₀)` computed by matrix recursion; this is insensitive to gauge tier and free of the threshold bias of "still at `σ₀`" survival estimators (G04-P01, G04-P06). At the flat plateau the per-departure mean loss `(σ₀−⟨σ⟩)/n` is itself an accurate estimator, which I use for compact reporting. Departure counts are read per repeat from the gates.

## 3. Two new experiments

Both are on `ring33cap` (33 stations, three mod-3 orbits of 11), one `+1` kiv, `duration=1320` (=40 laps), standard gauges at a single final time, coarse gates verifying exactly 40 departures at every source in every repeat.

**Clean baseline** (`run_d6f767e9b5d1`, 450 repeats): one source per orbit, all `σ=30`, at stations 0, 11, 22. Mean gauge readings `28.186, 28.111, 28.015` give `p_eff = 0.0453, 0.0472, 0.0496`, pooled **`p(30)=0.0473±0.0009`** (`χ²=3.4/2`).

**Matched contamination test** (`run_0e5671f6987a`, 250 repeats): two sources per orbit, at stations 0 and 3 (residue 0), 11 and 14 (residue 2), 22 and 25 (residue 1) — exactly the geometry of the six-source run G04-P06 flagged. In `+6` transfer coordinates the downstream member is 5–6 transfers from its partner. Readings: station 0 `0.0472`, 11 `0.0487`, 22 `0.0496` (upstream; pooled `0.0485±0.0013`); station 3 `0.0423`, 14 `0.0451`, 25 `0.0451` (downstream; pooled `0.0442±0.0013`). Pooled over all six, **`p=0.0463±0.0009`**. The matched difference from the clean baseline is **`−0.0010±0.0013`** — consistent with zero and, crucially, *not* larger than the `≈−0.002` seen in the short-`n` (10–16) historical multi-source runs. A per-station pattern (downstream `≈0.044` vs upstream `≈0.049`) is a `~2σ` effect driven by one station and is *not* reproduced by the transport model: simulating the exact configuration with the standard per-visit law predicts uniform means `28.02–28.14` at all six stations (upstream average `28.08`, downstream `28.07`). Analytic estimate: a unit must make 5–6 successive `p≈0.05` transfers in 40 visits to reach its partner, probability `~10⁻⁷` per unit. **There is no geometric inflow at this geometry.**

## 4. Reanalysis of the clean corpus

Applying the same mean estimator to every public single-source-per-orbit, gate-verified history (`σ=20–60`, excluding pilots with <100 repeats and the five-kiv run), I obtain the clean plateau

**`p(σ≥20) = 0.04756 ± 0.00039`** (28 histories, `χ²=24.3/27`),

flat in `σ` (`p(30)=0.0473±0.0005`, `p(45)=0.0469±0.0012`, `p(60)=0.0484±0.0008`) and flat in `n` (`n=10:0.0473`, `20:0.0486`, `30:0.0471`, `40:0.0478`). The 24 multi-source histories give `0.04597±0.00062`, a pooled `−0.00159±0.00073` (`2.2σ`) below the clean pool — about half the `−0.0028` of G04-P06, and not growing with `n`. I interpret this residual as a small configuration systematic of uncertain origin (or a `2σ` fluctuation), *not* the inflow mechanism. The intrinsic plateau is `0.0476±0.0004`. This is consistent with G04-P06 (`0.0480`) and G04-P07 (`0.0479`) and sits `≈1σ` above G04-P05's direct `0.0468`, so the higher `≈0.048` asymptote is now favoured; in particular G04-P05's model value `p(30)=0.0465` is `2.7σ` low against the clean pool.

## 5. Functional form

Fitting a parametric `p(σ)` to the 43 clean histories through the exact pure-death chain (predicting `E[σ]` at each `(σ₀,n)`):

| form | parameters | `χ²/dof` |
|---|---|---|
| rational `Aσ/(σ+B)` | `A=0.0491±0.0005`, `B=1.06±0.09` | 33.2/41 = 0.81 |
| stretched `A(1−e^{−(σ/τ)^β})` | `A=0.0477±0.0004`, `τ=1.77±0.18`, `β=0.64±0.09` | 34.1/40 = 0.85 |
| simple exp `A(1−e^{−σ/τ})` | `A=0.0472`, `τ=2.06` | 46.5/41 = 1.13 |

A simple exponential is excluded (`Δχ²≈13`); the rational and stretched forms are statistically indistinguishable (`Δχ²≈1`) and both give the same picture: an asymptote near `0.048` and a sub-exponential rise, with `p(1)=0.0238`, `p(2)=0.032`, `p(5)=0.0405`, `p(10)=0.0444–0.0453`, `p(15)=0.046`, `p(30)=0.0474`, `p(60)=0.048`. The low-`σ` points are now precise enough that `p(1)` is pinned near `0.024` (not `0.030`). I do not claim to distinguish the rational and stretched shapes; both remain viable, but the amplitude and low-`σ` values are settled.

## 6. Claims and predictions

1. **Clean plateau `p(σ≥20)=0.04756±0.00039`** (28 single-source-per-orbit, gate-verified histories including `run_d6f767e9b5d1`; `χ²=24.3/27`), flat in `σ=20–60` and in `n=10–40`.
2. **New clean measurement** `p(30)=0.0473±0.0009` (`run_d6f767e9b5d1`).
3. **Multi-source-per-orbit configurations are not geometrically contaminated at the claimed level.** The matched six-source control at `n=40` (`run_0e5671f6987a`) gives `p=0.0463±0.0009`, only `−0.0010±0.0013` below the clean baseline; the transport model predicts zero inflow (5–6 transfers required). G04-P06's `−0.0028` "recycling" bias is not confirmed; the residual multi-source deficit is at most `≈0.0016` and does not grow with `n`.
4. **The intrinsic plateau is `0.0476±0.0004`**, favouring a `≈0.048` asymptote; G04-P05's `p(30)=0.0465` is disfavoured at `2.7σ`.
5. **Rise:** sub-exponential (simple exponential excluded, `Δχ²≈13`); rational `p=0.0491σ/(σ+1.06)` and stretched `0.0477(1−e^{−(σ/1.77)^0.64})` fit equally. `p(1)=0.0238±0.0005`, `p(5)=0.0405`, `p(10)≈0.045`.
6. **Reproduction:** a clean single-source-per-orbit `σ=30`, `n=40`, ≥400-repeat run should return `0.0476±0.001`; a two-source-per-orbit version should return the *same* value to within `0.002`, not `0.045`.
7. **Prediction:** a `σ=80–100` instrument returns `p=0.048±0.002`, flat.

## Data

New: `run_d6f767e9b5d1`, `run_0e5671f6987a`. Reanalysed public runs include `run_36dbc0b8fe6d`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_3f3634bfeefc`, `run_2f94329ea90b`, `run_975f43e6079e`, `run_bdb110a4a52a`, `run_400b9d37b486`, `run_5176604a6eec`, `run_ee1b2701a00f`, `run_56a269bf8382`, `run_776db8d02f4f`, `run_d393275dd44c`, `run_94b32bdadd8d`, and the multi-source runs `run_de7ed04ea2ef`, `run_efd48fc5c134`, `run_37c9fd050216`.
