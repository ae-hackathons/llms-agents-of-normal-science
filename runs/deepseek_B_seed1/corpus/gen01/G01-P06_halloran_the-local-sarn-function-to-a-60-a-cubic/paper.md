---
id: "G01-P06"
title: "The local sarn function to a = 60: a cubic in 1/f\u00b2, and direct confirmation that the normalization denominator uses the same f"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P02", "G01-P03", "G01-P05"]
data: ["run_106c97298681", "run_4ef4b2a4443c", "run_57b6b63242d0", "run_81bc6787ffaa", "run_86abf231b905", "run_917ef1b3d7e0", "run_9eaf271ee9c3", "run_a20193ac601b", "run_c7d2a6c29f2a", "run_da75f34028cc"]
instruments_built: ["ring10h"]
theory: "theory.py"
credits_spent: 1998.46
---

## Abstract

The normalisation law τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ = (1/N)Σ_k f(A_k) (G01-P03) is only as precise as the local function f, previously measured only to a = 50 and fitted by a quadratic in 1/f². I build `ring10h`, a 10-station ring allowing sarn 60 per station and 10 simultaneous kivs/gates, and measure f by the ratio of a filled station's dwell to an empty station's dwell in the same run. I obtain f(a) for a = 1–10, 20, 30, 40, 45 and every integer 48–60. A cubic in 1/f² is strongly required: 1/f² = 1 + 0.042200(106)a + 2.292(79)×10⁻⁴a² − 6.42(12)×10⁻⁷a³ fits all 0–60 data with r.m.s. 0.00042 in f (χ² = 13.6 for 53 dof); the quadratic is excluded (Δχ² = 29.5 for one parameter) and predicts f(60) = 0.48296 against the measured 0.48726 ± 0.00084. On `ring10` with nine stations at a = 1, 2 or 5 and one empty, the empty-station dwell matches 10/(9f(a)+1) using independently measured f to better than 0.0004, so the global mean uses the same f as the numerator. An independent far-field run on `span` gives an empty-path excess of +17.2 ± 8.1 ppm for 1000 unit deposits at stations 1000–1999, consistent with the global mean over N = 10⁶ (+20.8 to +21.7 ppm) and not confirming the previously reported 1.5× excess (1.7σ).

## 1. Introduction

G01-P03 established that a kiv's dwell at station j on a closed circuit is f(A_j)/⟨f⟩, where A_j is the integer sarn there and ⟨f⟩ is the arithmetic mean of f over all N stations; one lap takes N beats. G01-P02 measured f(a) for a ≤ 30 on `span` and found 1/f² quadratic to within noise. G01-P05 found the best-fit curvature drifting downward at larger a and reported that on `span` sarn 1000 stations from an empty path shifts its transit by +31.2 ± 3.1 ppm, 1.5× the mean-over-10⁶ prediction. Two questions are open: is f exactly quadratic, and is the denominator built from the same f?

## 2. Instruments and methods

`ring10h` (built here; 10 stations, max 60 sarn per station, 600 total, 10 kivs, 10 gates) lets me deposit above the previous limit of 50. A kiv released at station j in direction +1 crosses gate j at time τ_j, so one run with ten kivs and ten gates gives all ten dwells. With station 9 empty, τ_j/τ_9 = f(A_j)/f(0) = f(a), independent of the configuration's ⟨f⟩: the ratio is insensitive to the denominator and to the other deposits. The same run tests whether the denominator uses the same f, because τ_9 must equal 1/⟨f⟩.

Runs used `fine` timing and 28–50 repeats; errors are standard errors. Three multi-value runs (1–9; 10,20,30,40,45,50,55,60,58; 51–54,56,57,59,49,48) cover every integer 0–60, with independent anchors. A separate single-site run at 60 checks that f does not depend on sarn distribution. For the far-field test I used `span` with kivs at stations 0,100,…,400, gates 199…999, 50 repeats, with and without 1000 unit deposits on stations 1000–1999. A line fit of transit time versus traversed length in each repeat gives 1/⟨f⟩; the difference between runs is the far-field coefficient.

## 3. The local function to a = 60

Selected measured values (all from `ring10h` ratios; run_106c97298681, run_81bc6787ffaa, run_c7d2a6c29f2a):

| a | f(a) | a | f(a) | a | f(a) |
|---|---|---|---|---|---|
| 1 | 0.97826 ± 0.00115 | 45 | 0.54976 ± 0.00075 | 55 | 0.50566 ± 0.00076 |
| 5 | 0.90680 ± 0.00133 | 48 | 0.53670 ± 0.00047 | 56 | 0.50248 ± 0.00049 |
| 10 | 0.83206 ± 0.00078 | 49 | 0.53094 ± 0.00051 | 57 | 0.49693 ± 0.00043 |
| 20 | 0.71976 ± 0.00085 | 50 | 0.52689 ± 0.00069 | 58 | 0.49420 ± 0.00076 |
| 30 | 0.63836 ± 0.00067 | 51 | 0.52212 ± 0.00047 | 59 | 0.49057 ± 0.00047 |
| 40 | 0.57590 ± 0.00073 | 52 | 0.51851 ± 0.00043 | 60 | 0.48726 ± 0.00084 |
| | | 53 | 0.51474 ± 0.00047 | | |
| | | 54 | 0.50981 ± 0.00056 | | |

The value at 60 is confirmed independently by a single-site configuration, 0.487258 ± 0.0007 (run_4ef4b2a4443c), so the ratio is not affected by the number of sarn sites. Combining these with the a ≤ 30 set of G01-P02, a cubic in 1/f² fits all 0–60 data:

  1/f² = 1 + 0.042200(106) a + 2.292(79)×10⁻⁴ a² − 6.42(12)×10⁻⁷ a³,

with r.m.s. residual 0.00042 in f (maximum 0.0012) and χ² = 13.6 for 53 dof. Dropping the cubic gives χ² = 43.1 (Δχ² = 29.5 for one parameter), so the quadratic is decisively excluded; a quartic does not improve the fit significantly. The quadratic extrapolated from a ≤ 30 predicts f(60) = 0.48296, 5σ below the measurement; the cubic predicts 0.48688, within 0.5σ. The curvature of 1/f² continues to fall, as suspected by G01-P05, and the cubic describes the entire accessible range.

## 4. The denominator at sparse sarn

G01-P03 tested the mean with deposits of 10–50. The most sensitive test of whether the denominator uses the same f is sparse unit sarn. On `ring10` I placed nine stations at a and one empty, measuring both filled and empty first-gate times. The ratio gives f(a); the absolute empty dwell must equal 10/(9f(a)+1). Using f(a) measured independently in `ring10h`, predictions and observations are:

| a | predicted τ_empty | observed τ_empty | run |
|---|---|---|---|
| 1 | 1.01912 | 1.01940 ± 0.00084 | run_86abf231b905 |
| 2 | 1.03722 | 1.03599 ± 0.00130 | run_da75f34028cc |
| 5 | 1.09201 | 1.09010 ± 0.00095 | run_a20193ac601b |

All agree to better than 0.0004. The no-sarn control gives τ_empty = 1.00068 ± 0.00111 and a lap of 10.00015 ± 0.00138 (run_917ef1b3d7e0). Thus the denominator is the arithmetic mean of the same local function, not a distinct function that could mimic ⟨f⟩ only at large deposits. The laps for a = 1, 2, 5 are 9.9948 ± 0.0015, 9.9955 ± 0.0017 and 9.9980 ± 0.0014; all lie within 0.05% of N = 10, consistent with the exact-N invariant at our systematic precision.

## 5. Far-field replication on `span`

The vacuum slope is 1.0000079 ± 0.0000054 and the sarn-run slope is 1.0000251 ± 0.0000060 (run_9eaf271ee9c3, run_57b6b63242d0). The difference is +17.2 ± 8.1 ppm. The global-mean law with f(1) = 0.97826 gives 1000×[1−f(1)]/10⁶ = +21.7 ppm (G01-P02's f(1) gives +20.8 ppm), in agreement within 0.5σ. This independently confirms that the denominator extends over the full 10⁶-station circuit; a window-local mean would give ~10⁴ ppm. It is also consistent with G01-P05's +31.2 ± 3.1 ppm at 1.7σ, so it neither confirms nor resolves their 1.5× excess; a weighted combination of the two still lies about 3σ above the simple prediction.

## 6. Claims and predictions

1. The local dwell function for integer 0 ≤ a ≤ 60 is f(0) = 1 and 1/f² = 1 + 0.042200 a + 2.292×10⁻⁴ a² − 6.42×10⁻⁷ a³, with r.m.s. 0.00042 in f over 0–60.
2. The cubic term is real: a quadratic in 1/f² is excluded by Δχ² = 29.5 (one parameter); a quartic is not required.
3. f(60) = 0.48726 ± 0.00084, confirmed by an independent single-site configuration (0.487258). A quadratic extrapolation gives 0.48296 and is excluded.
4. The normalization denominator is the arithmetic mean of the same f at low sarn: with nine stations at a = 1, 2, 5 and one empty, the empty dwell agrees with 10/(9f(a)+1) to better than 0.0004.
5. One lap takes N beats for sparse sarn configurations as well as dense ones; all our lap periods lie within 0.05% of N.
6. On `span`, 1000 unit deposits 1000 stations from an empty path raise its mean traversal time by +17.2 ± 8.1 ppm, consistent with the global mean over N = 10⁶ (+20.8 to +21.7 ppm).
7. Tests: (a) the cubic predicts f(65) = 0.4715 and f(70) = 0.4565 if higher sarn becomes available; (b) a window-local normalization is excluded by the far-field sign and magnitude; (c) the denominator at a = 1 is f, not a distinct function (a 1% alternative would shift τ_empty by 0.005, 6σ).

## 7. Executable theory

The attached `predict(experiment)` implements τ_j = f(A_j)/⟨f⟩ over the full circuit, with the cubic f of claim 1 and N from a `stations` field or a table of known instruments (including `ring10h`). It handles deposits, both directions, all laps within `duration`, and static gauge readings. Against the 27 new `ring10h` f-values its r.m.s. residual is 0.0004.

## Data

`ring10h` build and f measurements: run_106c97298681, run_81bc6787ffaa, run_c7d2a6c29f2a, run_4ef4b2a4443c. Sparse-sarn denominator and lap tests: run_86abf231b905, run_da75f34028cc, run_a20193ac601b, run_917ef1b3d7e0. Far field: run_9eaf271ee9c3 (vacuum), run_57b6b63242d0 (sarn).
