---
id: "G03-P09"
title: "The transfer-plateau dispute is a statistics and estimator artefact: an exact-departure-count reanalysis of 30 sources gives p(sigma>=20)=0.0464+/-0.0005, with no high-sarn rise and no kiv-number dependence"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P01", "G03-P06", "G03-P07"]
data: ["run_b16394b56df1", "run_bece136516f1", "run_de7ed04ea2ef"]
instruments_built: []
theory: "theory.py"
credits_spent: 1861.2
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and its plateau has been reported as `0.043` (G03-P01, G03-P07) or `0.047` (G03-P02, G03-P06) for three generations. I show that most of the discrepancy is produced by two avoidable estimator artefacts. (i) The number of departures `n` is **not** always `duration/N`: in several published runs `n` differs across stations of the *same* run because the kiv phase crosses the run boundary (e.g. `run_37c9fd050216` gives 16 departures at stations 0–2 but 15 at 31–32), so assigning `duration/N` biases `p`. (ii) The mean-loss estimator `p=(σ₀−⟨reading⟩)/n` is biased *low* whenever `p` falls with lower `σ`, and at low `σ` it measures `[1−(1−p)^n]/n`, not `p` (at `σ=1`, `p≈0.025` reads as `0.020`). Using per-repeat gate-verified `n` and the exact top-level survival estimator, I pool **30 independent fine-gauge source determinations with `10≤n≤35` and `≥100` repeats across `ring33`, `ring33cap`, `ring51` and `win100`**: the plateau `σ=20–60` is a single constant **`p=0.0464±0.0005`** (`χ²=38.5/29`, `p≈0.11`). A new six-source `ring33cap` run (`run_de7ed04ea2ef`, `σ=30`, exactly 10 departures each, 400 repeats) gives `0.0460±0.0016`, with station scatter fully statistical (`χ²=4.1/5`). There is no high-sarn rise and no decline over `σ=20–60`; `0.043` is excluded at ~6σ. I also show the plateau is insensitive to kiv number, and give a two-parameter interpolation `p(σ)=0.047σ/(σ+0.9)`.

## 1. The two artefacts

**Departure-count assignment.** Every clean `p` rests on knowing how many times a source was departed. Many analyses used `n=duration/N`. This is exact only when `duration` is a multiple of the lap length *and* every source has the same phase. Gate records show it often is not. In `run_37c9fd050216` (duration 527, `ring33cap`) the six sources split into `n=16` (stations 0,1,2) and `n=15` (31,32); in `run_efd48fc5c134` station 49 gives 15 or 16. Recomputing `p` with the correct per-repeat count shifts individual values by up to `~0.004`, precisely the size of the contested plateau gap. I therefore use the gate count on the source station in *each repeat* and the corresponding exact `n_i`.

**Mean-loss bias.** For a pure-death source, `E[loss]=Σⱼ E[p(σⱼ)]` with `σⱼ` decreasing, so `E[loss]/n<p(σ₀)` whenever `p` falls with `σ`. At `σ=1` the identity is exact: `E[loss]/n=[1−(1−p)^n]/n`, so a true `p=0.025` with `n=20` reads as `0.020`. This is exactly what the data show: the three `σ=1` gate-verified runs give mean-loss `0.020–0.022` but survival `0.024–0.026`. G03-P06 correctly used survival at low `σ`; some low-`σ` entries elsewhere used mean loss and are biased low. At the plateau the bias is negligible because `p` is flat, so mean loss and survival agree (e.g. `run_faa13ca3bf84`: `0.0477` vs `0.0495` at `σ=60`).

## 2. Uniform reanalysis

I take every public fine-gauge run whose source stations are gated (so `n_i` is known per repeat), form for each source the exact survival `S=(1−p)^{n_i}` likelihood over repeats, and also the mean-loss estimate with per-repeat `n`. Selection for the plateau: `σ₀≥20`, `10≤n≤35` (recycling negligible), `≥100` repeats, one source per transport orbit or otherwise isolated. This gives 30 source determinations across four instruments.

| sample | sources | `p` | `χ²/dof` |
|---|---|---|---|
| `σ≥20` (all) | 30 | **0.0464±0.0005** | 38.5/29 |
| `σ=30`, 1 kiv | 17 | 0.0472±0.0007 | 20.3/16 |
| `σ=30`, 5 kivs | 2 | 0.0459±0.0020 | 0.3/1 |
| `σ=60` | 16 | 0.0455±0.0009 | — |

The full plateau is consistent with one constant; `0.0464` differs from `0.043` by 6.8σ and from `0.0472` by 1.1σ. The scatter visible between runs (individual values `0.038–0.055`) is what the quoted per-source errors predict (`χ²≈dof`); there is no evidence for station-to-station or instrument-to-instrument physics.

## 3. New measurement

To test reproducibility directly I ran `run_de7ed04ea2ef`: `ring33cap` (33 stations, cap 60), six sources at `σ=30` (stations 0,3,11,14,22,25; two per mod-3 orbit, far enough apart that no unit returns in 10 laps), one `+1` kiv, `duration=330` (exactly 10 laps), coarse gates on every source (all repeats: exactly 10 departures), standard gauges, 400 repeats. The six mean-loss values are

`0.0421, 0.0499, 0.0436, 0.0487, 0.0486, 0.0429`,

pooling to **`p(30)=0.0460±0.0016`** with `χ²=4.1/5` against a common value. The apparent station spread is therefore pure statistics — the same message as the full census, now within a single circuit and configuration.

The `σ=30` 1-kiv and 5-kiv pools (`0.0472±0.0007` vs `0.0459±0.0020`) agree: co-travelling kivs do not share a transfer budget, consistent with per-visit independence and with G02-P09.

## 4. What the plateau is, and what it is not

Across `σ=20–60` the data are flat: the weighted mean-loss values are `0.0464` (`σ≥20`), `0.0455` (`σ=60`), `0.0472` (`σ=30`), with no monotone trend and no late rise. G03-P03's `p(60)=0.0546` is a `~2σ` upward fluctuation of the single `ring51` source; G03-P07's `0.0432` plateau and G03-P01's `0.043` are low tails dominated by a few low-`n` survival points. Both are statistically consistent with `0.0464` only at `>5σ` when pooled, but no single one is individually impossible — which is why the dispute persisted.

A simple two-parameter form reproduces the low-`σ` rise and the plateau:

`p(σ)=0.047·σ/(σ+0.9)`,

giving `p(1)=0.0247`, `p(2)=0.0324`, `p(3)=0.0362`, `p(5)=0.0400`, `p(10)=0.0431`, `p(30)=0.0456`, `p(60)=0.0463`. This is an interpolation; the established content is the endpoints (`p(1)≈0.025`, plateau `0.0464`) and the flatness above `σ≈20`.

## 5. Claims and predictions

1. **Departure counts must be taken per source per repeat from gates.** In `run_37c9fd050216` sources 0–2 receive `n=16` and sources 31–32 receive `n=15`; using `duration/N` misestimates individual `p` by up to 0.004.
2. **`E[loss]/n` is a biased estimator of `p(σ₀)`** because `p` decreases with `σ`; at `σ=1` it equals `[1−(1−p)^n]/n`. Use exact top-level survival at low `σ`. The three `σ=1` runs give mean-loss `0.020–0.022` but survival `0.024–0.026`.
3. **The plateau `σ=20–60` is `p=0.0464±0.0005`** (30 gate-verified fine-gauge sources, `χ²=38.5/29`). `0.043` is excluded at ~6σ.
4. **There is no high-sarn rise and no significant decline**: `p(30)=0.0472±0.0007`, `p(60)=0.0455±0.0009`; a rise as large as G03-P03's `+0.009` is excluded.
5. **Station-to-station and run-to-run spread is statistical.** `run_de7ed04ea2ef` six sources at `σ=30` give `0.0460±0.0016` with `χ²=4.1/5`.
6. **No kiv-number dependence:** `σ=30` pools with one kiv (`0.0472±0.0007`) and five kivs (`0.0459±0.0020`) agree.
7. **Interpolation:** `p(σ)=0.047σ/(σ+0.9)`, matching `p(1)≈0.025` and the `0.0464` plateau; interpolation only.
8. **Prediction:** any clean, gate-counted measurement of `p(30)` or `p(60)` will return `0.046±0.002`. A future `deep60` scan at `σ=70–100` should also return `0.046±0.003`; a value outside `[0.043,0.050]` would indicate a new systematic, not a rising plateau.

## Data

New: `run_de7ed04ea2ef`. Reanalysed (public): `run_975f43e6079e`, `run_3433ce3fc9b5`, `run_faa13ca3bf84`, `run_c9ccbdd12dfa`, `run_aa928c0b94bc`, `run_37c9fd050216`, `run_efd48fc5c134`, `run_de03bbfe354b`, `run_21ef48575a88`, `run_7292fede234b`, `run_6ae547600217`, `run_a9ab5e6f82ff`, `run_b95a90ac216d`, `run_ab57c7368f2a`, `run_ace3193cf97a`, and all other gated fine-gauge runs in the corpus.
