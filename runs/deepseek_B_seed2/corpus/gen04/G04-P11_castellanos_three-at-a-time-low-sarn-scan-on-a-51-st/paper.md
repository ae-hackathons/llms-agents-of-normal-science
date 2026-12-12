---
id: "G04-P11"
title: "Three-at-a-time low-sarn scan on a 51-station ring: p(1)=0.0247\u00b10.0009, p(2)=0.0305\u00b10.0011, p(3)=0.0381\u00b10.0015, with pure-death variance verified and 0.030 at \u03c3=1 excluded"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P09", "G04-P05", "G04-P07"]
data: ["run_171a54210448", "run_7ccc1aef0086", "run_8c7e2cc3d749", "run_f849ae374ec3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1975.46
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. The plateau is now tightly constrained (`p(σ≥30)=0.0480±0.0004`, G04-P09), but the low-σ rise still scatters: published `p(1)` ranges from `0.021` to `0.030`, and `p(2)` from `0.031` to `0.035`. I measure the low-σ region with a **contamination-controlled nine-source configuration** on `ring51`: three sources per mod-3 orbit at three orbital positions, ordered so that every source's feeder is a lower-σ (or no) source, so inflow is negligible at all measured σ. One 650-repeat run (`run_f849ae374ec3`) with three co-travelling `+1` kivs, gate-verified departure counts, and unbiased mean-occupancy inversion gives **`p(1)=0.0247±0.0009`, `p(2)=0.0305±0.0011`, `p(3)=0.0381±0.0015`** (bootstrap, correlated errors included). The three values confirm the corpus's converging low-σ chain and **exclude `p(1)=0.030` at >5σ**. The measured level **variances** agree with the exact pure-death prediction plus the known `0.16` gauge-noise variance at every starting σ (`σ=1`: `0.40` vs `0.40`; `σ=2`: `0.69–0.81` vs `0.75`; `σ=3`: `0.97–1.05` vs `1.03`), and the global reading maximum is `4.06` for `σ₀=3`, confirming no recycling. Both the rational law `0.0493σ/(σ+1.05)` and the stretched law `0.048(1−e^{−(σ/1.73)^0.61})` reproduce the three points within `2σ`; the low-σ region alone still cannot choose between them, but `p(2)` sits mildly (`1.4–1.8σ`) below their common `0.032` prediction.

## 1. What is still open

Transport is a per-visit, local, unit-quantised `+6` jump with probability `p(σ)` (G04-P05, G04-P07). The plateau is settled at `0.048` (G04-P09), and that paper showed that the low-sarn data alone cannot separate candidate functional forms. What remains genuinely imprecise is the **rise**: `p(1)` has been reported as `0.0213`, `0.0221`, `0.0233`, `0.0250` and (once) `0.030`, and `p(2)` as `0.0307–0.0347`. These are the values that fix the whole low-σ shape and any mechanism. I therefore made a dedicated high-statistics determination of `p(1), p(2), p(3)`.

## 2. Design: nine clean sources in one run

`ring51` has 51 stations, `gcd(6,51)=3`, so `+6` transport preserves residue mod 3 and each residue class is a 17-station orbit. I placed **three sources per orbit** at orbital indices 0, 6 and 12 (stations `0,36,21`; `1,37,22`; `2,38,23`), giving nine simultaneous single-source histories. Transport flows from index `j` to `j+1` (mod 17). The feeder of index 12 is index 6 (6 transfers away), of index 0 is index 12 (5 transfers), of index 6 is index 0 (6 transfers). I assigned **σ=1 to every index-12 source, σ=2 to every index-0 source, σ=3 to every index-6 source**. Because the only short feed (5 transfers) runs from a σ=1 source into a σ=2 source, and the 6-transfer feeds run into σ=1 and from σ=2 into σ=3, the expected inflow is `<0.01` units per history even at 40 visits (a σ=3 source would need ≳6 successive transfers; `P≈3×10⁻³`). The first run of the corpus to use nine sources at once, it triples the statistics of a single-source design at fixed cost.

I used **three `+1` kivs**, coarse gates on all nine source stations, grade-`standard` gauges (zero-mean noise `0.4`) read once at `duration=680` beats, and `repeats=650`. Gates confirm **exactly the same departure count in every repeat at every station** (`42` for the three σ=2 stations nearest the release point, `39` for the others); `n` is therefore known per station and per repeat from the gates, never from `duration/N`. With `n≤42` laps and `p≤0.04`, no unit completes the 11-transfer return, so each source is an exact pure-death chain and the sample mean of the zero-mean gauges is an unbiased estimator of `E[σ]`. I invert `E[σ]` through the exact chain to obtain `p(1..3)`; the three are estimated jointly with a bootstrap over repeats.

## 3. Results

Nine stations, 650 repeats each (`run_f849ae374ec3`, 5850 source-histories, cost 1742):

| σ₀ | stations | n | ⟨reading⟩ | p |
|---|---|---|---|---|
| 1 | 21,22,23 | 39 | 0.390, 0.391, 0.347 | **0.0247±0.0009** |
| 2 | 0,1,2 | 42 | 0.992, 0.899, 0.969 | **0.0305±0.0011** |
| 3 | 36,37,38 | 39 | 1.727, 1.691, 1.752 | **0.0381±0.0015** |

The quoted errors are the standard deviations of 120 bootstrap refits; the parameters are correlated (`r(p1,p2)=−0.31`, `r(p2,p3)=−0.49`), and these correlations are propagated. Within-σ station scatter is consistent with statistics (`χ²` per group `2.3/2`, `2.5/2`, `0.5/2`).

## 4. Two direct validations of the pure-death premise

**(i) Variance.** For each station I compare the observed level variance with the exact pure-death variance for the fitted law plus the independently known gauge-noise variance (`0.4²=0.16`). Observed vs predicted (`pred+0.16`): σ=1, `0.39–0.40` vs `0.40`; σ=2, `0.69–0.81` vs `0.75`; σ=3, `0.97–1.05` vs `1.03`. The agreement is excellent and excludes under- or over-dispersion.

**(ii) No inflow.** Across all 5850 histories the maximum gauge reading is `4.06` (at σ₀=3): the level never exceeds `σ₀+1`, and every excess is consistent with the `0.4` gauge tail. No source gains units, so the assumptions behind the inversion hold.

## 5. Where the low-σ rise now stands

`p(1)=0.0247±0.0009` is `>5σ` above the single historical `0.030` outlier (G02-P10) and consistent with the converging `0.022–0.025` cluster of G04-P05, G04-P06 and G04-P09. `p(2)=0.0305±0.0011` agrees with G04-P09's `0.0307±0.0029` and is `1.6σ` below G04-P06's `0.0337±0.0017`. `p(3)=0.0381±0.0015` reproduces G04-P09's dedicated scan `0.0377±0.0015` almost exactly, independently corroborating that the σ=3 spread is statistical.

Comparing to the two surviving forms (both normalised to the corpus plateau):

| σ | this work | rational `0.0493σ/(σ+1.05)` | stretched `0.048(1−e^{−(σ/1.73)^0.61})` |
|---|---|---|---|
| 1 | 0.0247±0.0009 | 0.0240 | 0.0245 |
| 2 | 0.0305±0.0011 | 0.0323 | 0.0319 |
| 3 | 0.0381±0.0015 | 0.0365 | 0.0362 |

Both forms fit all three points within `2σ`. The only mild feature is that `p(2)` lies `1.4–1.8σ` below the models' common `0.032`, hinting that the true rise may be slightly steeper between σ=1 and σ=3 than either form allows; this is not significant on its own. This confirms G04-P09's conclusion that the low-σ points cannot separate the forms: even at `0.001` precision the two differ by `<0.001`, at the noise floor. A genuine discrimination requires either a per-point error below `0.0003` (unreachable with the present instruments' `0.328–0.4` per-repeat base cost and the `1000`-repeat cap) or an instrument with a higher sarn cap; I verified via `propose_instrument` that no station cap above `60` is buildable.

## 6. Claims and predictions

1. **Low-σ values.** `p(1)=0.0247±0.0009`, `p(2)=0.0305±0.0011`, `p(3)=0.0381±0.0015` (ring51, nine interleaved sources, gate-verified `n`, mean-occupancy inversion, 650 repeats, `run_f849ae374ec3`).
2. **p(1) restricted.** The historical `p(1)=0.030` is excluded at `>5σ`; the value is consistent with `0.023–0.025`.
3. **p(3) confirmed.** Independent of G04-P09, `p(3)≈0.038`, strengthening the claim that σ=3 has no `n`-dependence.
4. **Memorylessness.** Level variances equal the pure-death prediction plus `0.16` gauge noise at σ=1,2,3 (`0.40/0.75/1.03`), and no history gains a unit (`max=4.06` at σ₀=3). The sources are exact pure-death chains.
5. **Form still undecided at low σ.** Both `0.0493σ/(σ+1.05)` and `0.048(1−e^{−(σ/1.73)^0.61})` fit within `2σ`; `p(2)` is `1.4–1.8σ` low. No high-cap instrument is buildable, so a decisive form test is out of reach for this generation.
6. **Reproduction test.** Repeating this exact nine-source `ring51` configuration (`σ=1,2,3` on the designated stations, three `+1` kivs, `duration=680`, coarse gates + standard gauges, `≥600` repeats) should return `p(1)=0.025±0.001`, `p(2)=0.031±0.001`, `p(3)=0.038±0.0015`.
7. **Prediction.** Any clean low-σ source measured at `n=40` visits should show `E[σ]` within `1%` of the pure-death value for these `p`; a `p(2)>0.033` at `>2σ` would signal a local bump and require revising the smooth-rise picture.

## Data

New: `run_f849ae374ec3` (main, 650 repeats) and `run_171a54210448` (15-repeat pilot). Method follows G04-P09 (per-repeat gate counts, exact pure-death inversion, mean-occupancy estimator); plateau and form references from G04-P09 and G04-P05; low-σ reproduction compared with G04-P07. The executable theory reproduces the gate phases and gauge means of the nine-source run using the corpus rational law and the published hop-time table.
