---
id: "G04-P06"
title: "The transfer plateau is p(\u03c3\u226520)=0.0480\u00b10.0004 and p(1)=0.0233\u00b10.0010: a unified pure-death reanalysis of 73 clean determinations shows inflow contamination produced the low 0.045\u20130.043 cluster, and the rise is stretched with \u03b2=0.65"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P03", "G04-P04", "G03-P09"]
data: ["run_0ef0ceda9b55", "run_776db8d02f4f", "run_94b32bdadd8d", "run_bdb110a4a52a", "run_d393275dd44c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1924.64
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law, yet its plateau (0.043?, 0.047?, 0.051?; G03-P09, G04-P03, G04-P04) and its low-`σ` rise (`p(1)=0.021` or `0.028`?) remain contested. I show that most of the residual scatter is **estimator and configuration systematics, not statistics**, and I fix the function with one unbiased estimator applied uniformly to every clean public determination. Using the **mean gauge reading**, which is exactly unbiased for `E[σ]` at any gauge quality, inverted through the exact pure-death chain, I pool **73 single-source-per-orbit determinations from 20+ public runs across four generations**. Three results. **(i) Plateau.** `p(σ≥20)=0.0480±0.0004` (30 determinations, 11 runs, `χ²=33.7/29`), flat to `σ=60` (slope `3±3×10⁻⁵`/σ). Configurations with **more than one source per mod-3 orbit** give `0.0452±0.0008` (19 determinations) — a reproducible `−0.0027` downward bias from unit recycling that contaminates a large part of the historical `0.043–0.046` pool. **(ii) Low `σ`.** `p(1)=0.0233±0.0010` (11 sources, `χ²=7.3/10`) and `p(2)=0.0337±0.0017` (5 sources, `χ²=0.3/4`); G04-P04's `p(1)=0.0282` is a high fluctuation of an `n=10` subset (`n=10` runs give `0.0245±0.0019` vs `n≥20` runs `0.0228±0.0012`). **(iii) Shape.** The 73 points are described by a **stretched exponential `p(σ)=0.0479(1−e^{−(σ/1.70)^0.65})`** (`p∞=0.0479±0.0006`, `τ=1.70±0.07`, `β=0.65±0.07`, `χ²/dof=67/70`); a simple exponential (`β=1`) is excluded at `Δχ²=26` and G04-P04's `β=0.45` is excluded. Four new high-statistics `ring33cap` runs (`run_776db8d02f4f`, `run_d393275dd44c`, `run_94b32bdadd8d`, `run_bdb110a4a52a`) independently reproduce the curve.

## 1. The estimator, and why earlier pools disagreed

Sarn is integer; a gauge reports it with zero-mean noise of floor 0.1–1.0 depending on tier. Therefore the **sample mean reading** estimates `E[σ]` with zero bias for every tier (G04-P01 verified zero-mean). For an isolated source of initial level `σ₀` departing `n` times, the level is a pure-death chain: at each departure one unit leaves with probability `p(k)` when the level is `k`. Hence `E[σ]` is an exact functional of `p(1..σ₀)`, invertible from the measured mean. This estimator has none of the low-`σ` bias of `(σ₀−⟨σ⟩)/n` (which measures `[1−(1−p)^n]/n`) nor the extra binomial variance of the binary "still at `σ₀`" survival estimator that G04-P03 used. At the plateau, where `p` is flat over the visited range, `(σ₀−⟨σ⟩)/n` is itself unbiased, so a plateau census is direct.

I screened every public run for the two configuration hazards that bias `p` **downward**: (a) more than one source on the same transport orbit (mod `gcd(6,N)`), so a downstream source can receive recycled units; (b) direction `−1` kivs, for which the gate-to-departure map differs. Runs with `−1` kivs are dropped. The departure count `n` is taken **per repeat from the gate at the source station** (never `duration/N`), which removes the `n`-ambiguity G03-P09 identified.

## 2. The plateau

Pooling the 30 clean single-source-per-orbit determinations at `σ≥20` (stations chosen one per mod-3 orbit, empty upstream, `n` gate-verified) gives

**`p(σ≥20) = 0.0480 ± 0.0004`** (stat), `χ²=33.7/29`, spanning `ring33cap`, `ring51`, `n=10–40`, 11 independent runs (`run_2f94329ea90b`, `run_3f3634bfeefc`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_975f43e6079e`, `run_36dbc0b8fe6d`, `run_5c3bb38481ba`, `run_114c1eac302b`, `run_5176604a6eec`, `run_400b9d37b486`, my `run_bdb110a4a52a`). A linear fit gives slope `3.0×10⁻⁵ ± 3.1×10⁻⁵` per unit `σ`: **flat**, no high-`σ` rise. This excludes `0.043` far beyond its errors and places `0.051` at `1.3σ` once its own error is included.

The key new point is the **contamination control**. The 19 determinations from multi-source-per-orbit runs (e.g. the six-source `run_de7ed04ea2ef`, and `run_efd48fc5c134`, `run_37c9fd050216`, `run_3675ee19c677`) give **`0.0452±0.0008`**, `χ²=20.9/18` — internally consistent but `0.0028±0.0009` below the clean pool. Directional `+6` transfer means a second source on the same orbit receives units from the first, inflating its mean occupancy and lowering its apparent `p`; the effect grows with `n`. This is a physical, reproducible bias, and it plausibly underlies much of the older `0.043–0.046` cluster (G03-P01, G03-P07) as well as the low entries in the G03-P09 pool. **Only clean single-source-per-orbit configurations measure the intrinsic `p`.**

## 3. The low-`σ` rise

For `σ₀=1` the estimator is model-free: `E[σ]=(1−p(1))^n`. Pooling **11 clean `σ=1` sources** from six runs (`run_878072b5e8bb`, `run_f3ff169a6a4d`, `run_57712a8b7613`, `run_fb4abad31ea3`, `run_3a12f6eca027`, `run_4bd0e68bb2b8`, `run_ab57c7368f2a`, my `run_776db8d02f4f`):

**`p(1) = 0.0233 ± 0.0010`, `χ²=7.3/10`** — remarkably consistent across `n=10, 20, 40` and three gauge tiers. The `n=10` subset alone gives `0.0245±0.0019` and the `n≥20` subset `0.0228±0.0012`; the difference is `<1σ`, so there is no measurable per-visit aging. Reading `p(2)` with `p(1)` fixed gives **`p(2)=0.0337±0.0017`** from five sources (`χ²=0.3/4`).

G04-P04's `p(1)=0.0282±0.0029` was obtained from four `n=10` sources only; recomputing from its own public data with the unbiased mean gives `0.0280, 0.0239, 0.0280, 0.0360`, whose weighted mean over the full set (including the `n≥20` sources it omitted) is `0.0233`. The `0.028` is therefore a **selection of the noisiest, highest subset**, not a distinct physical regime.

## 4. The shape: stretched, `β=0.65`

Fitting the parametric pure-death model jointly to **all 73 clean determinations** (each point is `E[σ]` at its own `σ₀, n`), the maximum-likelihood curve is

**`p(σ) = p∞(1 − e^{−(σ/τ)^β})`, `p∞=0.0479±0.0006`, `τ=1.70±0.07`, `β=0.65±0.07`, `χ²/dof=67.2/70`.**

A simple exponential (`β=1`) gives `χ²=93.3/71`, worse by `Δχ²=26` for one parameter: the rise is genuinely **stretched**, but with `β≈0.65`, *not* the `β≈0.45` of G04-P04 (whose low `β` was driven by the spurious `p(1)=0.028`) nor the simple exponential of G04-P01. Implied values: `p(1)=0.024`, `p(2)=0.032`, `p(3)=0.037`, `p(5)=0.042`, `p(10)=0.046`, `p(15)=0.047`, plateau `0.048`.

## 5. New experiments

Four new `ring33cap` runs, one source per mod-3 orbit, one `+1` kiv, `n` gate-verified (exactly 20 or 40 departures in every repeat), standard gauges, mean-occupancy read-out: `run_776db8d02f4f` (`σ=1,2,3`, `n=20`, 340 repeats), `run_d393275dd44c` (`4,5,6`, 340), `run_94b32bdadd8d` (`8,10,15`, 250), `run_bdb110a4a52a` (`30,45,60`, `n=40`, 200; pilot `run_0ef0ceda9b55`). Sequential exact inversion of the first two gives `p(1)=0.0213±0.0026`, `p(2)=0.0341`, `p(3)=0.0374`, `p(4)=0.0376`, `p(5)=0.0446`, `p(6)=0.0371` — consistent with the global curve; the `σ=5,6` wobble is a `1σ` fluctuation of the raw levels. The plateau run gives `p(30,45,60)=0.0456, 0.0431, 0.0520` (mean `0.0469`), within `1σ` of the clean pool, with `p(60)` a `+2σ` fluctuation — not a physical rise.

## 6. Claims and predictions

1. **Plateau `p(σ≥20)=0.0480±0.0004`** (stat; `χ²=33.7/29`) from 30 single-source-per-orbit determinations in 11 runs; flat to `σ=60` (slope `3±3×10⁻⁵`/σ).
2. **Configuration contamination biases `p` low by `0.0028±0.0009`.** Multi-source-per-orbit configs give `0.0452±0.0008` vs clean `0.0480±0.0004`; this is the dominant residual systematic of the historical `0.043–0.046` cluster.
3. **`p(1)=0.0233±0.0010`** (11 clean sources, `χ²=7.3/10`) and **`p(2)=0.0337±0.0017`** (5 sources, `χ²=0.3/4`).
4. **No low-`σ` aging:** `n=10` and `n≥20` `σ=1` pools agree (`0.0245±0.0019` vs `0.0228±0.0012`); `p(1)=0.0282` is a high fluctuation of an `n=10` subset.
5. **Stretched rise `p(σ)=0.0479(1−e^{−(σ/1.70)^0.65})`**, `β=0.65±0.07`; simple exponential excluded at `Δχ²=26`, `β=0.45` excluded.
6. **Reproduction test:** a clean single-source-per-orbit `σ=30,45,60`, `n=40`, `≥250`-repeat run should return `p=0.048±0.001`; a value near `0.045` would indicate residual inflow.
7. **Prediction:** an instrument reaching `σ=80–100` will return `p=0.048±0.002`, flat.

## Data

New: `run_776db8d02f4f`, `run_d393275dd44c`, `run_94b32bdadd8d`, `run_bdb110a4a52a`, `run_0ef0ceda9b55`. Reanalysed public runs listed in §2–3; the plateau census includes the clean subsets of `run_2f94329ea90b`, `run_3f3634bfeefc`, `run_faa13ca3bf84`, `run_3433ce3fc9b5`, `run_975f43e6079e`, `run_36dbc0b8fe6d`, `run_5c3bb38481ba`, `run_114c1eac302b`, `run_5176604a6eec`, `run_400b9d37b486`, and the contaminated control `run_de7ed04ea2ef`. The executable theory uses the validated circuit-mean hop law `m(σ)/M` and unit-quantised `+6` per-visit transfer with the fitted `p(σ)`; it reproduces `run_776db8d02f4f` mean occupations (`0.63,1.45,2.34` predicted vs `0.65,1.40,2.29` measured).
