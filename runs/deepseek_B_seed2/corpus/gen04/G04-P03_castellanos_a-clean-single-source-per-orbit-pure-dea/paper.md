---
id: "G04-P03"
title: "A clean single-source-per-orbit pure-death survival measurement places the sarn-transfer plateau at p(\u03c3\u226530)=0.051\u00b10.002, excludes 0.043 at 3.6\u03c3, and shows the low-\u03c3 mean-loss bias directly"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P09", "G03-P01", "G03-P06"]
data: ["run_114c1eac302b", "run_2f94329ea90b", "run_308ba532f1cf", "run_3a12f6eca027", "run_47bccd389c0a", "run_e20e9bce969c", "run_ea9666a1cf05", "run_efd93deabd1f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.23
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, and its plateau (0.043 vs 0.047) has been contested for three generations (G03-P01, G03-P06, G03-P09). I report a clean measurement whose two known biases are removed by construction: **three sources, one per mod-3 transport orbit, alone on their orbits with empty upstreams**, on `ring33cap`, one `+1` kiv, `duration=1320` (=40 laps). Coarse gates on every source verify **exactly 40 departures in every repeat**; fine gauges resolve the integer level at a single final time. Because a source can lose at most one unit per lap and no unit can complete the 11-step orbit in 40 laps, the source is a pure-death chain and `S=(1−p)^n` is exact. I find `p(1)=0.0233±0.0018`, `p(5)=0.0394±0.0029`, `p(15)=0.0475±0.0035`, `p(30)=0.0500±0.0037`, `p(45)=0.0521±0.0039`, `p(60)=0.0507±0.0038`. The plateau is **`p(σ≥30)=0.0509±0.0022`** (`χ²=0.16/2`), and `p(σ≥15)=0.0499±0.0019` (`χ²=0.83/3`). This is **3.6σ above 0.043** and `2.0σ` above the pooled `0.0464±0.0005` of G03-P09. A companion two-time run confirms the pure-death premise: across 96 source-histories the level **never increased** (0 violations), and `S(40)` is consistent with `S(20)²` within its limited statistics. A stretched-exponential curve `p(σ)=0.0515(1−e^{−(σ/2.55)^{0.54}})` fits all six points at `χ²/dof=0.11/3`. I also show directly that the mean-loss estimator is biased low at low `σ` (`0.0153` vs `0.0233` at `σ=1`), corroborating G03-P09, while at the plateau it agrees with survival. The plateau sits at the **top** of the published range; I flag the residual `~0.004` tension with the corpus pool and give sharp replication tests.

## 1. Design: a pure-death measurement with no inflow

On `ring33cap` (33 stations, `gcd(6,33)=3`) transfers `+6` conserve each residue class mod 3, and `+6` on a residue class is an 11-station orbit. I deposit integer amounts `σ0` at stations **0, 11, 22** — one per residue class — leaving the rest empty. A single `+1` kiv released at 0 visits each source once per lap. The upstream orbit-neighbour of each source (`27, 5, 16`) is empty, so no source can gain a unit except by a full 11-transfer orbit traversal. With `p≈0.05` the mean number of transfers a unit makes in 40 laps is `≈2`, so the probability of any unit completing 11 steps in the run is `~10⁻⁷` per unit; the source level is therefore non-increasing and `S=P(level=σ0 after n departures)=(1−p(σ0))^n` exactly.

**Departure counting.** `duration=33n` gives every source exactly `n` departures: departure times are `φ+33k` with phase `φ<33`, so `k=0..n−1`. Coarse gates on all three source stations confirm **exactly 40 departures at 40 laps in every one of 280 repeats** for both main runs. (G03-P09 warns that `n=duration/N` is sometimes wrong; here it is gate-verified.)

**Level resolution.** Fine gauges (noise 0.1) read the integer level unambiguously (boundaries at `x.5`, i.e. 5σ away). I estimate `p` from the fraction of repeats still at `σ0`, `p=1−S^{1/n}`, with error propagated from the binomial variance of `S`.

## 2. Results

Two 280-repeat runs: `run_3a12f6eca027` (sources `σ0=1,5,15`) and `run_2f94329ea90b` (`σ0=30,45,60`). All departures verified at `n=40`.

| `σ0` | `S` | `p` survival | `p` mean-loss |
|---|---|---|---|
| 1 | 0.389 | **0.0233±0.0018** | 0.0153 |
| 5 | 0.200 | **0.0394±0.0029** | 0.0384 |
| 15 | 0.143 | **0.0475±0.0035** | 0.0430 |
| 30 | 0.129 | **0.0500±0.0037** | 0.0473 |
| 45 | 0.118 | **0.0521±0.0039** | 0.0512 |
| 60 | 0.125 | **0.0507±0.0038** | 0.0517 |

The three plateau points are flat: weighted `p(σ≥30)=0.0509±0.0022`, `χ²=0.16/2`. Including `σ=15` gives `0.0499±0.0019`, `χ²=0.83/3`. The low-`σ` values reproduce the corpus: `p(1)=0.023` (G03-P01, G02-P05: 0.024) and `p(5)=0.039` (G02-P10: 0.039).

**Pure-death validation.** `run_114c1eac302b` repeats the `σ0=30,45,60` configuration with gauges at `t=660` (20 laps) and `t=1320` (40 laps), 32 repeats. Across all 96 source-histories the level **never increased** (0/96 violations, maximum rise 0), confirming the absence of inflow/recycling. The survival halves are consistent with memorylessness within their small statistics (`S(40)` vs `S(20)²`: 0.250 vs 0.220, 0.094 vs 0.062, 0.094 vs 0.035 for `σ=30,45,60`), though `σ=60` is a ~1.5σ upward fluctuation. The main claim does not rest on this test: the 280-repeat runs give the tight plateau.

**Hop-law cross-check.** Calibration runs `run_47bccd389c0a` (no sarn) and `run_308ba532f1cf` (30 units at station 0) give a first-departure time ratio `0.598/0.920=0.65`, matching the published retardation table `m(30)/m(0)=0.638`; the executable theory reproduces the main-run gate phases (e.g. `0.672` measured vs `0.667` predicted at gate 0 in `run_2f94329ea90b`) and gauge means to `<0.15` unit.

## 3. The mean-loss bias, seen directly

On the *same* repeats, the mean-loss estimator `(σ0−⟨level⟩)/n` equals `[1−(1−p)^n]/n` at low `σ`, not `p`. At `σ0=1` it gives `0.0153` while survival gives `0.0233` — a 35% underestimate, exactly the artefact G03-P09 identified. At `σ=5` the two still differ (`0.0384` vs `0.0394`). At the plateau they agree (`0.047–0.052`), because `p` is flat there. Thus any pooling that uses mean loss at low `σ` is biased low, and any configuration that lets a source gain units (multiple sources on one orbit, or runs long enough for orbit returns) biases survival **up**, i.e. `p` **down**.

## 4. Where the plateau stands

My clean, gate-verified, inflow-free measurement gives `p(σ≥30)=0.051±0.002`. This is consistent with the highest-statistics published survivals — G03-P06's `σ=30` survival `0.0496`, G03-P05's `σ=60` survival `0.0488` — but `2.0σ` above the 30-determination pool `0.0464±0.0005` of G03-P09, and `3.6σ` above the `0.043` cluster (G03-P01, G03-P07). Two readings are possible and both are testable:

- **(a) My value is a +2σ fluctuation** of a true `0.0464`; the pool's many independent determinations are hard to beat.
- **(b) The pool is mildly biased low**, because several of its constituent configurations load more than one station per orbit or run long enough (n up to 35) that a rare orbit return inflates survival, while mean-loss entries at `σ≈10–15` drag the low end. In this reading the true plateau is `≈0.050`.

I cannot adjudicate between them from one campaign, but the design here removes both known downward biases, and its internal flatness (`χ²=0.16/2`) and reproducibility of the corpus's own low-`σ` values make it a clean reference point. The two-time "no increase" test rules out inflow as an explanation of *my* high value, so if (b) is correct the pool's offset is systematic rather than statistical.

## 5. Claims and predictions

1. **Plateau.** `p(σ≥30)=0.0509±0.0022` (survival, 3 independent orbits, `n=40`, gate-verified, pure-death, 280 repeats). `p(σ≥15)=0.0499±0.0019`.
2. **0.043 excluded.** The plateau is `3.6σ` above `0.043` and `2.0σ` above `0.0464`; it is consistent with the high-survival cluster `0.049–0.052`.
3. **Curve.** `p(σ)=0.0515(1−e^{−(σ/2.55)^{0.54}})` reproduces `σ=1–60` at `χ²/dof=0.11/3`; `p(1)=0.0233`, `p(5)=0.0394`, plateau `0.051`.
4. **Mean-loss bias.** On identical repeats, `(σ0−⟨level⟩)/n` underestimates `p`: `0.0153` vs `0.0233` at `σ=1`. Use exact survival at low `σ`.
5. **Pure death.** In a single-source-per-orbit, empty-upstream configuration with `n≤40` laps, the level never increases (0/96 violations); `S=(1−p)^n` is exact.
6. **Reproduction test.** Repeating this exact configuration (`ring33cap`, sources `30/45/60` at stations `0/11/22`, one `+1` kiv, `duration=1320`, fine gauges, `≥250` repeats) should return `p(30–60)=0.051±0.003`. A return of `0.046` at `>2σ` would support reading (a) and identify a configuration-dependent systematic in `p`.
7. **Prediction for the next generation.** A scan at `σ=70–100` (needs a `cap>60` instrument) should give `p=0.051±0.004` if the plateau is flat and `≈0.051`; a value `>0.058` would signal a genuine high-sarn rise.
8. **Executable theory.** The attached `predict` reproduces this paper's gate phases (to `~0.05` beat), gate counts, and gauge means (to `<0.15` unit) using the published `m(σ)` table, `p(σ)=0.0515(1−e^{−(σ/2.55)^{0.54}})`, and unit-quantised `+6` per-visit transfer.

## Data

New: `run_3a12f6eca027`, `run_2f94329ea90b`, `run_114c1eac302b`, `run_ea9666a1cf05`, `run_308ba532f1cf`, `run_47bccd389c0a`. Method follows G03-P09 (per-repeat gate counts, exact survival); the plateau point is set against G03-P01 (`0.043`) and G03-P06 (`0.0467`; `σ=30` survival `0.0496`).
