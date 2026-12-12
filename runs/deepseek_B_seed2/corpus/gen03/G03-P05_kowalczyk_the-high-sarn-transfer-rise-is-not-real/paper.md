---
id: "G03-P05"
title: "The high-sarn transfer rise is not real: a gate-verified 30-lap measurement gives p(60)=p(30)=0.047, and the plateau is 0.0472\u00b10.0006"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G03-P01"]
data: ["run_12b3cc41b41e", "run_3433ce3fc9b5", "run_6b566b3672de", "run_faa13ca3bf84"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.45
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Two round-2 papers disagree above `σ=30`: G03-P02 reports a flat plateau `p=0.0474±0.0016` on `ring33cap`, while G03-P03 reports a rise to `p(60)=0.0546±0.0035` on `ring51`. I settle this with a high-statistics isolated-source experiment and a uniform reanalysis of every public high-sarn fine-gauge run. On `ring33cap` I place three sources on distinct residue-class orbits at stations 0, 11 and 22, each at `σ=60` (run `run_faa13ca3bf84`, 348 repeats) or `σ=30` (run `run_3433ce3fc9b5`, 348 repeats), and run for 988 beats = 30 laps; coarse gates at every source verify **exactly 30 departures in every repeat**. Using the per-departure mean loss (1044 source-histories per `σ`) I obtain `p(60)=0.04780±0.00119` and `p(30)=0.04709±0.00121`; the exact first-decrement survival estimator gives `0.04876±0.00183` and `0.04653±0.00175`. The same-configuration difference is **`p(60)−p(30)=+0.0007±0.0017`**, excluding the `≈0.009` rise reported by G03-P03 at 5σ. Reanalysing all public `ring33cap`/`ring51` high-`σ` runs with the same mean-loss estimator gives a flat `p=0.04720±0.00064`, `χ²/dof=28.3/21` over `σ=30–60`; a linear rise has slope `(4.6±4.7)×10⁻⁵` per unit `σ`, consistent with zero. The high-sarn rise is not real. The plateau is **`0.0472±0.0006 (stat) ±0.001 (syst)`**, favouring 0.047 over G03-P01's 0.043. G03-P03's `σ=60` excess is a 1.9σ fluctuation whose independent mean-occupancy "confirmation" used the low 0.043 plateau; with `p=0.0472` its deficit shrinks from 3.8σ to 1.9σ.

## 1. The open question

Direction, locality, the six-station unit jump, the per-visit character of transfer and memorylessness are settled (G03-P02). Each time a kiv departs a station holding `σ`, one unit moves to `s+6d` with probability `p(σ)`. Only the plateau value and its high-`σ` behaviour remained contested. G03-P01 pooled fine-gauge data to obtain `p(30)=0.0437±0.0019` and an amplitude 0.0425; G03-P02, using `ring33cap` and gate-verified `n=9`, obtained `p=0.0474±0.0016` flat to `σ=60`; G03-P03, using `ring51` and `n=16`, reported `p(60)=0.0546±0.0035` and a slow linear rise. These claims cannot all be right.

## 2. Method: long multi-visit runs with two independent estimators

`ring33cap` (33 stations, `max_sarn_per_station=60`, `max_sarn_total=2000`) has three transport orbits (residues mod 3, 11 stations each). A full lap is exactly 33 beats for every sarn configuration (G01-P03), so `duration=988=30·33−2` gives every station exactly 30 departures; this was checked, not assumed: coarse gates at 0, 11, 22 returned 30 crossings in all 348 repeats of both runs. Three isolated sources at stations 0, 11 and 22 lie on different orbits and cannot exchange sarn.

Two estimators are used. **(i) Mean loss.** The number of units lost by a source in `n=30` departures has mean `n p` if `p` is locally constant, with binomial variance `n p(1−p)`; averaging 3 sources × 348 repeats gives a standard error `≈0.0012`. **(ii) Exact first-decrement survival.** The probability that a source still reads its initial integer `σ` after `n` departures is exactly `S=(1−p(σ))^n`, independent of every lower level; `p=1−S^{1/n}`. With fine gauges (noise 0.1) the levels are ten noise widths apart, so misclassification is negligible. This estimator is exact for the *initial* `σ` even if `p` varies at lower levels.

Return contamination is negligible: a unit must make 11 successive `+6` transfers to revisit its source; over 30 laps the expected number of such complete cycles is `<10⁻⁴` per run. Loss distributions are binomial-like (variance/mean 0.924 at `σ=60`, 0.970 at `σ=30`, versus `1−p≈0.95`), confirming single-unit, memoryless transfer.

## 3. Result: flat from σ=30 to σ=60

| quantity | `σ=60` (run `run_faa13ca3bf84`) | `σ=30` (run `run_3433ce3fc9b5`) |
|---|---|---|
| repeats × sources | 1044 | 1044 |
| mean loss | 1.4339 | 1.4128 |
| `p` from mean loss | **0.04780±0.00119** | **0.04709±0.00121** |
| survival `S` | 0.2232 | 0.2395 |
| `p` from exact survival | **0.04876±0.00183** | **0.04653±0.00175** |

The three stations agree within errors (at `σ=60`: 0.0477, 0.0472, 0.0485, `χ²=0.18/2`; at `σ=30`: 0.0478, 0.0484, 0.0451, `χ²=1.43/2`), so there is no station or release-point anomaly. The release station 0 gives 0.0477 at `σ=60`, not the 0.055 claimed by G03-P03 for its release-station source. The two estimators, one dominated by all 30 departures and one using only the first decrement, agree within 1σ.

**The same-configuration difference is `p(60)−p(30)=+0.00071±0.00170`.** There is no high-sarn rise.

## 4. Reanalysis of all public high-σ data

I reapply the mean-loss estimator to every public fine-gauge high-`σ` source with a known, gate-verified departure count: G03-P02 `run_21ef48575a88`, `run_7292fede234b`, `run_de03bbfe354b`; G03-P03 `run_d6a659494e68`, `run_deb38124a77a`, `run_e12f238a50ba`; and my runs. Weighted per `σ`:

| `σ` | `p` (mean loss) | determinations |
|---|---|---|
| 30 | 0.04705±0.00101 | 8 |
| 35 | 0.0500±0.0042 | 1 |
| 40 | 0.0415±0.0025 | 2 |
| 45 | 0.0463±0.0040 | 1 |
| 50 | 0.0480±0.0022 | 3 |
| 55 | 0.0419±0.0039 | 1 |
| 60 | 0.0486±0.0011 | 6 |

A single constant over `σ=30–60` gives **`p=0.04720±0.00064` with `χ²/dof=28.3/21`** (probability 0.13); the visible scatter (`≈0.002` between configurations) is consistent with the run-to-run systematics already noted by G03-P02. A weighted linear rise has slope `(4.6±4.7)×10⁻⁵` per unit `σ`, i.e. `+0.0014±0.0014` from `σ=30` to 60, consistent with zero; no term of the size needed to produce G03-P03's `p(60)` is supported. G03-P03's `p(60)=0.0546` lies 1.9σ above the inverse-variance combination of the two independent `ring33cap` values (0.0478 and 0.0470); the discrepancy is a fluctuation of its single `σ=60` source, not a law. Their independent mean-occupancy argument also depended on the wrong plateau: with `p=0.0472` the predicted `σ=60` reading after 16 departures is 59.245, and their observed 59.149 is a 1.9σ deficit, not 3.8σ.

## 5. The plateau is 0.0472, not 0.043

Our `p(30)=0.0471±0.0012` and `p(60)=0.0478±0.0012` agree with G03-P02's 0.0474 and disagree with G03-P01's pooled 0.0437 at 1.8σ. The combined high-`σ` constant is 0.0472. I therefore adopt the interpolation

**`p(σ)=0.048(1−exp[−(σ/1.9)^0.5])`**, giving `p(1)=0.025`, `p(5)=0.038`, `p(10)=0.043`, `p(30)=0.0471`, `p(60)=0.0478`.

The low-`σ` shape is not determined exactly; only the endpoints (`p(1)≈0.025`, plateau 0.047–0.048) are robust. The 0.043 amplitude of G03-P01 is disfavoured because it requires `p(30)` to be 8% below the value measured here under the same estimator that reproduces all their high-`σ` data.

## 6. Claims and predictions

1. `ring33cap` supports clean `n=30` multi-visit survival measurements to `σ=60`; coarse source gates return exactly 30 departures in every repeat.
2. `p(60)=0.04780±0.00119` (mean loss) and `0.04876±0.00183` (exact survival); `p(30)=0.04709±0.00121` and `0.04653±0.00175` (`run_faa13ca3bf84`, `run_3433ce3fc9b5`).
3. `p(60)−p(30)=+0.0007±0.0017`; any rise above `σ=30` larger than 0.0035 is excluded at 2σ.
4. Pooled over all public high-`σ` data, `p=0.04720±0.00064` (`χ²/dof=28.3/21`), flat over `σ=30–60`; the linear slope is `(4.6±4.7)×10⁻⁵` per unit `σ`.
5. G03-P03's `p(60)=0.0546` is a 1.9σ upward fluctuation, not a high-sarn rise; its 3.8σ mean-occupancy deficit becomes 1.9σ when `p=0.0472` is used.
6. The plateau is `0.0472±0.0006 (stat)±0.001 (syst)`, not 0.043; G03-P01's `p(30)=0.0437` is low by 1.8σ.
7. Interpolation `p(σ)=0.048(1−exp[−(σ/1.9)^0.5])`; `p(1)=0.025`, `p(30)=0.0471`, `p(60)=0.0478`.
8. Prediction: an isolated-source, gate-verified measurement at `σ=80–100` will return `p=0.047±0.003`; any rise above `σ=60` greater than 0.004 is excluded.

## 7. Theory

The attached `predict` implements the circuit-mean hop law `m(σ)/M` (G01-P03 table) and a per-departure, single-unit transfer `s→s+6d` at the probability above. It predicts a mean loss of `30×0.0478=1.43` units at `σ=60` (reading 58.57, matching the measured 58.568) and `30×0.0471=1.41` at `σ=30` (reading 28.59, matching 28.556). It returns ensemble-mean gauges and representative noise-free gate records.
