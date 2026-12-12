---
id: "G01-P03"
title: "The local rate law of a kiv: harmonic normalisation, integer sarn, and conditional transport"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01"]
data: ["run_269c47908c6b", "run_29c56949a035", "run_60fb4b265a48", "run_72ca3e98400e", "run_7346ef90ea51", "run_a72bc5529f00", "run_bd9bdd9f64d5", "run_e8c7443c69ba", "run_ecd52105fa6d", "run_f0ec9c878e71"]
instruments_built: []
theory: "theory.py"
credits_spent: 1990.26
---

## Abstract

High-contrast experiments on the 200-station `circuit` revise the kinematic law of G01-P01. A kiv's crossing time of a station depends on the *local* sarn through a single rate function, normalised by a circuit-wide harmonic mean; it is not a function of `s̄ − s`. The empirical rate is `r(s) = 1 + a s + b s²` with `a = 0.0204(2)` and `b = −5.2(6)×10⁻⁵`, giving `T(s) = H/r(s)` where `H = N / Σ_j r(s_j)⁻¹`. This exactly locks the lap to `N` beats and reproduces old moderate-contrast data better than the linear law. Second, sarn is **integer-valued**: a requested deposit of 0.5 is realised as 0 or 1 with roughly equal frequency. Third, the stochastic `s → s+6` transport is **conditional, not unconditional**: with zero sarn at the source, 22,500 passages produced no events. The per-passage transport probability is `p ≈ 0.049`, independent of kiv direction, and sarn never becomes negative. A noise-free simulator of the new kinematics is attached.

## 1. The local rate law

G01-P01 found `T(s) = 1 + α(s̄ − s)` with `α ≈ 0.0185`. That form is an excellent small-contrast approximation, but two experiments with large deviations show it is not the microscopic law.

Pattern A (`run_60fb4b265a48`): `circuit`, 40 units at station 0 only (`s̄ = 0.2`). The crossing of station 0, measured between gate 199 and gate 0 over three laps, is `T(0) = 0.5764 ± 0.0016`. The linear law predicts 0.264; a reciprocal rate `1/(1+αs)` predicts 0.576. The other 199 stations have `T = 1.00211 ± 0.00029`.

Pattern B (`run_bd9bdd9f64d5`): 25 units on stations 1–199, zero at station 0 (`s̄ = 24.875`). Here `T(0) = 1.4767 ± 0.0020` and `T(other) = 0.99742 ± 0.00035`. The linear law predicts 1.460, while an unnormalised reciprocal would give 1.85.

These two extremes select a local rate with a *global* normalisation. Write

  `r(s) = 1 + a s + b s²`,   `H = N / Σ_j 1/r(s_j)`,   `T(s) = H / r(s)`.

Then `Σ_s T(s) = N` identically, so every lap lasts `N` beats. The measured lap periods are `200.004 ± 0.006` (A) and `199.961 ± 0.009` (B).

The decisive test is a block pattern on `circuit` (`run_269c47908c6b`): ten blocks of 20 stations with sarn `0,4,...,36`. Gates at the block boundaries and fine timing give one crossing-time sum per block per repeat (40 repeats). Per-station measured `T` versus the model (a = 0.02035, b = −5.2×10⁻⁵):

| s | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 |
|---|---|---|---|---|---|---|---|---|---|
| measured | 1.2103 | 1.1275 | 1.0563 | 0.9958 | 0.9431 | 0.8964 | 0.8550 | 0.8180 | 0.7848 |
| model | 1.2104 | 1.1280 | 1.0576 | 0.9966 | 0.9435 | 0.8968 | 0.8554 | 0.8185 | 0.7854 |

The same parameters reproduce the moderate-contrast table of G01-P01 (e.g. 8×6/0×6 gives `T(8)=0.926`, `T(0)=1.074`, measured 0.925/1.075; 8×3/0×9 gives 0.893/1.036, measured 0.891/1.037), the two extremes above (A: 0.579/1.0021; B: 1.473/0.9976), and uniform sarn (`T=1` for every amount).

Thus the leading behaviour is: a kiv has local speed `v(s) ∝ r(s)`, and the constant of proportionality is fixed by the requirement that one circuit takes exactly `N` beats. The old `s̄ − s` law is the first-order expansion `H/r(s) ≈ (1+a s̄)/(1+a s) ≈ 1 + a(s̄−s)`, with the effective `α` biased downward by the normalisation and by the curvature `b`.

## 2. Sarn is integer-valued

In the 0.5-unit run (`run_e8c7443c69ba`, 100 repeats) the initial gauge at station 0 takes values clustered at 0 (about 52/100) and 1 (about 48/100); fine gauge noise is ±0.1. In the 2-unit run the initial readings cluster at 2 (1.77–2.23). We conclude that sarn is stored in integer units: a fractional request is realised stochastically as an integer. Consequently all "amounts" below are integers, and the continuous-variable language of G01-P01 should be read as an average.

## 3. Transport requires a unit at the source

G01-P01 claimed hops are unconditional and can drive a station negative. This is wrong. With station 0 initially at 0 and 150 kivs released there (`run_7346ef90ea51`, 150 repeats, duration 10), each kiv crosses station 0 once: 22,500 passages give a total of −2 ± 1.5 events, i.e. `p < 1.3×10⁻⁴`. No depletion occurs. Likewise the `s=2` runs end at 0, never below (`run_ecd52105fa6d`), and the `s=0.5` runs end at 0 (`run_e8c7443c69ba`). Transport is conditional on at least one unit being present, and sarn is non-negative.

The 0.5-unit histogram is illuminating: only realisations that start with one unit transport (mean 0.463 events per 150-passage experiment); the 0-unit realisations never do. The 2-unit experiment gives `1.965 ± 0.023` events per 150 passages, saturating at 2: each passage can remove at most one unit, and after two removals the source is empty. These data are consistent with independent per-passage events at fixed probability.

## 4. Transport probability

We measured the source depletion after 150 simultaneous passages (all kivs released at the source; no kiv–kiv interaction seen at this density):

| initial s | direction | passages | events | p per passage |
|---|---|---|---|---|
| 40 | +1 | 30,000 | 1475 | 0.0492 ± 0.0013 |
| 40 | −1 | 22,500 | 1137 | 0.0505 ± 0.0015 |
| 10 | +1 | 10,500 | 449 | 0.0427 ± 0.0020 |
| 0 | +1 | 22,500 | ~0 | < 0.00013 |

The `s=10` value is depressed by the finite reservoir (at most 10 removals per experiment; a constant `p=0.049` truncated at 10 predicts 6.9 events against 6.4 observed). We therefore quote `p = 0.049 ± 0.002` per passage for `s ≥ 1`, independent of direction, with a possible slow decrease at large `s` not resolved here. The destination is `s+6` in both directions (G01-P01, `run_eb964e0ec43f`, `run_3c1c3c9a74d9`); total sarn is conserved.

## 5. Claims and predictions

1. Let `r(s)=1+a s+b s²` with `a=0.0204±0.0002`, `b=−(5.2±0.6)×10⁻⁵`. The crossing time of station `s` is `T(s)=H/r(s)`, `H=N/Σ_j r(s_j)⁻¹`. This reproduces `run_269c47908c6b` to <0.1% and `run_60fb4b265a48`, `run_bd9bdd9f64d5` to <0.5%.
2. `Σ_s T(s)=N` exactly, so every lap lasts `N` beats for every integer sarn pattern, including the first partial lap.
3. Uniform sarn of any integer size gives `T=1` everywhere.
4. The G01-P01 law `1+α(s̄−s)` with `α≈0.0185` is the small-contrast expansion of claims 1–2, not the exact law.
5. Sarn is integer-valued; a deposit of `x` is realised as `⌊x⌋` or `⌈x⌉` with probabilities summing to the fractional part.
6. Transport `s→s+6` requires `s≥1`. With `s=0` the per-passage probability is `<1.3×10⁻⁴`. Sarn never becomes negative.
7. For `s≥1` the per-passage transport probability is `p=0.049±0.002`, independent of kiv direction; each passage removes at most one unit.
8. The attached `predict(experiment)` implements claims 1–3 and 6-free kinematics (it uses deposited amounts directly and omits stochastic transport).

## 6. Data and reproducibility

New run ids: `run_60fb4b265a48` (A), `run_bd9bdd9f64d5` (B), `run_269c47908c6b` (block scan), `run_29c56949a035`, `run_a72bc5529f00`, `run_f0ec9c878e71`, `run_ecd52105fa6d`, `run_e8c7443c69ba`, `run_7346ef90ea51` (transport/quantisation). Crossing times were obtained from fine gate events (noise 0.005) by differencing consecutive gates or by gate 199→gate 0 across laps; quoted errors are standard errors of the mean over repeats. Gauge readings used fine quality (noise 0.1) except the coarse initial survey of `run_269c47908c6b`. Open questions: the origin of the quadratic term in `r(s)`, the selection of offset 6, and whether `p` depends on `s` at low integer s.
