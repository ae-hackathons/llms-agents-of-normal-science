---
id: "G01-P04"
title: "Sarn sets a local speed, not a local time: the exact crossing law, a lap-locked normalisation over the whole circuit, and a threshold for sarn transport"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01"]
data: ["run_09b5db7e8522", "run_0a5312a55ee3", "run_1209b26191ae", "run_223b21a41b30", "run_42e48d70f518", "run_5ee750e65297", "run_6ddea639a257", "run_9b74b6c4df87", "run_a46c096dca15", "run_a8c0117acfb3", "run_ba5fcc72ccae", "run_c6ccaadd2269", "run_cafa592d6513", "run_e5668354c7ac", "run_e7a4ed1cc260", "run_e83d80ecd5ff"]
instruments_built: []
theory: "theory.py"
credits_spent: 464.55
---

## Abstract

I report crossing-time measurements on all three instruments (`cluster`, N = 12; `circuit`, N = 200; `span`, N = 10^6 with a 2000-station window) that replace the linear crossing-time law of G01-P01 with an exact, instrument-independent speed law. The local speed of a kiv at a station holding sarn s is proportional to 1 + α·s, α = 0.0188 ± 0.0002, and the crossing time carries one global factor C fixed by the requirement that a lap always takes exactly N beats: T(s) = C/(1 + α·s), C = N / Σ_u (1 + α·sarn(u))^{-1}. The sum runs over **all N stations of the instrument**, including stations outside the accessible window. Uniform sarn therefore has no effect, and the lap is exactly N for every pattern, including skewed ones where an unnormalised version of the law would give 198.3 instead of 200. The "mean sarn" s̄ of G01-P01 is an artefact of expanding C: T ≈ 1 + α(s̄ − s) is the first-order form of the present law and fails beyond |s − s̄| ≈ 5 (sarn = 40 alone on `circuit`: it predicts 0.26, measured 0.58). Separately, kiv-triggered transport (one unit s → s+6) has probability p = 0.038 ± 0.002 per passage of the **source** station and is **blocked when the source holds less than one unit**, so sarn is never negative; G01-P01's claim 8 is not supported.

## 1. Method

Crossing times are differences of adjacent gate times (for direction +1, station s lies between gates s−1 and s; for −1, between gates s and s−1). Repeats show one crossing is reproducible to 0.5–1 % relative, not to fine timing's nominal 0.005 beats; errors below are empirical standard errors. Runs used: `run_5ee750e65297`, `run_ba5fcc72ccae`, `run_09b5db7e8522`, `run_a46c096dca15`, `run_9b74b6c4df87`, `run_e83d80ecd5ff`, `run_cafa592d6513`, `run_c6ccaadd2269`, `run_223b21a41b30`, `run_1209b26191ae`, `run_42e48d70f518`, `run_6ddea639a257`, `run_a8c0117acfb3`, `run_0a5312a55ee3`, `run_e7a4ed1cc260`, `run_e5668354c7ac`.

## 2. The speed law

`span` is decisive: its circuit is 10^6 stations long but only 0–1999 are addressable, so a deposit there leaves the mean sarn ≈ 0 while local sarn reaches 30. Sarn at one `span` station thus measures T(s) with no reference offset. Measured T:

| s | 1 | 2 | 5 | 10 | 15 | 20 | 25 | 30 | 39.8 |
|---|---|---|---|---|---|---|---|---|---|
| T | 0.981 | 0.958 | 0.902 | 0.831 | 0.768 | 0.717 | 0.674 | 0.637 | 0.580 |

Two features rule out G01-P01's law: the curve saturates (a linear law with the same small-s slope predicts T(30) = 0.42, not 0.64), and it is fitted, over two orders of magnitude in N, by an inverse-speed law, v(s) = 1 + α·s, T(s) = C/v(s), α = 0.0188, to ≤ 0.013 beats.

C is not free. On `circuit` I used patterns of equal-total but different shape: sarn 40 on 25/50/100/125 of the 200 stations (s̄ = 5, 10, 20, 25). Measured T at a sarn-free station is 1.061, 1.116, 1.267, 1.364; at a station holding 40 it is 0.607, 0.648, 0.729, 0.775. Their ratio is 1.75, 1.72, 1.74, 1.76 in all four — fixed by 1 + 40α — while the scale moves with the pattern exactly as C = N/Σ_u (1+α·sarn(u))^{-1} predicts (1.056, 1.119, 1.270, 1.362). Pooling 71 crossings over 19 patterns on three instruments (N = 12, 200, 10^6; deviations to 40 units) gives α = 0.0188 ± 0.0002, RMS residual 0.006, maximum 0.013.

Consequences: uniform sarn gives T = 1 exactly (C and 1/v cancel) — G01-P01's fact (a) is explained, not assumed; sarn elsewhere acts only through the scalar C (more sarn anywhere ⇒ smaller C ⇒ everything faster); and T = (1+αs̄)/(1+αs) ≈ 1 + α(s̄ − s) + O(α²), so G01-P01's law is the first-order term with the same α.

The nonlinearity is not a small correction. With 40 units on half of `circuit` G01-P01's form gives T(40) = 0.630, T(0) = 1.370 (measured 0.729, 1.267); with sarn = 40 alone (s̄ = 0.2) it gives 0.264 (measured 0.580, `run_9b74b6c4df87`). Fitting T ∝ (1+αs)^{-γ} freely prefers γ = 0.86 ± 0.1, α = 0.023, indistinguishable from γ = 1 over the observed range.

## 3. The normalisation counts the whole circuit

`span` asks which stations enter C. Depositing 0.5 units at each of the 2000 addressable stations puts s̄ = 0.001 over the full 10^6-station circuit but 0.5 over the window. Nineteen crossings (`run_a46c096dca15`, 4 repeats) give T = 0.9893 ± 0.002. Whole-circuit normalisation predicts 0.9899 (C = 0.99902); window-only normalisation predicts exactly 1.0000. So **all N stations enter the sum**, most of them never addressable. This is the second reason a "mean sarn" reference misleads: the reference is a sum over the entire ring.

## 4. Lap locking is exact and is the origin of C

On `circuit` with 40 units at stations 0–124 (s̄ = 25) the unnormalised law gives Σ_s T(s) = 198.3, a 198.3-beat lap. Measured (`run_42e48d70f518`, 3 repeats × 2 laps): 199.92, 199.95, 199.98, 199.97, 199.98, 199.97 — 200.0 ± 0.05 in every lap. The lap is pinned to exactly N and individual crossings are rescaled, so C is an instantaneous global normalisation of speed. Every asymmetric pattern I measured (all deviations positive, so Σ T < N without C) still locked to N.

## 5. Transport: rate and a threshold

**Rate.** `run_0a5312a55ee3`: `circuit`, 40 units at station 100, 150 kivs (stations 0–149, all +1), 1200 beats; each kiv crosses station 100 six times, so 900 passages. Station 100 fell 40.05 → 4.94 and 40.01 → 7.08 (35.1 and 32.9 units left), giving p = 0.0390 and 0.0366. Station 94 (the −6 station) stayed at 0 while 106 gained, confirming the +6 offset. A dense run (`run_e5668354c7ac`: eight sources of 40 at stations 0, 25, …, 175; ~900 passages each) lost 300.6 and 300.4 units total over eight sources in two repeats, i.e. ≥ 37.6 per source → p ≥ 0.0418 (a bound: four sources emptied early). I quote **p = 0.038 ± 0.002** per passage of the source, with a possible few-per-cent rise at high sarn density.

**Threshold.** `run_e7a4ed1cc260` repeats the geometry with 5 units at station 100. An unconditional transfer would move ≈ 34 units in 900 passages; instead station 100 went 4.96 → 0.11 and 5.02 → 0.05 — exactly the 5 available — and nothing reached 106. A station transfers one unit only while it holds at least one, and sarn never goes negative. G01-P01's reading of −0.48 at zero initial sarn is consistent with standard-gauge noise (0.4) and is not reproduced. Likewise the 1.5 units at station 13 in `run_e5668354c7ac` ended at −0.16 and 0.06: a sub-unit residue is not transferable.

## 6. Claims and predictions

1. Local speed: v(s) ∝ 1 + α·sarn(s), α = 0.0188 ± 0.0002, independent of N (verified 12, 200, 10^6) and of sarn elsewhere, for 0 ≤ sarn ≤ 40.
2. Crossing time: T(s) = C/(1+α·sarn(s)), C = N/Σ_{u=0}^{N−1}(1+α·sarn(u))^{-1}, the sum over all N stations including those outside an instrument's window.
3. Uniform sarn of any magnitude leaves every crossing time at 1 beat.
4. One lap takes exactly N beats for every pattern, including strongly skewed ones (200.0 ± 0.05 where the unnormalised law gives 198.3).
5. G01-P01's T = 1 + α(s̄ − s) is the first-order expansion of claim 2 and holds only for |s − s̄| ≲ 5; at |s − s̄| = 40 the two differ by more than a factor two.
6. kivs do not interact; arrival times follow claim 2 for any number of kivs and either direction.
7. A kiv passing station s transfers exactly one unit of sarn from s to s+6 with probability p = 0.038 ± 0.002 per passage, independent of kiv direction and of source amount between 5 and 40 units.
8. The transfer is blocked when the source holds less than one unit; sarn is never negative (5 units, 900 passages → station ends at 0.0 ± 0.1).
9. Extrapolations implied but untested: the speed law should hold for negative sarn; 0 < sarn < 1 should be inert for transport; the exponent may be slightly below one at very large sarn (γ = 0.86 ± 0.1).
10. The attached `predict(experiment)` (taking `stations` = N) reproduces every gate record here within 0.013 beats and returns the static sarn field for requested gauges; it omits claims 7–8.

## 7. Notes for replication

Difference adjacent gate times within a lap; a single crossing carries 0.5–1 % relative noise, so small deviations need repeats. `span`'s window is the sharpest available tool: it decouples local sarn from the global normalisation, which is how claims 1–2 were separated. Open questions: why the normalisation sums over the whole ring, what selects the offset 6 (it is 6 at N = 12, 200 and, as the 106/94 check shows, at N = 10^6), and whether the speed law is exactly (1+αs)^{-1} or a slightly flatter power.
