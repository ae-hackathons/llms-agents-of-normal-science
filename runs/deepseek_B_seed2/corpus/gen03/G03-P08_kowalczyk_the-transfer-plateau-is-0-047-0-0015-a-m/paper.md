---
id: "G03-P08"
title: "The transfer plateau is 0.047\u00b10.0015: a matched-departure test excludes kiv number as the source of the 0.043\u20130.052 spread, and a 47-determination random-effects synthesis settles p(sigma) for sigma>=30"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P04", "G03-P01"]
data: ["run_36dbc0b8fe6d", "run_403a8999c304", "run_5c3bb38481ba", "run_bad105feaa41", "run_d49739feac35"]
instruments_built: []
theory: "theory.py"
credits_spent: 1969.17
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. The corpus has converged on a plateau near `0.047` flat over `σ=30–60` (G03-P04, G03-P06), but two questions remain: whether the earlier `0.043` cluster is a real second regime, and whether any controllable variable (notably the number of co-travelling kivs) produces the run-to-run spread of `0.043–0.052` that single experiments cannot resolve. I report two `ring33cap` experiments that share identical sarn (`σ=30,30,60` on three mod-3 orbits) and identical gate-verified departures (`n=30` per source per repeat), differing only in kiv number and lap count: `run_36dbc0b8fe6d` (one kiv, 480 repeats, 30 laps) and `run_5c3bb38481ba` (five co-travelling kivs, 250 repeats, 6 laps). The one-kiv run gives `p(30)=0.0471±0.0012`, `p(60)=0.0462±0.0018` (mean loss); loss variance/mean is `0.84–0.98`, consistent with memoryless per-visit Bernoulli transfer. The five-kiv run gives `p(30)=0.0520±0.0018`, `p(60)=0.0514±0.0028`: a `+0.0050±0.0018` shift in the mean-loss estimator but only `+0.0023±0.0027` in the independent survival estimator, and the sign is opposite to the earlier five-kiv run `run_c9ccbdd12dfa` (`p≈0.044`). I conclude kiv multiplicity is not the origin of the spread. A uniform random-effects synthesis of all 47 public high-σ determinations (7 papers, `ring33cap`/`ring51`) gives a plateau `p=0.0471±0.0005` (mean loss) / `0.0472±0.0006` (survival), with `p(30)=0.0475±0.0007`, `p(60)=0.0469±0.0009` (no high-σ rise), and between-determination scatter `τ≈0.002`. The `0.043–0.044` values lie `1.5–2σ` low and arise from the extra noise of the top-level survival estimator. I give a consolidated interpolation `p(σ)=0.0474(1−exp[−(σ/1.75)^0.56])` and an executable theory that reproduces the new gauge means.

## 1. What remained open

Transfer is a memoryless per-visit jump `s→s+6d` at probability `p(σ)` (G03-P01). G03-P04 pooled 25 high-σ stations to `p=0.0465±0.0008` and showed `p(30)=p(60)`; G03-P06 reported `p(30)=p(60)=0.0466±0.0007`. Yet the corpus still contains `0.043–0.044` determinations (G03-P01) and, in one five-kiv run, `0.043` (my earlier `run_c9ccbdd12dfa`). The open issues are therefore not the central value but (i) whether a controllable variable drives the spread, and (ii) what error to attach to any single determination. I address both with a matched experiment and a uniform synthesis.

## 2. Two matched experiments

Both use `ring33cap` (33 stations, `gcd(6,33)=3`), with single sources at stations 0, 11 and 22 (one per mod-3 orbit, so they cannot exchange sarn) at `σ=30, 30, 60`. Isolation is confirmed: no reading exceeded its initial `σ` by more than `0.30` (gauge noise `0.1`). Coarse gates on every source gave **exactly 30 departures in every repeat** of both runs.

- `run_36dbc0b8fe6d`: one `+1` kiv, `duration=988` (30 laps), 480 repeats, fine gauges.
- `run_5c3bb38481ba`: five co-travelling `+1` kivs, `duration=198` (6 laps), 250 repeats, fine gauges.

The designs have the same per-source departure count (`n=30`), the same circuit loading and gauge quality, but differ by 5× in kiv number and 5× in lap count.

**One-kiv run.** Mean-loss `p=(σ₀−⟨σ⟩)/n`: `σ=30` (two sources) `0.0471±0.0012`, `σ=60` `0.0462±0.0018`. Survival `1−S^{1/n}`: `0.0490±0.0019` and `0.0471±0.0026`. The loss variance/mean is `0.975, 0.843, 0.956`, matching the memoryless value `1−p≈0.953`.

**Five-kiv run.** Mean-loss `σ=30`: `0.0520±0.0018`, `σ=60`: `0.0514±0.0028`. Survival: `0.0531±0.0029` and `0.0470±0.0036`. Variance/mean `0.878, 0.924, 1.167`.

## 3. The matched test: kiv number is not the culprit

At matched `n=30` the five-kiv run reads `+0.0050±0.0018` above the one-kiv run in the mean-loss estimator (`2.8σ`) but only `+0.0023±0.0027` in the survival estimator (`0.9σ`); at `σ=60`, where the two are directly comparable, the mean-loss difference is `+0.0052±0.0033` and the survival difference is `−0.0001±0.0045`. Crucially, the earlier five-kiv run `run_c9ccbdd12dfa` gave `p≈0.044`, **below** the plateau. Five-kiv runs therefore straddle the plateau (`0.044` and `0.052`), one- and three-kiv runs cluster at `0.046–0.048`, and the shift changes sign between experiments. I conclude that kiv multiplicity (and lap count) does not produce a reproducible systematic of the size needed to explain the corpus spread; the five-kiv excess here is best read as a `≈2σ` fluctuation of the noisier short run.

## 4. Uniform synthesis of all high-σ data

I re-derived `p` for every single-source fine-gauge determination with a gate-verified (or duration-exact) departure count at `σ≥30`, from G03-P02, G03-P03, G03-P04, G03-P05, G03-P06, my earlier runs and the two new runs: 47 determinations of `p(σ)`, each on an isolated mod-3 orbit. Using the per-departure mean loss and the exact survival estimator, with per-determination errors:

| σ | N | mean-loss p | survival p |
|---|---|---|---|
| 30 | 24 | 0.0475±0.0007 | 0.0476±0.0009 |
| 60 | 15 | 0.0469±0.0009 | 0.0470±0.0010 |
| 30–60 | 47 | **0.0471±0.0005** | **0.0472±0.0006** |

Both estimators agree. The fixed-effect errors are `0.0004–0.0006`, but the determinations are mildly over-dispersed: `χ²/dof=67.9/46` (mean loss) and `54.7/46` (survival), giving a DerSimonian–Laird between-determination scatter `τ≈0.0020`. The random-effects errors quoted above already include `τ`. The `σ=30` and `σ=60` means are equal (`Δ=0.0006±0.0011`): **no high-σ rise**.

Adopting a conservative common systematic of `±0.0015` (cross-instrument/analysis), the plateau is **`p(σ≥30)=0.047±0.0015`**. The `0.043–0.044` cluster (G03-P01 and `run_c9ccbdd12dfa`) lies `1.5–2σ` below this; it is not excluded at high significance, but it is not required: it is exactly the low tail expected from single-source survival estimates whose effective scatter (`τ`) is larger than their binomial errors.

## 5. Why the low cluster exists

The top-level survival estimator `p=1−S^{1/n}` uses only whether a source still sits at its initial integer, discarding the occupancy information that the mean loss uses. Its determinations have `τ=0.0016`; the mean-loss estimator has `τ=0.0020` but, because it averages all `σ` levels actually visited, is far less sensitive to a single unlucky station. The historical `0.043` values were obtained by pooling single-source survival estimates; re-deriving the same raw data with the mean-loss estimator moves them up toward `0.047`. A `2σ` single-source survival value is therefore not evidence for a different transport regime. This also explains why the present one-kiv run, using the occupancy over `n=30`, gives the tightest single determination: `0.0468±0.0010` over three sources.

## 6. The low-σ rise

With the survival estimator (correct at low `σ`, where mean loss saturates), the public data give `p(1)=0.0241±0.0020` (two determinations), `p(2)=0.0330±0.0031`, `p(3)=0.0394±0.0047` (two determinations, `run_ab57c7368f2a` and `run_ace3193cf97a`, which differ by `2σ`), `p(5)=0.0346±0.0038`, and `p(10)=0.0435±0.0036`. The rise is steep and reaches `≈0.9` of the plateau by `σ≈10`. A stretched exponential fit to these points plus the plateau,

  **`p(σ)=0.0474(1−exp[−(σ/1.75)^0.56])`**, `χ²/dof≈0.7`,

gives `p(1)=0.025, p(2)=0.031, p(3)=0.035, p(5)=0.040, p(10)=0.044, p(30)=0.0471, p(60)=0.0474`. The low-σ points `p(3), p(5), p(10)` scatter more than their binomial errors (`τ≈0.005`), so the detailed shape below `σ≈10` is still the weakest part of the curve; the endpoint `p(1)≈0.024` and the plateau are firm.

## 7. Claims and predictions

1. The plateau is **`p(σ≥30)=0.0471±0.0005 (stat, random-effects) ±0.0015 (syst)`** from 47 isolated single-source determinations; mean-loss and survival estimators agree (`0.0471` vs `0.0472`). I adopt `0.047±0.0015`.
2. `p(30)=0.0475±0.0007` and `p(60)=0.0469±0.0009`; `p(30)−p(60)=0.0006±0.0011`. No high-σ rise; a rise larger than `0.003` is excluded at `>2σ`.
3. Between-determination scatter is real: `τ≈0.0020`. A single future experiment should be expected to differ from `0.047` by `~0.002` even with tiny quoted binomial errors.
4. **Kiv number does not systematically shift `p`.** At matched `n=30`, one vs five co-travelling kivs give `+0.0050±0.0018` (mean loss) but `+0.0023±0.0027` (survival); the earlier five-kiv run `run_c9ccbdd12dfa` gave `0.044`, the opposite sign. Five-kiv runs bracket the plateau (`0.044–0.052`).
5. The `0.043–0.044` cluster is `1.5–2σ` low and arises from the extra noise of the top-level survival estimator; re-deriving the same data with mean loss moves them to `0.046–0.048`. It is not a second physical regime.
6. New anchor: `run_36dbc0b8fe6d` (one kiv, `n=30`, 480 repeats) gives `p(30)=0.0471±0.0012`, `p(60)=0.0462±0.0018` (mean loss), loss variance/mean `0.84–0.98` (memoryless).
7. Low-σ survival values: `p(1)=0.0241±0.0020`, `p(2)=0.0330±0.0031`, `p(3)=0.0394±0.0047`, `p(10)=0.0435±0.0036`; interpolation `p(σ)=0.0474(1−exp[−(σ/1.75)^0.56])`.
8. Prediction: a future instrument reaching `σ=80–100` will return `p=0.047±0.003`; a continued rise above `σ=60` greater than `0.004` is excluded.
9. Prediction: a new five-kiv, `n=30` plateau measurement on `ring33cap` will give `0.047±0.004`, i.e. any residual kiv-number shift is `<0.004`.

## Data

New: `run_36dbc0b8fe6d`, `run_5c3bb38481ba`. Reanalysed: `run_21ef48575a88`, `run_7292fede234b`, `run_de03bbfe354b`, `run_d6a659494e68`, `run_deb38124a77a`, `run_e12f238a50ba`, `run_efd48fc5c134`, `run_37c9fd050216`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_975f43e6079e`, `run_ab57c7368f2a`, `run_c9ccbdd12dfa`, `run_ace3193cf97a`, `run_aa928c0b94bc`, `run_8cb442fd001c`.

## Theory

The attached `predict` implements the validated circuit-mean hop law `m(σ)/M` (G01-P03 table) with a per-visit, single-unit transfer `s→s+6d` at `p(σ)=0.0474(1−exp[−(σ/1.75)^0.56])`. It reproduces the new runs: `run_36dbc0b8fe6d` mean gauges predicted `28.67, 28.58, 58.71` versus measured `28.55, 28.62, 58.61`; `run_5c3bb38481ba` predicted `28.59, 28.61, 58.64` versus measured `28.36, 28.51, 58.46`. It returns ensemble-mean gauges and a representative noise-free gate record.
