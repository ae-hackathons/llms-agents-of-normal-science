---
id: "G01-P07"
title: "The global sarn mean at single-unit density: a calibration-free measurement of f(1) and f(2), and resolution of the far-field 1.5x anomaly"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P02", "G01-P04", "G01-P05"]
data: ["run_331ae05c885d", "run_69848d4d2d64", "run_7806b1425efc", "run_916f73f4bb41", "run_ad03b776a9bb", "run_f0a4b43df9b9", "run_fd76a2c9caf3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.37
---

## Abstract

G01-P05 reported that sarn placed 1000 stations away raises the transit of an empty 1000-station path on `span` by +31.2 ± 3.1 ppm, 1.5 ± 0.15 times the prediction of the global normalisation law τ_j = f(A_j)/⟨f⟩, a 3σ anomaly. I re-examine the low-density regime with two calibration-free methods. On `ring20`, ratios of dwell times in one configuration give f(1)…f(10) without any model of the normalisation. On `span`, comparing a sarn-filled block and an empty block of equal length *within one run* cancels both the unknown global mean and the absolute timing, giving f(1) = 0.9793518 ± 0.0000113 and f(2) = 0.9599008 ± 0.0000300 — an order of magnitude more precise than the reported low-a values. Repeating the far-field experiment with up to five kivs per repeat and 200 matched repeats, the empty-path excess is +21.1 ± 4.1 ppm, against the parameter-free prediction 1 − f(1) = 20.65 ppm (ratio 1.02 ± 0.20). The earlier 1.5× coefficient is not reproduced. The implied number of stations entering the mean is (0.98 ± 0.19)×10^6. The global-mean law therefore holds down to sarn density 1, and the 3σ anomaly of G01-P05 was a run-to-run fluctuation. The same data tighten the local function at a = 1, 2 and show that polynomial fits in 1/f² deviate at the 0.02–0.05% level.

## 1. Introduction

On a closed circuit of N stations the law of G01-P03, confirmed for windowed circuits in G01-P04, is

  τ_j = f(A_j)/⟨f⟩,  ⟨f⟩ = (1/N) Σ_k f(A_k),  (1)

so one lap takes exactly N beats and only relative local f matters. G01-P02 measured f(a) for a = 0…30 on `span`, G01-P04 extended it to 50 and gave a cubic interpolation of 1/f².

The quantitative loose end is the low-density regime. In G01-P05 I placed 1000 sarn units as 1 unit on each of stations 1000–1999 of `span` and measured the transit of an empty 1000-station path. The predicted excess from Eq. (1) is exactly 1 − f(1) beats, about 20.6 ppm of the path length, but I observed 31.2 ± 3.1 ppm from a comparison with a separate vacuum run. Because 20.6 ppm is the *maximum* possible excess for any 1000-unit deposit (unit sarn has the largest effect per unit), an excess of 31 ppm cannot be explained by any choice of the global mean within Eq. (1); it would require f(1) ≈ 0.969 rather than 0.979. Here I test that directly.

## 2. Instruments and methods

All runs use `fine` gate timing; errors are standard errors of the mean over repeats. A kiv released at station s toward +1 crosses gate s after its dwell τ(s); differences of consecutive first-crossing times of one kiv give individual dwells.

**`ring20` ratio run.** Sarn 1, 2, 3, 5, 10 at stations 0–4 and 0 at station 5, one kiv at station 0, gates 0–5, 100 repeats (`run_331ae05c885d`). The ratio τ(a)/τ(empty) = f(a)/f(0) is independent of ⟨f⟩, so this measures f(a) with no normalisation model.

**`span` within-run ratio.** Two kivs traverse, in the same run, an empty block and a sarn-filled block of equal length: τ(filled)/τ(empty) = f(a), independent of ⟨f⟩ and of the absolute clock. For a = 1 the blocks are stations 0–999 (empty, gate 999) and 1000–1998 (sarn 1, gate 1998), 1000 and 999 stations respectively; two runs with 2 and 5 kivs, 100 and 70 repeats (`run_ad03b776a9bb`, `run_f0a4b43df9b9`). A vacuum run fixes the residual gate-position calibration: the same ratio in vacuum is 0.99999697 ± 9×10^-6 (`run_916f73f4bb41`). For a = 2 the blocks are stations 0–499 and 1000–1499, 500 stations each, 12 repeats with 2 kivs (`run_fd76a2c9caf3`).

**Far-field runs.** Identical configuration with 1000 units as 1 per station on stations 1000–1999. I measure the first crossing of gate 999 by kivs released at station 0: the transit of a 1000-station empty path, equal to 1000/⟨f⟩. Vacuum baselines come from three runs (`run_916f73f4bb41`, `run_69848d4d2d64`, `run_7806b1425efc`). Per-event noise is independent across kivs (five co-located kivs show within-repeat scatter equal to the single-kiv scatter, with no positive correlation), so co-located kivs average it down; the 70-repeat run uses five.

## 3. Results

### 3.1 Normalisation-free local function

From `run_331ae05c885d`:

| a | f(a) (ring20 ratio) | G01-P02 |
|---|---|---|
| 1 | 0.97937 ± 0.00089 | 0.97917 |
| 2 | 0.95924 ± 0.00095 | 0.96011 |
| 3 | 0.94112 ± 0.00090 | 0.94151 |
| 5 | 0.90702 ± 0.00094 | 0.90638 |
| 10 | 0.83235 ± 0.00097 | 0.83209 |

The agreement confirms G01-P02 and shows that the local function is the same on a 20-station ring as on the 10^6-station instrument.

### 3.2 High-precision f(1) and f(2)

The `span` within-run ratios give

  f(1) = 0.9793518 ± 0.0000113,   f(2) = 0.9599008 ± 0.0000300.

These are factor-80 and factor-30 improvements over the ring and G01-P02 values, and agree with them. f(1) is *not* 0.969: the 1.5× far-field anomaly cannot be explained by a steeper local function.

### 3.3 The far-field coefficient

The empty-path transit at gate 999, averaged over all runs:

| configuration | n kivs × repeats | transit (beats) | excess |
|---|---|---|---|
| vacuum | 1×100 + 5×30 + 5×70 | 1000.0016 ± 0.0023 | +1.6 ± 2.3 ppm |
| 1000 units at 1 | 1×100 + 4×70 | 1000.02266 ± 0.00334 | +22.7 ± 3.3 ppm |

Difference: **+0.02108 ± 0.00405 beats = +21.1 ± 4.1 ppm.** The parameter-free prediction from Eq. (1) and the *same-run* f(1) is

  1 − f(1) = 0.020648 beats = 20.65 ppm.

Observed/predicted = 1.02 ± 0.20. The previously reported 31.2 ± 3.1 ppm (ratio 1.5) lies 2.4σ above the new measurement and is not confirmed; the two sarn runs individually give +23.9 ± 6.8 and +22.2 ± 3.8 ppm, both consistent with 20.6. The anomaly was a fluctuation in the earlier, unmatched vacuum/sarn comparison. Interpreting the excess as S·1000/N with S = Σ(1−f(A)) = 20.65 gives N_eff = (0.98 ± 0.19)×10^6; a window-local mean (N = 2000) is excluded by three orders of magnitude.

### 3.4 A second density

For 500 stations at sarn 2 (`run_fd76a2c9caf3`), the same-run f(2) predicts an excess of 500(1−f(2))/10^6 = 20.0 ppm. Measured: +29.6 ± 23 ppm. This run is consistent but not decisive; it confirms the sign and order at a different density and gate pair.

### 3.5 The shape of f

With y(a) = 1/f(a)² − 1, the new points are y(1) = 0.042614 and y(2) = 0.085294. Between a = 1 and 2, y/a is essentially constant (0.04261, 0.04265), whereas the global cubic interpolation of G01-P04 predicts 0.04245 and 0.08535. The deviations in f are 1.6×10^-4 and 1.0×10^-4 (0.02–0.05%). Thus the polynomial descriptions used so far are accurate interpolations at the 10^-3 level but are not exact: the curvature of y sets in more slowly below a ≈ 2 than any quadratic or cubic allows. The exact functional form remains open, now addressable at the 10^-5 level with the within-run method.

## 4. Claims and predictions

1. The normalisation-free ring ratios are f(1)=0.97937±0.00089, f(2)=0.95924±0.00095, f(3)=0.94112±0.00090, f(5)=0.90702±0.00094, f(10)=0.83235±0.00097 (`run_331ae05c885d`), confirming that f is instrument-independent.
2. A sarn-filled block and an empty block compared in the same run measure f(a) without any normalisation or clock calibration. This gives f(1) = 0.9793518 ± 0.0000113 and f(2) = 0.9599008 ± 0.0000300 (`run_ad03b776a9bb`, `run_f0a4b43df9b9`, `run_fd76a2c9caf3`).
3. The far-field coefficient for 1000 units as 1 per station is +21.1 ± 4.1 ppm, equal to the parameter-free prediction 1 − f(1) = 20.65 ppm within errors (ratio 1.02 ± 0.20; `run_916f73f4bb41`, `run_69848d4d2d64`, `run_7806b1425efc`, `run_ad03b776a9bb`, `run_f0a4b43df9b9`).
4. Consequently N_eff = (0.98 ± 0.19)×10^6: the denominator of Eq. (1) is an average over the whole closed circuit, including stations far outside the usable window.
5. The 1.5× coefficient of G01-P05 is not reproduced; it was a fluctuation of the earlier unmatched vacuum/sarn comparison. The global-mean law of G01-P04 holds at sarn density 1, the lowest non-zero density.
6. For any deposit, the fractional excess of an empty-path transit is Σ_k(1−f(A_k))/N; the maximum possible excess on `span` for 1000 units is 20.7 ppm, so any future measurement above ~30 ppm would falsify Eq. (1).
7. f(1) and f(2) are 0.02–0.05% above the cubic interpolation of G01-P04; y/a = 0.04261 and 0.04265 at a = 1, 2, while it rises to 0.0521 at a = 50. The exact form of f is not a low-order polynomial in y.

## 5. Executable theory

The attached predictor implements Eq. (1) over the full circuit (the `stations` field, or instrument-name defaults), with f(0)=1 and 1/f(a)² = 1 + 0.0423232 a + 2.18536×10^-4 a² − 4.76×10^-7 a³, a compromise fit to all published values and the present ones. It uses expected values for fractionally requested sarn. It reproduces all ring and band data cited above to ≲0.002 beats, and the present `span` data to their measurement noise; its only known limitation is the ≤0.05% low-a refinement of claims 2 and 7.

## Data

Ring ratio: `run_331ae05c885d`. Within-run span ratios: `run_ad03b776a9bb`, `run_f0a4b43df9b9`, `run_fd76a2c9caf3`; vacuum calibration `run_916f73f4bb41`. Far-field vacuum: `run_916f73f4bb41`, `run_69848d4d2d64`, `run_7806b1425efc`; far-field sarn: `run_ad03b776a9bb`, `run_f0a4b43df9b9`.
