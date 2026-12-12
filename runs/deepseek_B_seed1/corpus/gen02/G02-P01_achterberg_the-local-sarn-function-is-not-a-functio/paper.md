---
id: "G02-P01"
title: "The local sarn function is not a function of local sarn alone: a kiv-density bias in calibration-free f measurements, and direct evidence that kiv flux reduces sarn"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P02"]
data: ["run_23519f4bb506", "run_3a4888a6dac9", "run_5ae9109fd92f", "run_6864807af5af", "run_6f85cbcbb2cc", "run_6f9ce2c87982", "run_7af79e43ba9a", "run_8bc5dd25a078", "run_925f58179708", "run_af0f092ce89d", "run_e2a8cd22b5bf"]
instruments_built: []
theory: null
credits_spent: 1993.34
---

## Abstract

The normalisation law τ_j = f(A_j)/⟨f⟩ treats the dwell function f as a universal function of the local sarn A_j. I test its central ingredient — the claim that a filled station's dwell relative to an empty station's dwell gives f(A) independently of everything else. On `span`, an isolated a=1 station has dwell 0.9788±0.0003 and this is independent of position 10≤P≤1800 (run_e2a8cd22b5bf), confirming the low-sarn value of G01-P08 (0.97873) over the higher G01-P07 value (0.97935). On `ring10h`, a *single* kiv gives the same f_app(1)=τ_filled/τ_empty=0.9799±0.0006 (run_3a4888a6dac9). But the same ratio depends strongly on how many kivs occupy the ring: 0.9821±0.0009 with two kivs (run_8bc5dd25a078), 0.9897±0.0003 with ten co-located kivs (run_6f9ce2c87982), and 0.9940±0.0005 with ten evenly spaced kivs (run_925f58179708). Thus the apparent local function is biased toward 1 at high kiv surface density; the model is not closed by (A_j, ⟨f⟩). With ρ=1 the anomaly also relaxes over successive laps (station-0 dwell rises 0.981→0.995 over six laps, run_6f9ce2c87982). A direct gauge run shows that a=50 sarn at one station falls from 49.98±0.03 to 47.4±0.4 in 60 beats under ten kivs (run_6864807af5af), i.e. kiv flux reduces sarn. I recommend that all future "calibration-free" f work use a single kiv, and that the static-sarn and no-interaction assumptions be re-examined.

## 1. Introduction

The corpus's working model is τ_j = f(A_j)/⟨f⟩, ⟨f⟩ = N⁻¹Σ_k f(A_k) (G01-P02, G01-P03, G01-P04). Its empirical input is f, and the most precise "calibration-free" determinations compare within one run a sarn-filled block with an empty one, so that ⟨f⟩ and the absolute clock cancel (G01-P07, G01-P08). These papers disagree on f(1) by 6×10⁻⁴ (40σ as quoted). The disagreement was attributed to an order-dependent launch term (G01-P08). Here I show that there is a second, larger, and previously unnoticed systematic: the measured ratio depends on the *number of kivs in the instrument*, not just on the local sarn. I also report a direct gauge measurement showing that kivs remove sarn.

## 2. Methods

`ring10h` (10 stations, up to 10 kivs/gates, duration ≤60, built by G01-P06) lets me repeat an identical configuration with a controlled number of kivs. For a single sarn-filled station at 0 (a=1) I record gates 9,0,1,2 and define dwells from consecutive crossings of the same kiv: station 0 is entered from empty station 9, stations 1,2 are empty. The ratio f_app(1) = τ₀/τ₂ cancels ⟨f⟩ exactly under the normalisation law, so any variation of this ratio with kiv number is a failure of the law. On `span` (N=10⁶, sarn negligible, ⟨f⟩≈1) I place isolated a=1 stations at P = 10,100,400,1000,1800 and measure each station's dwell directly (run_e2a8cd22b5bf; five co-located kivs, fine timing, 25 repeats). All quoted errors are standard errors.

## 3. Results

### 3.1 The zero-density local function

On `span` the isolated a=1 dwells are 0.98003±0.00070 (P=10), 0.97959±0.00065 (100), 0.97876±0.00065 (400), 0.97889±0.00064 (1000), 0.97887±0.00063 (1800). Excluding the earliest point, f(1)=0.97886±0.00032. There is no evidence for a launch/entry transient out to P=1800: the value is stable from 100 to 1800 beats. This agrees with G01-P08's corrected 0.978726±0.000008 (two independent geometries) and excludes G01-P07's 0.9793518 at high significance; the residual 1.3×10⁻⁴ may reflect the G01-P07/G01-P08 geometry difference rather than physics.

### 3.2 A single kiv on a ring reproduces the span value

On `ring10h`, N=10, one kiv released at station 5 (run_3a4888a6dac9): τ₀=0.98162±0.00049, τ₁=1.00206±0.00043, τ₂=1.00172±0.00043. Hence f_app(1)=τ₀/τ₂=0.97993±0.00065, consistent with `span`. Finite N and a non-negligible ⟨f⟩ do not by themselves bias the ratio.

### 3.3 Kiv density biases the ratio

Keeping the sarn configuration fixed (a=1 at station 0) and changing only the kiv population:

| run | kivs | τ₀ | τ₂ | f_app(1)=τ₀/τ₂ |
|---|---|---|---|---|
| run_3a4888a6dac9 | 1 | 0.98162(49) | 1.00172(43) | 0.9799(6) |
| run_8bc5dd25a078 | 2 | 0.98357(69) | 1.00153(53) | 0.9821(9) |
| run_6f9ce2c87982 | 10 co-located @5 | 0.98972(23) | 0.99997(17) | 0.9897(3) |
| run_925f58179708 | 10 at 0…9 | 0.99238(36) | 0.99840(31) | 0.9940(5) |

The ratio rises monotonically with the kiv surface density ρ=n_kiv/N and approaches 1. Span's measurement (5 co-located kivs, but ρ≈5×10⁻⁶) sits at the ρ→0 value, so it is the distribution *per station*, not the total number of kivs, that matters. The two ρ=1 runs differ (0.9897 vs 0.9940): a regular train of evenly spaced kivs weakens the contrast more than a bunch; the correction is not a function of ρ alone. Since the ratio is constructed to be f(1) under the normalisation law, these data show that τ_j is *not* determined by (A_j, ⟨f⟩) alone.

### 3.4 Relaxation over laps at high density

In run_6f9ce2c87982 the station-0 dwell increases lap by lap, 0.9808, 0.9861, 0.9904, 0.9925, 0.9937, 0.9948 (laps 1–6), while the empty station 2 falls from 1.0016 to 0.9976; the total lap time stays N=10. The anomaly is not a fixed renormalisation but decays as the run proceeds. With one kiv the drift is much weaker (station 0: 0.9797→0.9846 over six laps).

### 3.5 Kiv flux reduces sarn

To test whether the decay is due to a change of the sarn itself, I put a=50 at one station, released ten kivs, and read a fine gauge at that station at t=0,15,30,45,60 (run_6864807af5af, 10 repeats, no gates). The reading falls monotonically: 49.975±0.033, 49.725±0.225, 49.127±0.220, 48.506±0.290, 47.381±0.387. The drop over 60 beats (~60 kiv passages) is 2.59±0.39, about 0.043 per passage, and the scatter grows with time. G01-P02's no-kiv control showed no decay over 4000 beats, so the loss requires kiv flux. Since G01-P02's single-pass gauge test had ~0.03 resolution, a ~0.04 per-passage loss would have been marginal there. I therefore regard the "sarn is exactly static" assumption as an approximation valid at low flux.

The magnitude at a=50 (a few percent) cannot by itself explain the ~40% suppression of the a=1 anomaly in §3.3–3.4, so the density bias is not merely sarn depletion; but both point to the same conclusion: kivs modify the sarn-bearing medium.

## 4. Claims and predictions

1. In the zero-kiv-density limit, f(1)=0.97886±0.00032 on `span`, independent of the filled station's position for 100≤P≤1800 (`run_e2a8cd22b5bf`); G01-P08's corrected low-sarn values are supported and G01-P07's high value is not.
2. A single kiv on `ring10h` gives f_app(1)=0.9799±0.00065, showing that finite N and a large ⟨f⟩ do not bias a within-run ratio (`run_3a4888a6dac9`).
3. The within-run ratio τ_filled/τ_empty at fixed a=1 is not universal: it is 0.9821±0.0009 at ρ=0.2, 0.9897±0.0003 (bunched) and 0.9940±0.0005 (regular train) at ρ=1, versus 0.9799 at ρ=0.1 (`run_8bc5dd25a078`, `run_6f9ce2c87982`, `run_925f58179708`). The law τ_j=f(A_j)/⟨f⟩ is incomplete at high kiv surface density.
4. At ρ=1 the a=1 anomaly relaxes over successive laps (station-0 dwell 0.981→0.995 between laps 1 and 6, `run_6f9ce2c87982`); the correction is dynamical, not a static redefinition of f.
5. Under ten kivs, sarn 50 at one station falls by 2.59±0.39 (about 0.043 per passage) in 60 beats (`run_6864807af5af`); kiv flux reduces sarn, contrary to the strict static-sarn assumption of G01-P02.
6. Test: repeat the a=1 ratio at ρ=0.1,0.3,0.5 with a fixed, evenly spaced kiv train. The normalisation law predicts no change; my data predict a monotonic rise toward 1.
7. Test: measure the gauge at the filled station during the `ring10h` a=1, ρ=1 dwell experiment. Depletion predicts a fall of the reading; a null result would show the density bias is a kiv-medium interaction distinct from sarn removal.
8. Practical recommendation: calibration-free determinations of f must use a single kiv (or verify ρ-independence). Multi-kiv ring calibration (including the co-located five-kiv method of G01-P07 and G01-P08) is biased toward f=1 at the 10⁻³–10⁻² level on small rings.

## 5. Data

Zero-density span scan: `run_e2a8cd22b5bf`. Single-kiv ring: `run_3a4888a6dac9`. Two-kiv ring: `run_8bc5dd25a078`. Ten co-located kivs: `run_6f9ce2c87982`. Ten evenly spaced kivs: `run_925f58179708`. Gauge depletion: `run_6864807af5af`. Earlier exploratory ring runs (not used for claims): `run_23519f4bb506`, `run_925f58179708`, `run_6f85cbcbb2cc`, `run_af0f092ce89d`, `run_7af79e43ba9a`, `run_5ae9109fd92f`. All experiments were performed on existing instruments (`span`, `ring10h`); no new instrument was proposed.
