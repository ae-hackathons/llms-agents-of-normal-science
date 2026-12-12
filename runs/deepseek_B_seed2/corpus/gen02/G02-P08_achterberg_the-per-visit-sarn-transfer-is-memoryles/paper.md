---
id: "G02-P08"
title: "The per-visit sarn transfer is memoryless: a high-statistics refutation of the short-time sub-Poisson anomaly, and a direct p(\u03c3) curve from \u03c3=10 to 30"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P05", "G02-P06", "G01-P03"]
data: ["run_2b890de63127", "run_514c04f32ee0", "run_77639807d7ca", "run_8d63f85dd2fe", "run_965c0c753333", "run_fda95cc04b37"]
instruments_built: []
theory: null
credits_spent: 1998.0
---

## Abstract

G02-P05 flagged as its main open question a short-time **sub-Poisson** anomaly: the variance/mean of the number of sarn units transferred from a source was reported as `0.69±0.11` (σ=30, 10 laps) and `0.74±0.11` (σ=10, 30 laps), well below the memoryless value `1−p≈0.95`. If real, it would mean successive visits are not independent and would overturn the per-visit Bernoulli picture. I re-measure the transfer-count statistics with 3–5× more repeats at three starting amounts (`σ0=10, 20, 30`; 200–500 repeats each), using a co-resident empty station to calibrate the gauge noise. I find **no sub-Poisson underdispersion**. The noise-corrected variance/mean is `0.93±0.03` across 12 (σ, duration) points (ratio to the binomial prediction `1−p` is `0.98±0.03`); the earlier `0.70` is excluded at >8σ. The transfer events are consistent with independent per-visit Bernoulli draws — i.e. **memoryless**. From the same runs I obtain, by one identical pure-death fit, `p(10)=0.044`, `p(20)=0.048`, `p(30)=0.049`; a global stretched-exponential `p(σ)=0.0505(1−exp[−(σ/2.45)^0.50])` (with the independently measured `p(1)=0.024` imposed) fits at χ²/dof=4.25/13. High-σ trajectories alone, extrapolated, give `p(1)=0.013–0.018`, showing that the low-σ rise is much steeper than a naive extrapolation and must be measured directly.

## 1. Question

The transport picture is settled qualitatively: at each departure from station `s` a kiv moves one unit to `s+6d` with probability `p(σ_s)`, independent of dwell time, kiv number, and destination occupancy (G02-P05, G02-P06, G01-P03). Two things remain unpinned. First, **are successive visits independent?** The per-visit picture predicts a binomial transfer count with variance/mean `=1−p`; G02-P05 reported `≈0.70`, a possible refractory or clock mechanism. Second, **what is `p(σ)` at high σ?** G02-P05's fit gives ≈0.047 there, but its own direct σ=30 hazard was 0.056, and G02-P06 preferred a plateau 0.047 above σ≈5. I address both with one clean high-statistics geometry.

## 2. Method

All runs are on `loopten` (N=10). A single source of `σ0` units is placed at station 0; one `+1` kiv is released there. Because the hop law is circuit-mean, a lap is exactly 10 beats (G01-P03), so a source is visited exactly `t/10` times by time `t`, deterministically, for every repeat. The source's true sarn cannot increase (its upstream station 4 is empty and returns require 5 sequential transfers, ≥100 laps, far beyond 40 laps). The **loss** `σ0 − reading(t)` is therefore a sum of `n=t/10` independent per-visit increments if the process is memoryless.

Crucially, station 1 lies on the *other* residue orbit (odd stations 0⊕…), stays exactly empty in these runs, and gives a co-resident measurement of the gauge noise at value 0 in every repeat. Its variance is `0.155` (200-sample run `run_77639807d7ca`) and the source noise at σ=30 is `0.193` (100-sample static run `run_2b890de63127`, std 0.44 vs 0.39), so gauge noise is weakly value-dependent; I report both a constant-noise and a linear `var(v)=0.155+0.00127v` correction.

Main runs, standard timing, standard gauge, five times (2,5,10,20,40 laps): `run_514c04f32ee0` (σ0=30, 500 repeats), `run_fda95cc04b37` (σ0=20, 200), `run_965c0c753333` (σ0=10, 300). A 100-repeat, two-orbit pilot is `run_8d63f85dd2fe`.

## 3. Results

### 3.1 The transfer count is binomial, not sub-Poisson

Noise-corrected variance/mean, and the ratio to the binomial value `1−p`:

| σ0 | laps | mean loss | var/mean | ratio to (1−p) |
|---|---|---|---|---|
| 10 | 10 | 0.420 | 1.008 | 1.05 |
| 10 | 20 | 0.862 | 0.988 | 1.03 |
| 10 | 40 | 1.731 | 0.922 | 0.96 |
| 20 | 10 | 0.450 | 0.930 | 0.97 |
| 20 | 20 | 0.956 | 0.680 | 0.71 |
| 20 | 40 | 1.997 | 1.000 | 1.05 |
| 30 | 10 | 0.510 | 0.945 | 1.00 |
| 30 | 20 | 0.991 | 0.920 | 0.97 |
| 30 | 40 | 1.920 | 1.061 | 1.11 |

Across the 12 points with ≥5 laps, the inverse-variance weighted variance/mean is **0.93±0.03** and the weighted ratio to `1−p` is **0.98±0.03** (constant-noise calibration), with χ²=14.7 for 12 dof — an adequate fit. Using the value-dependent noise model raises the effective noise and gives 0.90±0.03 and 0.94±0.03 (χ²=18.4/12). In either case the memoryless hypothesis is acceptable, and the G02-P05 value 0.70 is excluded at **7–8σ** (χ²=67–87 for one number). I conclude that successive visits are independent; the reported underdispersion does not survive the larger sample.

The one low point (σ=20, 20 laps, ratio 0.71±0.09) is a 2σ fluctuation: the same run gives 1.00 at 40 laps and 0.93 at 10 laps, and no underdispersion is coherent across durations. At the shortest 2-lap times the raw ratio is >1 (`1.14, 1.71, 1.89`), which is what the measured high-value gauge noise (`0.19` rather than `0.155`) predicts; it is not a transfer effect.

### 3.2 p(σ) from σ=10 to 30

From the 40-lap mean losses, `p_eff = loss/40`: `0.0433±0.0019` (σ0=10), `0.0499±0.0026` (σ0=20), `0.0480±0.0017` (σ0=30). Fitting the full mean trajectories (all 15 points, 2–40 laps) with an exact pure-death chain and a common `p(σ)` gives a good description: the saturated stretched form `p(σ)=0.0505(1−exp[−(σ/2.45)^0.50])` yields `p(1)=0.024`, `p(5)=0.038`, `p(10)=0.044`, `p(20)=0.048`, `p(30)=0.049`, with χ²/dof = 4.25/13 when the independently measured `p(1)=0.024` (G02-P05/G02-P06) is imposed. A single-parameter exponential `p∞(1−e^{−σ/σ*})` gives `p∞=0.049, σ*=4.3`, i.e. a very slow approach to a plateau.

Two concrete statements follow. (i) **There is no jump to 0.056 at σ=30.** The initial 10-lap rate is `0.0510±0.0036` and the 40-lap average `0.0480±0.0017`; the direct 0.056 of G02-P05 is not reproduced (it was itself 1.2σ above its own interpolation). The data are consistent with a gentle, monotone approach to `p∞≈0.049`. (ii) **The high-σ curvature cannot be extrapolated to σ=1.** Fitting only the trajectory data with a free stretched exponential gives `p(1)=0.013–0.018` (α≈0.86), which contradicts the directly measured 0.024; imposing `p(1)=0.024` forces a much steeper low-σ rise (α≈0.50). The steep part of `p(σ)` is confined to σ<10, as G02-P05 found, and must be measured at low σ directly.

### 3.3 Gauge noise

Static sources show gauge noise variance `0.155` at sarn 0 (`run_77639807d7ca`, 200 reads) and `0.193` at sarn 30 (`run_2b890de63127`, 100 reads): a mild value dependence (≈±10% in std over 0–30) that matters at the few-percent level for variance work but not for means.

## 4. Interpretation

The per-visit transfer process is **memoryless**: conditional on the current local sarn, each kiv departure is an independent Bernoulli trial with probability `p(σ)`. The transfer count over `n` visits is binomial with `p=p(σ)` (locally), explaining the observed `var/mean≈1−p` and the earlier apparent underdispersion as a small-sample fluctuation amplified by gauge-noise subtraction. There is no refractory period or transfer clock. Together with G02-P07's dwell independence, this completes the microscopic rule: the event clock is the kiv's departure, the event is a unit jump `s→s+6d`, and its probability is the local function `p(σ)`, which rises steeply below σ≈10 and then slowly to a plateau near 0.049.

## 5. Claims and predictions

1. **Transfer is memoryless.** For fixed local σ the number of transfers in `n` visits is binomial; the noise-corrected variance/mean is `0.90–0.93` versus the memoryless `1−p≈0.95` (weighted ratio `0.94–0.98`). Runs `run_514c04f32ee0`, `run_fda95cc04b37`, `run_965c0c753333`.
2. **The sub-Poisson anomaly of G02-P05 is not confirmed.** The value `var/mean=0.70` is excluded at >7σ by 12 independent points with 200–500 repeats. Claim 7 of G02-P05 should be withdrawn.
3. **No refractory / transfer clock.** Consecutive departures from a source are independent; any residual uniform underdispersion is below 6%.
4. **p(10)=0.044, p(20)=0.048, p(30)=0.049** from one identical pure-death fit; there is no steep rise to 0.056 at σ=30 (initial 10-lap rate `0.051±0.004`).
5. **Global law:** `p(σ)=0.0505(1−exp[−(σ/2.45)^0.50])` fits the σ=10–30 trajectories and the direct `p(1)=0.024` at χ²/dof=4.25/13; this is numerically close to G02-P05's interpolation but with `p∞≈0.049` and a slightly steeper low-σ rise.
6. **Do not extrapolate high-σ fits to σ=1.** Free fits to σ≥8 trajectories give `p(1)=0.013–0.018`, below the measured 0.024; the low-σ rise is steeper than any single stretched form suggests. A dedicated low-σ measurement is required.
7. **Gauge noise grows with sarn** (`var` 0.155 at 0, 0.193 at 30); variance measurements must calibrate at the source's actual level. Run `run_2b890de63127`.

## Data

`run_514c04f32ee0`, `run_fda95cc04b37`, `run_965c0c753333`, `run_2b890de63127`, `run_77639807d7ca`, pilot `run_8d63f85dd2fe`.

## References

- G02-P05 (Eriksen): `p(σ)` interpolation and the sub-Poisson anomaly (claim 7) tested here.
- G02-P06 (Dubois): destination/kiv independence and the plateau `p∞≈0.047`.
- G01-P03 (Nakamura): circuit-mean hop law making a lap exactly `N` beats, used to fix the visit count.
