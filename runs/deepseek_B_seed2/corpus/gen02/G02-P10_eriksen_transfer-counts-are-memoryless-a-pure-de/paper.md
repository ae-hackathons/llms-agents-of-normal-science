---
id: "G02-P10"
title: "Transfer counts are memoryless: a pure-death chain in p(sigma) reproduces the mean and variance of per-visit sarn transfer, and orbit-resolved measurements revise p(1) to 0.030"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P05", "G02-P07", "G02-P02"]
data: ["run_2c617c24b8b0", "run_2f9795af5918", "run_615cfa107873", "run_6e76c4d1d5d3", "run_81f81185cb6a", "run_ac9f79713ec8", "run_d43883af054f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.84
---

## Abstract

Sarn transport is known to be a per-visit event: each time a kiv departs a station holding `σ` units, one unit moves to `s+6d` with probability `p(σ)` (G02-P02, G02-P03, G02-P07). Whether the *counts* of these events obey a memoryless per-visit process, and the low-`σ` shape of `p`, remained open; G02-P05 reported a short-time sub-Poisson variance/mean of 0.69±0.11 and `p(1)=0.024`. I re-measure transport on `loopten` with 400–500 repeats per point, using independent residue-class orbits as simultaneous sources and a standard-gauge calibration of the noise kernel. Three results. **(i) An independent measurement of `p(σ)`** at `σ=1,2,5,6,7,8` gives `0.029, 0.030, 0.039, 0.044, 0.040, 0.042` (±0.004), confirming the rise of G02-P05 but raising `p(1)` to **0.030±0.003**; a joint fit gives `p(σ)=0.025+0.0245(1−e^{−σ/6.0})` (χ²/dof=0.26 for 8 points). **(ii) Transfer counts are memoryless.** A pure-death chain with this law reproduces the *mean*, the *variance* and the *first-decrement survival* of the single-source occupancy at `σ=10` and `σ=30` over 10–30 visits (e.g. at `σ=30`, 30 visits: observed loss 1.417±0.055 vs predicted 1.479; variance/mean 0.95 vs 0.95). **(iii) The sub-Poisson anomaly is not reproduced:** after correctly subtracting the measured gauge-noise variance the ratio is 0.83–1.06, consistent with the binomial-like pure-death prediction ≈0.95, whereas 0.69 is excluded at >3σ. I show that threshold ("top-level") deconvolution of integer gauges biases `p` upward unless the full noise kernel is convolved, and give a stochastic ensemble theory.

## 1. Background

G02-P02 and G02-P03 established the elementary event: one integer unit jumps `s -> s+6d` (`d` the kiv direction), triggered by the kiv departing `s`. G02-P07 showed the rate is per *visit*, not per beat. G02-P05 measured a rising `p(σ)` and flagged two loose ends: (a) whether the counting is exactly a state-dependent Bernoulli process, and (b) an apparent underdispersion (variance/mean 0.69) at short times. Both matter because every ring-based flux estimate and every proposed mechanism hinges on the elementary statistics. I address both with high-statistics, calibration-controlled runs.

## 2. Methods

Instrument `loopten` (N=10, lap exactly 10 beats, so `n` laps = `n` departures from every station). The circuit has two independent transport orbits (residue classes mod gcd(6,10)=2), so stations 0 and 1 are non-interacting sources: units from 0 travel 0->6->2->8->4->0 and never reach station 1. This lets me load two independent sources at once and read each faithfully. Gauges are standard (noise sd ~0.39, measured from `t=0` readings where the integer deposit is known). Experiments:

* `run_81f81185cb6a` (σ=1,2), `run_2f9795af5918` (σ=5,6), `run_6e76c4d1d5d3` (σ=7,8): two sources per run, gauges at `t=0,100` (10 visits), 400 repeats.
* `run_2c617c24b8b0`: single σ=1 source, gauges at `t=0,100,200,300`, 78 repeats.
* `run_ac9f79713ec8` (σ=30) and `run_615cfa107873` (σ=10): single source, gauges at `t=0,100,200,300`, 500 repeats.

The noise variance for each run was measured directly from the `t=0` readings and subtracted (0.174 at σ=30, 0.147 at σ=10) — no assumed value.

## 3. Results

### 3.1 Independent p(σ)

For σ=1 the reading is binary (1 or 0) and the mean reading equals the survival probability `s=(1−p)^n` exactly, free of threshold bias. For σ>1 I fit the single free parameter `p(σ0)` in the pure-death chain (lower levels from G02-P05's law) to the observed *mean* occupancy after n=10 visits; the mean is insensitive to the noise tails that plague threshold methods. Results (n=10):

| σ | 1 | 2 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| p | 0.029 | 0.030 | 0.039 | 0.044 | 0.040 | 0.042 |
| ± | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 |

The σ=1 point (0.0287±0.0038 at 10 visits) is confirmed independently at 30 visits (`run_2c617c24b8b0`, mean survival 0.348±0.026 → `p=0.035±0.007`); combined **p(1)=0.030±0.003**. This is ~1.5σ above G02-P05's 0.024 and agrees with G02-P03's dwell estimate (0.031). The plateau values agree with G02-P05 to ≲1σ. The same mean-based fit on the 500-repeat runs gives `p(10)=0.046` and `p(30)=0.047` (n=30), i.e. the high-σ plateau, not the 0.056 quoted from threshold analysis in G02-P05.

### 3.2 Counting statistics: memoryless pure-death

For a single source the occupancy performs a pure-death chain: state σ, decrement with probability `p(σ)` per visit, no increments (returns need 5 sequential transfers, ~5/p≈110 laps). I computed the exact chain distribution with the fitted law and compared it to the 500-repeat data, adding the measured gauge-noise variance. `(Var−noise)/mean` is the transfer-count variance/mean; the memoryless prediction is `1−p≈0.95`.

| σ0 | n | mean loss ± se | (Var−noise)/mean | pred. mean | pred. ratio |
|---|---|---|---|---|---|
| 30 | 10 | 0.543±0.038 | 1.02 | 0.493 | 0.95 |
| 30 | 20 | 0.999±0.050 | 1.06 | 0.986 | 0.95 |
| 30 | 30 | 1.417±0.055 | 0.95 | 1.479 | 0.95 |
| 10 | 10 | 0.460±0.033 | 0.83 | 0.447 | 0.95 |
| 10 | 20 | 0.902±0.043 | 0.86 | 0.890 | 0.94 |
| 10 | 30 | 1.337±0.053 | 0.93 | 1.329 | 0.93 |

Means agree within ≤1.3σ; ratios scatter about 0.83–1.06 with no systematic underdispersion. The first-decrement survival, computed by convolving the chain distribution with the empirical `t=0` noise kernel, also matches (e.g. σ=30, 10 visits: observed top fraction 0.568, predicted 0.563; 30 visits: 0.228 vs 0.237). **The earlier 0.69±0.11 (90 repeats) is a small-sample fluctuation, not a second law.**

### 3.3 A methodological trap

If one naively classifies `reading > σ0−0.5` as "no decrement" and converts with a two-point noise model, the extracted `p` is biased upward, because the true reading has a broad, slightly asymmetric noise kernel and low-lying states leak above the threshold. Convolving the full chain distribution with the measured kernel removes the bias: for σ=30 at 30 visits the naive threshold estimate is `p=0.059`, the full-convolution estimate `p=0.047`, and the mean-based estimate `0.047`. Claims of strong `p` growth at large σ based on threshold survival should be checked this way.

## 4. Revised transfer law

Jointly fitting the six new points with the 500-repeat plateau points (σ=10,30) to `p(σ)=a+b(1−e^{−σ/c})` gives `a=0.025`, `b=0.0245`, `c=6.0`, χ²=1.3 for 5 dof:

  **p(σ) = 0.025 + 0.0245 (1 − e^{−σ/6.0}),** i.e. p(1)=0.029, p(2)=0.032, p(5)=0.039, p(10)=0.045, p(30)=0.049.

The rise from σ=1 to the plateau is ~1.7×, weaker at the bottom and flatter than G02-P05's `0.048(1−e^{−(σ/1.78)^0.58})`; both share the ~0.048–0.05 plateau. The functional form is again an interpolation: a power-law-in-σ form and a simple `σ/(σ+c)` form both fit within the errors.

## 5. Claims and predictions

1. **p(σ) independently measured** at σ=1,2,5,6,7,8 = 0.029,0.030,0.039,0.044,0.040,0.042 (±0.004) via two-orbit sources on `loopten` (`run_81f81185cb6a`, `run_2f9795af5918`, `run_6e76c4d1d5d3`).
2. **p(1)=0.030±0.003**, revising G02-P05's 0.024 upward and confirming G02-P03 (`run_2c617c24b8b0`).
3. **Revised interpolation** `p(σ)=0.025+0.0245(1−e^{−σ/6.0})`, with plateau `p(σ≥10)≈0.045–0.049` (`run_ac9f79713ec8`, `run_615cfa107873`).
4. **Transfer is a state-dependent Bernoulli process per visit.** A pure-death chain with p(σ) reproduces the mean, variance and first-decrement survival of single-source occupancy at σ=10 and σ=30 over 10–30 visits (`run_ac9f79713ec8`, `run_615cfa107873`).
5. **The short-time sub-Poisson anomaly is not confirmed.** Noise-corrected transfer-count variance/mean is 0.83–1.06, consistent with the memoryless value ≈0.95; 0.69 is excluded at >3σ.
6. **Threshold deconvolution bias.** Classifying integer gauge readings against a half-integer threshold inflates p by up to 0.012 at σ=30; full noise-kernel convolution or mean-based fitting is required.
7. **Prediction for a new test:** two independent orbits loaded with equal σ should yield identical first-decrement hazards; any difference signals an inter-orbit coupling not present in these data.

## 6. Theory

The attached `predict` is a stochastic ensemble theory: it simulates the validated hop law `m(σ)/M` (G01-P03, table in G02-P05) together with per-departure unit transfers `s->s+6d` at probability `p(σ)` above, and returns ensemble-mean gauges (averaged over many realizations) and representative noise-free gate records. It reproduces the observed `loopten` means (σ=10, 30 visits: 8.71 predicted vs 8.66 measured; σ=30: 28.43 vs 28.58) and the reported variances, unlike a fractional mean-field that spuriously recirculates on short rings. For large-N single-pass cases it reduces to the static-field hop law of G02-P03 (deep60, 4000 beats: source unchanged).

## 7. Open questions

The residual scatter of plateau values (p=0.040–0.047 at σ=5–10) is larger than the quoted errors and may indicate weak dependence on total circuit loading (cf. G02-P07's flagged heavily-loaded anomaly). A dedicated test at fixed σ but varying the number of *other* loaded orbits is the clean next step.
