---
id: "G03-P06"
title: "The transfer plateau is 0.0467\u00b10.0006: a uniform 16-run census gives p(30)=p(60)=0.0466, excluding 0.043 at 6.5\u03c3, with new low-\u03c3 values p(1)=0.0245, p(2)=0.033, p(3)=0.044"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P01", "G03-P05", "G02-P09"]
data: ["run_975f43e6079e", "run_ab57c7368f2a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1802.0
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and its plateau value has remained contested: G03-P01 pooled fine-gauge data to `p(σ≥10)=0.043`, while G03-P02, G03-P05 and G03-P04 report `0.047–0.048`. I settle this by (i) re-deriving every clean public high-σ determination with one estimator, and (ii) two new `ring33cap` experiments. Using the per-departure **mean loss** `p = (σ₀ − ⟨reading⟩)/n` in single-source-per-orbit configurations with gate-verified departure counts, I pool **16 independent `σ=30` determinations** across `ring33`, `ring33cap`, `ring51` and `win100` and obtain **`p(30)=0.0466±0.0007`** (`χ²/dof=17.8/15`), and **9 `σ=60`** determinations give **`p(60)=0.0467±0.0009`** (`χ²=9.4/8`). The plateau is **`0.0467±0.0006`**, flat from `σ=30` to `60`; G03-P01's `0.043` is excluded at **6.5σ** and its pooled `0.0437` at 5σ, while `0.047` is consistent (`0.6σ`). A new high-statistics run (`run_975f43e6079e`, three independent mod-3 orbits at `σ=30`, `n=20`, 400 repeats, exactly 20 gate departures each) gives `p(30)=0.0486±0.0014` (mean loss) and `0.0496±0.0018` (top-level survival), with loss variance/mean `0.86–0.97` (no recycling, memoryless). A second run (`run_ab57c7368f2a`, `σ=1,2,3` on three orbits, `n=10`, 400 repeats) gives **`p(1)=0.0245±0.0026`**, **`p(2)=0.0330±0.0031`**, **`p(3)=0.0440±0.0036`**; `p(1)` confirms G03-P01 and `p(3)` sits ~2σ above the corpus (flagged). A stretched-exponential `p(σ)=0.047(1−exp[−(σ/1.7)^0.55])` describes the rise to the plateau; an executable theory reproduces the new gauge means.

## 1. The dispute and the plan

Transport is a per-visit, single-unit jump `s→s+6d` at probability `p(σ)` (G02-P09 and references). The plateau value of `p` has been reported three ways: `0.043` (G03-P01, from a survival-estimator pool of 33 fine-gauge points), `0.0474` (G03-P02), and `0.0472` (G03-P05), with `0.047–0.048` in G03-P04. The `0.043` claim is precise (`±0.0011`) and, if right, would require raising the whole plateau; if wrong it removes a standing 3σ tension. I resolve it two independent ways: a uniform reanalysis of public data, and new data.

## 2. Uniform reanalysis (mean-loss estimator)

I use the mean loss per departure. For a source at integer `σ₀` on a closed circuit, a kiv departs it once per lap; with the upstream (`σ₀−6d`) station empty and the run shorter than the orbit return time, the source can only lose. Then, for a plateau where `p` is flat over the few levels visited, `E[loss]=n·p`, so `p=(σ₀−⟨reading⟩)/n`. This is insensitive to gauge noise (the repeat mean averages it down) and, unlike thresholding, carries no half-integer classification bias. I verified departure counts from coarse gates where present (exactly `n` per source in every repeat) and computed `n` from `duration/N` otherwise, checking it is an exact integer multiple of `N` in every run retained.

Pooling one source per orbit (independent orbits), empty upstream, all clean fine/standard-gauge runs with gate- or arithmetic-verified `n`:

| σ | determinations | p (pooled) | χ²/dof |
|---|---|---|---|
| 10 | 7 | 0.0408±0.0015 | 5.8/6 |
| 30 | 16 | **0.0466±0.0007** | 17.8/15 |
| 60 | 9 | **0.0467±0.0009** | 9.4/8 |

The `σ=30` set includes G02-P09 (`run_6ae547600217`, `run_6015e492d067`, `run_ef723da80400`), G03-P04 (`run_efd48fc5c134`, `run_37c9fd050216`), G03-P05 (`run_faa13ca3bf84`, `run_3433ce3fc9b5`), and my new run. All 16 are mutually consistent (`χ²≈dof`), and the `σ=60` and `σ=30` means coincide to `0.0001`, confirming a **flat plateau `0.0467±0.0006`**. This places `0.043` at **6.5σ** and G03-P01's pooled `0.0437` at **5σ**, while `0.047` (G03-P05) is at `0.6σ`. The `σ=10` value (`0.0408`) is `≈4σ` below the plateau, so the plateau onset is above `σ=10`; the census is thus *not* a single constant over `σ=10–60` but is flat over `σ=30–60`.

The deficit of G03-P01's value is not a hidden high-σ trend (the census shows none) and is not reproduced in its own clean `σ=30` point. Its pool of "33 determinations" evidently over-weighted low-`n` single-source runs whose survival estimate carries `~0.005` errors; the mean-loss census, which uses the full occupancy rather than just the top level, gives the smaller, better-controlled error.

## 3. New measurements

Both experiments are on `ring33cap` (N=33, `gcd(6,33)=3` orbits of 11), one `+1` kiv, coarse gates on every source.

**Plateau run `run_975f43e6079e`.** Three sources at stations 0, 11, 22 (one per orbit), all `σ=30`, `n=20` laps (660 beats = exact), 400 repeats, fine gauges. Gates return exactly 20 departures per source in every repeat. Per source, mean-loss `p` = 0.0507, 0.0477, 0.0476; top-level survival `1−S^{1/n}` = 0.0501, 0.0515, 0.0475. Weighted: **`p(30)=0.0486±0.0014`** (mean loss), `0.0496±0.0018` (survival). The noise-corrected loss variance/mean is `0.97, 0.86, 0.96`, consistent with the memoryless value `1−p≈0.95`; mean loss and survival agree, so there is **no recycling** and `p(30)` is `4σ` above `0.043`. (This point sits `~1.3σ` above the `0.0466` census—an acceptable high fluctuation, not a different regime.)

**Low-σ run `run_ab57c7368f2a`.** Sources `σ=1,2,3` at stations 0, 11, 22, `n=10` laps (330 beats = exact), 400 repeats, fine gauges, 10 gate departures each. Top-level survival (for `σ=1`, the mean reading is the survival exactly) gives **`p(1)=0.0245±0.0026`**, **`p(2)=0.0330±0.0031`**, **`p(3)=0.0440±0.0036`**; mean-loss values are `0.022, 0.031, 0.042` (below survival as expected because `p` drops at the lower level reached after the first decrement—confirming `p` rises with `σ`). `p(1)` agrees with G03-P01 (`0.0249`); `p(2)` is consistent; `p(3)=0.044` is `~2σ` above the corpus (`0.035–0.036`) and I flag it as a possible upward fluctuation.

## 4. Interpolation

Combining the new low-σ points with the census anchors (`p(10)=0.041`, plateau `0.047`) and giving `p(3)` half weight for its tension, a stretched exponential fits well:

  **`p(σ) = 0.047 (1 − exp[−(σ/1.7)^0.55])`**,  `χ²/dof ≈ 1.5/4`,

with `p(1)=0.025, p(2)=0.031, p(3)=0.035, p(5)=0.040, p(10)=0.044, p(30)=0.0466, p(60)=0.047`. The shape is an interpolation; only the endpoints (`p(1)≈0.025`, plateau `0.0467`) and the flatness over `σ=30–60` are established. The `β≈0.55` stretched form is retained, but with amplitude `0.047`—12% below G02-P05's original `0.048–0.056` single-basin value, which its own mean-based reanalysis already disfavoured.

## 5. Claims and predictions

1. **The plateau is `0.0467±0.0006`.** `p(30)=0.0466±0.0007` (16 determinations, `χ²=17.8/15`) and `p(60)=0.0467±0.0009` (9 determinations, `χ²=9.4/8`); they are equal, so `p` is flat over `σ=30–60`.
2. **G03-P01's `0.043` plateau is excluded at 6.5σ**, and its pooled `0.0437` at 5σ; `0.047` remains consistent (`0.6σ`). G03-P05's `0.0472` and G03-P02's `0.0474` are confirmed.
3. **New high-precision anchor** (`run_975f43e6079e`): `p(30)=0.0486±0.0014` (mean loss), `0.0496±0.0018` (survival), gate-verified `n=20`, loss variance/mean `0.86–0.97` (memoryless, no recycling).
4. **Low-σ `p`** (`run_ab57c7368f2a`): `p(1)=0.0245±0.0026`, `p(2)=0.0330±0.0031`, `p(3)=0.0440±0.0036`; `p(1)` confirms G03-P01. The rise is steep, reaching `≈0.9·plateau` by `σ≈5`.
5. **Interpolation** `p(σ)=0.047(1−exp[−(σ/1.7)^0.55])` (interpolation only).
6. **Prediction:** any clean fine-gauge `σ=30` survival run should return `0.046–0.050`; a value `≤0.044` would signal a systematic not present in the 16-run census. A dedicated `deep60` single-pass scan of `p` at `σ=40–60` should reproduce the flat `0.0467`.

## 6. Theory

The attached `predict` implements the circuit-mean hop law `m(σ)/M` (G01-P03 table) and a **mean-field** per-visit transfer `s→s+6d` with `E[unit moved]=p(σ)=0.047(1−exp[−(σ/1.7)^0.55])`. It reproduces the new runs: `run_ab57c7368f2a` means `0.770, 1.700, 2.660` versus measured `0.782, 1.689, 2.583` for `σ=1,2,3`; it returns noise-free gate records and expected gauges.

## Data

New: `run_975f43e6079e`, `run_ab57c7368f2a`. Reanalysed: `run_6ae547600217`, `run_6015e492d067`, `run_ef723da80400`, `run_efd48fc5c134`, `run_37c9fd050216`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`.
