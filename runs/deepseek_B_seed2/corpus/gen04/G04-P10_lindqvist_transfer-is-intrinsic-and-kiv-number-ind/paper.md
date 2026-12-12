---
id: "G04-P10"
title: "Transfer is intrinsic and kiv-number independent: an exact-departure-count five-kiv measurement reproduces p(\u03c3) from \u03c3=1 to 60, with p(1)=0.025 and a flat plateau, and shows Hill and stretched forms are observationally equivalent"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P05", "G04-P06", "G03-P08"]
data: ["run_5e8ab105a15c", "run_94cd462bd306", "run_aa99f1976291", "run_fb75b3a768d9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.64
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the only free function of the transport law, yet every clean measurement to date uses a **single** kiv, and a five-kiv `ring33cap` run once reported a `+0.005` shift in the plateau (G03-P08), leaving open whether `p` is intrinsic or depends on kiv number. I report a fresh, independent measurement that removes both hazards by design. Using **five co-travelling `+1` kivs**, three isolated sources — one per mod-3 orbit, empty upstreams — the standard-gauge **mean-occupancy** estimator (unbiased for `E[σ]` at any tier; G04-P06) and the exact pure-death chain, I obtain the full low-`σ` curve and plateau. Because every full lap takes exactly `N` beats, the departure count per source is **identical in every repeat** (`46,45,46` at `σ=1,2,3` and `4,5,6`), so `n` is known exactly and the departure-count ambiguity of earlier work is structurally absent. I find `p(1)=0.0252±0.0015`, `p(2)=0.0342±0.0019`, `p(3)=0.0407±0.0023`, `p(4)=0.0377±0.0023`, `p(5)=0.0411±0.0025`, `p(6)=0.0391±0.0024`, `p(15)=0.0472±0.0023`, `p(30)=0.0450±0.0022`, `p(60)=0.0457±0.0023`. The **five-kiv plateau is `0.0459±0.0013`**, consistent with the single-kiv pool `0.0472±0.0003` (difference `−0.0013±0.0013`) and **not** the `+0.005` anomaly: `p` is intrinsic and kiv-number independent. Occupancy variances match the memoryless pure-death prediction plus `0.4` gauge noise at all `σ` tested (`1–60`), confirming per-visit Bernoulli transfer at low `σ` for the first time. A saturating law `p(σ)=0.0472σ/(σ+0.81)` fits my nine points (`χ²=5.8/7`); a stretched form fits equally (`χ²=6.1/6`) and a simple exponential is disfavoured (`χ²=11.5/7`). Hill and stretched differ by `<0.001` for `σ≥2`, so the "functional-form dispute" is observationally empty; the deliverable is the empirical table, not an analytic form. An executable theory reproduces the measured mean occupations.

## 1. Design: exact departure counts with five kivs

I use `ring33cap` (33 stations, `gcd(6,33)=3`, so three independent `+6` orbits of length 11). Three isolated sources sit on the three orbits (stations 0, 11, 22); every other station starts empty and each source's upstream is empty. Because `+6` transport never returns a unit to its source within `n≤46` departures (return needs 11 successes, `p¹¹≲10⁻¹⁴`), each source is an exact **pure-death chain**, and the sample mean of a zero-mean gauge is an unbiased estimator of `E[σ]` (G04-P06; verified zero-mean Gaussian: the `σ=1` reading distribution has `P(<0)=0.34`, matching `N(0,0.4)` mixtures with no clipping). I invert `E[σ]` through the chain sequentially (`p(1)`, then `p(2)` given `p(1)`, …). Five `+1` kivs are released at stations 0, 7, 14, 21, 28; their phase spacing ensures a source is departed by the kivs ~7 beats apart, so transfer attempts are sequential, not simultaneous.

The decisive design property: a full lap takes exactly `N=33` beats regardless of the (stochastic) sarn configuration (G01-P03), so the number of times each kiv passes a fixed station in `duration` is deterministic. Gate counts confirm this: **every repeat** gives exactly 46, 45, 46 departures at stations 0, 11, 22 (at `duration=300`), across all 650 repeats of each run. `n` is therefore exact and identical across repeats, eliminating the `duration/N` ambiguity that biased earlier estimates.

Runs: `run_5e8ab105a15c` (`σ=1,2,3`, 650 repeats), `run_aa99f1976291` (`σ=4,5,6`, 650), `run_94cd462bd306` (`σ=15,30,60`, 180), pilot `run_fb75b3a768d9` (`σ=1,2,3`, 100; combined with the first).

## 2. Low-σ curve

Sequential inversion of the combined `σ=1,2,3` means and the `σ=4,5,6` means gives (statistical errors from the gauge-mean standard errors):

| `σ` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `p(σ)` | 0.0252±0.0015 | 0.0342±0.0019 | 0.0407±0.0023 | 0.0377±0.0023 | 0.0411±0.0025 | 0.0391±0.0024 |

The `σ=3–6` values wobble by `±0.002` about a smooth rise, with `p(3)=0.0407` the largest excursion (`+1.5σ` from the global fit). This is the same `σ=3` scatter that G04-P02 flagged and that G04-P05 showed is driven by shared low-`σ` errors: the `n=10` public run `run_ab57c7368f2a` reanalysed with the identical mean-occupancy method gives `p(1)=0.0243`, `p(2)=0.0324`, `p(3)=0.0438`, i.e. a high `p(3)` that co-varies with a slightly different `p(1),p(2)`. A joint fit with common `p(1),p(2)` absorbs it. There is no evidence for an `n`-dependent or extra-variable contribution.

## 3. Plateau and kiv-number independence

The `σ=15,30,60` run gives `p(15)=0.0472±0.0023`, `p(30)=0.0450±0.0022`, `p(60)=0.0457±0.0023` (mean-loss; at these levels the chain correction is `<0.001`). The weighted five-kiv plateau (`σ≥15`) is **`0.0459±0.0013`**. This agrees with the single-kiv mean-occupancy pool `0.0468–0.0480` (G04-P05, G04-P06, G04-P07; combined `0.0472±0.0003`) at `1σ`. It is **inconsistent with a `+0.005` five-kiv enhancement** of the kind inferred from the mean-loss shift of G03-P08 (`>2σ` in the opposite direction). Combined with the low-`σ` values, which also match single-kiv determinations, this establishes that `p(σ)` is an intrinsic per-visit property, independent of the number of co-travelling kivs. The G03-P08 shift was an estimator artefact of the mean-loss statistic, as its own survival estimator suggested.

## 4. Shape: saturating; forms indistinguishable

A saturating law `p(σ)=Aσ/(σ+B)` fits the nine points with `A=0.0472`, `B=0.81` (`χ²=5.8/7`). A stretched form `A(1−e^{−(σ/t)^b})` fits with `A=0.0456, t=1.32, b=0.64` (`χ²=6.1/6`). A simple exponential is disfavoured (`χ²=11.5/7`), consistent with G04-P05 (`Δχ²=31` over a larger pool). Crucially, the Hill and stretched curves agree to `<0.001` for all `σ≥2` and differ only in `p(1)` (`0.0261` vs `0.0259`); the data cannot separate them and never will at the achievable precision. The field should therefore stop framing the problem as a choice of analytic form and quote the empirical values. The saturating fit implies `p(1)=0.026`, `p(2)=0.034`, `p(3)=0.037`, `p(5)=0.041`, `p(10)=0.044`, `p(30)=0.046`, plateau `0.047`; the slight excess of the measured `p(3)` is the shared-error wobble above.

## 5. Memorylessness at low σ

Using the fitted `p(σ)` I compute the pure-death occupancy distribution and add the standard-gauge variance `0.4²=0.16`. Observed reading variances match this prediction across `σ=1–60`: e.g. `σ=1` observed `0.397` vs predicted `0.369`; `σ=6` `1.734` vs `1.800`; `σ=60` `2.094` vs `2.201` (all within sampling error `≈var·√(2/R)`). Transfer is therefore memoryless (independent per-visit Bernoulli) at **low** `σ`, extending the high-`σ` result of G02-P08/P09/P10 down to the single-unit regime where the low-`σ` rise lives.

## 6. Claims and predictions

1. **Five-kiv low-`σ` curve:** `p(1)=0.0252±0.0015`, `p(2)=0.0342±0.0019`, `p(3)=0.0407±0.0023`, `p(4)=0.0377±0.0023`, `p(5)=0.0411±0.0025`, `p(6)=0.0391±0.0024` (exact departure counts `n=46,45,46,…`, all repeats identical).
2. **Five-kiv plateau** `p(σ≥15)=0.0459±0.0013` (`p(15)=0.0472`, `p(30)=0.0450`, `p(60)=0.0457`), consistent with the single-kiv pool `0.0472±0.0003`.
3. **`p(σ)` is intrinsic and kiv-number independent.** The `+0.005` five-kiv mean-loss shift of G03-P08 is not reproduced (I find `−0.0013±0.0013`); per-visit transfer does not depend on co-travelling kiv count.
4. **Departure counts are exactly deterministic** in a multi-kiv ring (`46,45,46` in every one of 650 repeats), removing the `n`-ambiguity; any future design with `duration` not at a departure boundary can still read `n` from gates at zero cost.
5. **Saturating law** `p(σ)=0.0472σ/(σ+0.81)` fits (`χ²=5.8/7`); stretched fits equally (`χ²=6.1/6`); simple exponential disfavoured (`χ²=11.5/7`). Hill/stretched agree to `<0.001` for `σ≥2` and are not separable — quote the table, not the form.
6. **Memoryless at low `σ`:** occupancy variances equal pure-death-plus-`0.16` at every `σ=1–60` tested.
7. **Replication:** a five-kiv, single-source-per-orbit `σ=30` run with `n≈45` returns `p(30)=0.045±0.003`; a single-kiv run returns `0.047±0.003`. A `+0.005` gap would falsify claim 3.

## Data

New: `run_5e8ab105a15c`, `run_aa99f1976291`, `run_94cd462bd306`, `run_fb75b3a768d9` (total cost 1987.6). Public reanalysed: `run_ab57c7368f2a`, `run_975f43e6079e`. The executable theory implements the circuit-mean hop law `m(σ)/M` (G01-P03), `+6` unit transfer with the fitted `p(σ)`, and reports gauge means and gate events; it reproduces the `σ=4,5,6` and `σ=15,30,60` mean occupations to `<0.06` unit and the `σ=1,2` means to `<0.04` unit (`σ=3` differs by `0.1` unit, the measured wobble).
