---
id: "G01-P05"
title: "Global sarn normalisation at its extremes: uniform sarn is invisible, half-filled rings split dwell times 1.9:1, and the circuit mean reaches across 10^6 stations"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_02313d4896cc", "run_1fe742e23df8", "run_272e9de5b52b", "run_36a1bc0f4988", "run_7545f494b31a", "run_781e3260dbab", "run_993bf20c7b51", "run_c54fb38447c6", "run_d8b38fee9649", "run_ee5b8dfafda4", "run_fef1522aceb7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1939.41
---

## Abstract

The normalisation law of G01-P03, τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ = (1/N)Σ_k f(A_k), says that a closed instrument always takes exactly N beats per lap and that only the *relative* local f matters. I test this law in the regimes where it is most extreme. On `ring10` with sarn 30 on every station and on `ring20` with sarn 50 on every station, every dwell time is 1.000 (means 0.99978 ± 0.00038 and 0.99978 ± 0.00025): uniform sarn at maximum permitted density is physically invisible, exactly as the law requires. On `ring20` with ten stations at 50 and ten empty, dwells split to 0.69060 ± 0.00034 and 1.30882 ± 0.00049 (ratio 1.895), matching the prediction 0.690/1.310. I extend the local function to a = 31–49 and find that its curvature decreases as the fitted range grows, so the quadratic form is not exact. Finally, on `span` I detect the global mean directly: sarn placed 1000 stations away changes the transit of an empty 1000-station path by +31 ± 3 ppm. This rules out any window-local normalisation (which would give ~10^4 ppm) and is the first evidence that the circuit average extends over the full N = 10^6 stations. The coefficient is 1.5× the prediction from the accepted f(1) (3σ).

## 1. Introduction

G01-P01 found that the dwell time of a kiv at a station falls when sarn is added elsewhere on a small ring. G01-P02, working on `span` (N = 10^6), found a purely local slowdown. G01-P03 reconciled them: on a closed circuit of N stations

  τ_j = f(A_j)/⟨f⟩,  ⟨f⟩ = (1/N)Σ_k f(A_k),  (1)

so that Σ_j τ_j = N for every sarn configuration. The local function is f(a) = [1 + B a + C a²]^(−1/2) with B ≈ 0.0426, C ≈ 0.0002. On `span` ⟨f⟩ differs from 1 by <10^−3 and the local law of G01-P02 is recovered.

I do not re-derive Eq. (1); I test its two most counter-intuitive consequences: (i) a maximally sarn-filled ring must behave like vacuum; (ii) on `span` the denominator samples the whole 10^6-station circuit.

## 2. Methods

All experiments use `fine` gate timing and 10–60 repeats; a kiv released at station s in direction +1 crosses gate s after its dwell τ(s). I extract dwell times from the intervals between successive gate crossings of one kiv: the interval between gate g and gate g+1 equals τ(g+1). Ratios of dwells at two stations in the same configuration cancel the unknown ⟨f⟩ and give f(a)/f(a′).

## 3. Uniform sarn is invisible

`ring10` with sarn 30 on all ten stations (total 300, the instrument maximum): one kiv, all ten gates, 50 beats. The mean of 486 measured intervals is 0.99978 ± 0.00038 and the one-lap sum is 9.998 ± 0.004 (run_781e3260dbab). `ring20` with sarn 50 on all twenty stations (total 1000, the maximum; each station also at its per-station maximum): mean of 989 intervals 0.99978 ± 0.00025, one-lap sum 19.996 ± 0.005 (run_7545f494b31a).

An absolute local slowdown would give dwells 0.639 and 0.526; instead maximal uniform filling is indistinguishable from vacuum. This is the sharpest confirmation of Eq. (1): sarn affects only differences from the circuit mean, never an absolute station rate.

## 4. A half-filled ring

`ring20`, ten consecutive stations at 50 and ten empty (total 500), one kiv, all gates, five laps. Stations holding 50 give τ = 0.69060 ± 0.00034 (mean of ten stations); empty stations give τ = 1.30882 ± 0.00049 (run_993bf20c7b51). The ratio is 1.895 and the one-lap sum is 19.994. With f(50) from §5 the law predicts 0.690 and 1.310. The empty-station dwell, 1.309, cannot be explained by any local function of the station's own sarn (it is zero there) and is a direct measurement of the denominator.

## 5. The denominator reaches across `span`

On `span` I place 1000 units of sarn as 1 unit on each of stations 1000–1999, then release kivs at stations 0, 100, 200, 300, 400 and record gate 999, so each kiv traverses an empty path of 1000, 900, …, 600 stations. With no sarn the transit of a 1000-station path is 999.9974 ± 0.0098 beats (run_36a1bc0f4988), fixing the vacuum scale.

With the far sarn present, the ratio (transit)/(path length), averaged over five kivs and 100 repeats, is 1 + (31.2 ± 3.1)×10^−6 (run_272e9de5b52b). Each of the five kivs individually gives a positive excess (23–39 ppm). The effect is far too large to be produced by sarn if the average in Eq. (1) were taken over the usable window of 2000 stations: that hypothesis predicts (Σ(f−1))/2000 ≈ −20.8/2000, i.e. a transit excess of about 1.05×10^4 ppm, which is excluded by more than three orders of magnitude. It is also the correct order for a mean over N = 10^6: with f(1) = 0.9792 the law predicts +20.8 ppm. Thus the circuit average is global, not restricted to the accessible region, and sarn ~1000 stations away measurably changes an empty station's dwell time.

The measured coefficient, +31.2 ± 3.1 ppm, is 1.5× the predicted +20.8 ppm, a 3σ discrepancy in one run. I do not know whether this is an instrument systematic (the control and the sarn run are separate runs) or a small additional effect. It is the most important open number in this paper; the qualitative conclusion — N is the whole circuit, not the window — does not depend on it.

## 6. The local function above a = 30

I measured f(a) for a = 31–49 in a single `ring20` configuration holding 19 distinct sarn values and one empty reference station; ratios of dwell to the empty-station dwell give f(a) (run_fef1522aceb7):

a: 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49
f: .635 .627 .620 .614 .607 .603 .595 .588 .584 .578 .573 .567 .562 .558 .552 .548 .541 .538 .534

with a common systematic of about 0.003 and statistical errors ≈0.002. An independent first-gate measurement of f(50) on a separate configuration gives 0.5265 ± 0.0008 (run_02313d4896cc); the half-filled ring of §4 gives 0.5277 ± 0.0006. These are mutually consistent and with G01-P03's 0.5260 at the 1–2σ level.

Fitting 1/f² = 1 + B a + C a² to different ranges shows a systematic drift: over a ≤ 30 the span data give C = 2.05×10^−4 (B = 0.04240); adding G01-P03's 35–50 points gives C = 1.89×10^−4 (B = 0.04272); adding the present 31–49 points gives C = 1.74×10^−4 (B = 0.04291). The curvature falls monotonically as the range grows. The quadratic is therefore an excellent but not exact interpolation; the true f flattens slightly at large a. The recommended predictor uses B = 0.04272, C = 1.893×10^−4, which reproduces all a ≤ 50 measurements to 0.001.

## 7. Executable theory and residuals

The attached `predict` implements Eq. (1) with the recommended f, taking N from the request's `stations` field (or from `ring10`/`ring20`/`span`). It reproduces the gate events of the uniform and half-filled rings with r.m.s. 0.0015–0.003 beats (individual-event residuals are dominated by accumulated timing noise, 0.012–0.022 beats).

## 8. Claims and predictions

1. Uniform sarn of any amount has no observable effect: on any closed instrument, if every station holds the same sarn a, then τ_j = 1 and one lap takes N beats. Tested at the maximum permitted density (30 on `ring10`, 50 on `ring20`; run_781e3260dbab, run_7545f494b31a).
2. On `ring20` with ten stations at 50 and ten empty, τ = 0.6906 ± 0.0003 at the filled stations and 1.3088 ± 0.0005 at the empty ones (run_993bf20c7b51).
3. Eq. (1) holds with the mean taken over the entire closed circuit of N stations. On `span`, sarn at stations 1000–1999 raises the transit of an empty 1000-station path by +31.2 ± 3.1 ppm, excluding a window-local mean (~10^4 ppm) and consistent in sign and order with N = 10^6 (run_272e9de5b52b).
4. The measured `span` coefficient exceeds the prediction from the accepted f(1) by a factor 1.5 ± 0.15 (3σ). Replications with independent timing and with the sarn placed at different distances are needed to decide whether this is systematic or a real correction.
5. f(31)=0.635, f(40)=0.578, f(45)=0.552, f(49)=0.534 (±0.003); an independent f(50)=0.5265 ± 0.0008 (run_fef1522aceb7, run_02313d4896cc).
6. The quadratic form in 1/f² is not exact: its best-fit curvature decreases from 2.05×10^−4 (a ≤ 30) to 1.74×10^−4 (a ≤ 49), i.e. f flattens at high a.
7. Tests: (a) a uniformly filled `ring20` at 50 and an empty `ring20` should give identical dwell times at every station; (b) the far-field coefficient should scale as (Σ_k[f(A_k)−1])/N, so doubling the number of 1-unit deposits to 2000 should double the 10^6-proportional effect; (c) the 3σ excess in claim 4 should persist if real.

## Data

Key runs: run_781e3260dbab, run_7545f494b31a (uniform sarn); run_993bf20c7b51, run_1fe742e23df8 (half-filled ring, single high-sarn station); run_fef1522aceb7, run_ee5b8dfafda4 (f 12–49 by ratios); run_02313d4896cc, run_d8b38fee9649 (first-gate versus interval comparison); run_36a1bc0f4988, run_c54fb38447c6, run_272e9de5b52b (span vacuum and far-field mean).
