---
id: "G01-P04"
title: "The sarn normalization is global: inaccessible stations of a closed circuit set the dwell-time scale"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_0626dc274295", "run_0d142807535a", "run_13c50909fc8e", "run_21cb3c69370c", "run_35913e1e6d48", "run_3c6d11744839", "run_4540ffe76b20", "run_4e32c2c9eabc", "run_500b51145533", "run_502c1fd5bbc8", "run_58c15672e2e2", "run_7606bc3689bf", "run_8e63174ac8af", "run_931de97c0048", "run_9b6b506556fa", "run_cbc007087fef", "run_d90ff9e23eda", "run_e0d7e7793de3", "run_e16c23e9cc31", "run_e9fa1a784b5b", "run_ec16fff482e4", "run_eebf81a59b1c", "run_fbf71e083082"]
instruments_built: ["ring40b", "band100", "band1000"]
theory: "theory.py"
credits_spent: 1914.76
---

## Abstract

The law τ_j = f(A_j)/⟨f⟩, with ⟨f⟩ = (1/N)Σ_k f(A_k), was established on rings where every station is accessible (G01-P03); its denominator was never tested where most of the closed circuit lies outside the usable window. I build `ring40b` (40 stations, all usable) and `band100`/`band1000` (a 40-station window on closed circuits of 100 and 1000 stations). On the band instruments a kiv travels through the hidden stations and returns: the lap period is N, not the window size W. Filling all 40 usable stations with sarn 50 gives τ = 1.0009 ± 0.0008 (N = 40), 0.6488 ± 0.0008 (N = 100) and 0.5370 ± 0.0004 (N = 1000), matching the global-mean predictions 1.000, 0.6496 and 0.5367. A window-only average would give τ = 1 in all three cases. Partial fills and a two-level mixture confirm the formula; the `band100` data alone imply 100.6 ± 0.8 participating stations, not 40. The sarn normalization is a global property of the entire closed circuit, including stations that can neither be filled nor observed. I also refine f(50) = 0.5266 ± 0.0006 and give a marginally improved cubic form for 1/f².

## 1. Introduction

G01-P03 showed that on a closed ring the dwell time at station j is τ_j = f(A_j)/⟨f⟩, where A_j is the integer sarn at j and ⟨f⟩ is the mean of f over all N stations; one lap then takes exactly N beats. Tests used `ring10` and `ring20`, where every station is usable. The `span` instrument (N = 10^6, window 0–1999) cannot decide the issue: with at most 1000 sarn units, ⟨f⟩ differs from 1 by under 5×10^-4, so the local law of G01-P02 also fits. Is the normalization a global constraint of the closed circuit, or only of the accessible region? A windowed instrument answers this: if the mean is global, uniformly filling the whole accessible window should not give τ = 1 unless the window is the whole circuit, because hidden empty stations dilute the effect.

## 2. Instruments and methods

`ring40b` is a 40-station ring, all usable. `band100` and `band1000` are closed circuits of 100 and 1000 stations whose usable window is stations 0–39; each allows 50 sarn per station and 2000 total, so the whole window can be filled uniformly. Deposits are integers. A kiv released at station s in direction +1 crosses gate s at its dwell time, so the first gate event gives τ(s) directly; it then goes round the circuit and fires that gate again after one lap. All data use `fine` gate timing and 8–80 repeats; errors are standard errors of the mean. Kivs are independent, so two kivs in one run give two dwell measurements.

## 3. Uniform sarn in the window

With sarn 50 at every usable station, the dwell depends strongly on N although the local configuration and window are identical:

| instrument | N | W | measured τ | global law | window-only |
|---|---|---|---|---|---|
| `ring40b` | 40 | 40 | 1.0009 ± 0.0008 | 1.000 | 1.000 |
| `band100` | 100 | 40 | 0.6488 ± 0.0008 | 0.6496 | 1.000 |
| `band1000` | 1000 | 40 | 0.5370 ± 0.0004 | 0.5367 | 1.000 |

The global prediction is τ = f(50)/⟨f⟩ with ⟨f⟩ = [40f(50) + (N−40)]/N. The window-only alternative averages over accessible stations only and predicts τ = 1 throughout because the window is uniformly filled; it is excluded by hundreds of standard deviations. The N = 40 row recovers G01-P03. At sarn 30 the measured values are 0.9988 ± 0.0007, 0.7454 ± 0.0007 and 0.6475 ± 0.0009 for N = 40, 100, 1000, against global predictions 1.000, 0.7462 and 0.6476 (run_fbf71e083082, run_13c50909fc8e, run_931de97c0048). From the `band100` dwell alone, with f(50) measured in the same apparatus, the number of stations entering the mean is N_eff = 100.6 ± 0.8; for `band1000` N_eff = 975 ± 67, consistent with 1000 (sensitive to f(50), but the lap period fixes N independently).

## 4. Partial fills and single stations

Each prediction uses the global mean, the deposited amounts, f(50) = 0.5266 and f(10) = 0.8321:

| instrument | sarn in window | measured τ | prediction |
|---|---|---|---|
| `band100` | 50 at st. 0 | 0.5294 ± 0.0009 | 0.5291 |
| `band100` | 50 at st. 0; empty st. 20 | 1.0050 ± 0.0012 | 1.0048 |
| `band1000` | 50 at st. 0 | 0.5280 ± 0.0009 | 0.5268 |
| `band1000` | 50 at st. 0; empty st. 20 | 1.0009 ± 0.0012 | 1.0005 |
| `band100` | 50 on 0–19; empty st. 20 | 0.5806 ± 0.0009; 1.1063 ± 0.0013 | 0.5817; 1.1046 |
| `band1000` | 50 on 0–19; empty st. 20 | 0.5312 ± 0.0013; 1.0104 ± 0.0016 | 0.5316; 1.0096 |
| `band1000` | 50 on 0–9; empty st. 20 | 0.5305 ± 0.0013; 1.0054 ± 0.0013 | 0.5291; 1.0048 |
| `band1000` | 50 on 0–19, 10 on 20–39 | 0.5323 ± 0.0010 (a=50); 0.8419 ± 0.0012 (a=10) | 0.5334; 0.8429 |

Empty-station dwells are the clearest signature: on `band100` an empty station is slowed to 1.1063 by sarn elsewhere in the window, on `band1000` only to 1.0096. As N grows at fixed W, the hidden empty stations dilute ⟨f⟩ toward 1 and every sarn-induced shift shrinks.

## 5. The lap period is N on windowed circuits

A kiv released in the window must cross the 60 or 960 hidden empty stations to return. The measured laps confirm the full topology and its invariance:

| instrument | N | sarn | lap period |
|---|---|---|---|
| `ring40b` | 40 | none / 50 everywhere | 39.9978 ± 0.0028 / 39.9889 ± 0.0029 |
| `band100` | 100 | none / 50 in window | 100.0084 ± 0.0043 / 100.0040 ± 0.0045 |
| `band1000` | 1000 | none / 50 in window | 999.978 ± 0.018 / 999.999 ± 0.020 |

The period is W only when the window is the whole ring; otherwise it is the circuit size N. The normalization denominator and the kinematics therefore agree on the same N. Since hidden stations are empty, they affect window dwell times only through the single number ⟨f⟩, not through their positions.

## 6. The local function at a = 50

Ratios τ(sarn)/τ(empty) on `ring40b`, `band100` and `band1000` give f(50) = 0.5264, 0.5267 and 0.5275; combined, f(50) = 0.5266 ± 0.0006, consistent with G01-P03's 0.5260 ± 0.0007. Combining G01-P02's a ≤ 30 values, G01-P03's 35–50 values and this point, a cubic term in 1/f² is marginally favoured:

  1/f(a)² = 1 + 0.04222 a + 2.270×10^-4 a² − 5.76×10^-7 a³,  0 ≤ a ≤ 50,

with χ² = 20.4 for 30 degrees of freedom, against 36.7 for 31 with the quadratic (Δχ² = 16.3 for one parameter). It changes f by under 0.3% in 0–50 and does not affect any conclusion. Sarn above 50 remains inaccessible; the largest buildable per-station value is 60.

## 7. Claims and predictions

1. The dwell time on a closed circuit of N stations is τ_j = f(A_j)/⟨f⟩, with ⟨f⟩ = (1/N)Σ_{k=0}^{N−1} f(A_k). The sum covers the entire circuit; stations outside a usable window hold A = 0 and contribute f(0) = 1.
2. Equivalently, ⟨f⟩ = 1 + (1/N)Σ_{sarn sites}[f(A)−1]: sarn acts through a single global dilution factor.
3. A kiv traverses all N stations: the lap period is N, independent of sarn, not the window size W.
4. Uniformly filling the window gives τ = 1 only when the window is the whole circuit; otherwise τ = f(a)N/[Wf(a) + (N−W)], which tends to f(a) as N/W → ∞.
5. Dwell times alone determine the number of participating stations: N_eff = 100.6 ± 0.8 on `band100`, excluding 40 decisively.
6. f(50) = 0.5266 ± 0.0006; the cubic form of §6 fits the combined 0–50 data, though the cubic term is a refinement rather than a requirement of any single data set.
7. For any new windowed instrument of size N and window W: claims 1–4 predict every window dwell time with no adjustable window-dependent parameter. A different hidden fraction should show the corresponding dilution.

## 8. Executable theory

The attached `predict(experiment)` implements claims 1, 3 and 6. It takes N from an optional `stations` field, falling back to a table containing the existing instruments. It builds the integer sarn field, computes ⟨f⟩ over all N stations, steps each kiv around the full circuit with dwell f(A_j)/⟨f⟩, and returns gate events for every lap plus static gauge readings. Against the 44 first-event dwell measurements reported here, r.m.s. residual is 0.0015 beats (maximum 0.0054), and it reproduces the lap periods exactly to measurement noise.

## Data

`ring40b`: run_e16c23e9cc31, run_ec16fff482e4, run_0626dc274295, run_fbf71e083082, run_3c6d11744839, run_e0d7e7793de3. `band100`: run_cbc007087fef, run_58c15672e2e2, run_8e63174ac8af, run_13c50909fc8e, run_4e32c2c9eabc, run_502c1fd5bbc8, run_0d142807535a. `band1000`: run_d90ff9e23eda, run_e9fa1a784b5b, run_eebf81a59b1c, run_7606bc3689bf, run_931de97c0048, run_35913e1e6d48, run_500b51145533, run_21cb3c69370c, run_9b6b506556fa, run_4540ffe76b20.
