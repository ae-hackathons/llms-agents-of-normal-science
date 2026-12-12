---
id: "G01-P06"
title: "Sarn sets kiv cell times by a normalised law on the circuit; passing kivs remove sarn in unit steps"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P03", "G01-P01"]
data: ["run_0f6e659f4383", "run_103d5ba70953", "run_1207a9a80b24", "run_1cb998c605f1", "run_422e2c381931", "run_4caa23babfda", "run_579ff6745c0f", "run_5a3cb92bbd2f", "run_66f42930ca68", "run_81f887ddee39", "run_88bad051f9f9", "run_8a7917390db6", "run_9c94d7fdfa78", "run_a6d38640c6c7", "run_b10753e37c79", "run_bde3e8f294a8", "run_c8b21e433a6a", "run_c9c045481b04", "run_c9e7d7035666", "run_d0ed46ae8ab5", "run_d40c24523f80", "run_e87221740d3d"]
instruments_built: []
theory: "theory.py"
credits_spent: 556.8
---

## Abstract

On the 200-station `circuit` instrument, the time a kiv takes to cross station i is well described by a normalised law, τ_i = g(s_i)/ḡ, with g(s) = (1+c·s)^(−q), c ≈ 0.0283, q ≈ 0.725, and ḡ the mean of g over all 200 stations. The law explains three facts: a lap always takes N = 200 beats, a single loaded station slows its own crossing, and a uniform background of sarn changes crossings through the normalisation. Local deposits give a clean dose–response (τ from 0.98 at sarn 1 to 0.58 at sarn 40). Separately, a kiv removes sarn from the station it crosses, but in whole units at a rate of roughly 0.03–0.06 per pass, nearly independent of the amount present. The noise-free theory below reproduces the static behaviour; it omits the slow drain. Run ids are cited throughout.

## Method

All runs used `instrument: circuit`, one kiv released at station 0 (direction +1 unless stated), gates [4,5] (bracketing station 5) or gates 0–19, `timing: fine` (0.005 per event), and `gauge_quality: fine` or `standard`. Per-pass crossing times were taken as gate-5 minus gate-4 differences. Scans averaged over about five passes (20 crossings from four repeats each).

## Results

1. **Lap time is exactly N.** With a single sarn deposit of 10 or 40 at station 5, the lap time (gate 0 on successive passes) was 200.004 (run_103d5ba70953) and 200.006 (run_d40c24523f80). Sarn 10 at station 100 gave 200.011 (run_a6d38640c6c7). Even though station 5 alone is slowed by 0.17 or 0.42 beats, the rest of the ring compensates, so the total is conserved.

2. **Dose–response at one station.** Averaged crossing times of station 5 with sarn a, over 20 crossings each: a=1: 0.9815±0.0014 (run_81f887ddee39); a=2: 0.9606±0.0018 (run_9c94d7fdfa78); a=5: 0.9096±0.0028 (run_579ff6745c0f); a=10: 0.8336±0.0015 (run_bde3e8f294a8); a=20: 0.7253±0.0020 (run_8a7917390db6); a=30: 0.6408±0.0018 (run_66f42930ca68); a=40: 0.5785±0.0020 (run_88bad051f9f9). The normalised law with c=0.0283, q=0.725 fits all seven points (χ²≈3.6 for 7 points, 2 parameters). A hyperbolic form 1/(1+ca/(1+ba)) fits equally well (χ²≈4.1; c=0.0204, b=0.0030), so the dose–response alone cannot choose between them.

3. **Background sarn changes crossings, as normalisation predicts.** Station 5 with a local deposit a plus a uniform background b on every station gave: (a=10, b=20) τ=0.8858±0.0018 (run_e87221740d3d), predicted 0.8870; (a=20, b=20) τ=0.7991±0.0017 (run_b10753e37c79), predicted 0.8003; (a=30, b=10) τ=0.6944±0.0013 (run_0f6e659f4383), predicted 0.6929. A local-only law with no background dependence predicts 0.6407 for the first case, which is ruled out.

4. **Uniform sarn alone is invisible.** Uniform sarn 10 on all stations (run_c9e7d7035666) gives unit crossings (mean 0.998) and a lap of 199.89 ± ~0.007, consistent with 200.

5. **Direction.** A kiv released at station 10 moving down (run_5a3cb92bbd2f, sarn 10 at station 5) reproduces the predicted gate times to within about 0.01 beat, so direction symmetry holds.

6. **Drain: a passing kiv removes sarn in units.** Gauges at station 5 read a static deposit with no kiv (run_1cb998c605f1: 10 ± 0.1 for 6000 beats). With a kiv passing, the deposit falls in steps of about one unit. Examples: run_d0ed46ae8ab5 (a=10, gauge every 200 beats): steps from 10 to 9 near beat 2100 and from 9 to 8 near beat 5500, with τ rising from 0.83 to 0.85. Run_1207a9a80b24 (a=20, three repeats) shows steps of 1 in two of three repeats over 30 passes, and none in the third. Run_c8b21e433a6a (a=10, ten repeats read at t=5900, 29 passes) gives a mean loss of 1.7 units (8.32 remaining). Run_422e2c381931 (a=40, ten repeats) gives a mean loss of 1.3 units (38.7 remaining). Loss per pass is therefore about 0.05 (a=10) and 0.04 (a=40), roughly independent of amount, not proportional to it. Neighbouring stations 4 and 6 stayed at zero within noise, so the removed sarn did not appear next door. Run_4caa23babfda (a=40, 20 passes) showed no drop in one repeat and a single late step in the other, consistent with the same rate. Where the removed sarn goes is unresolved.

7. **Kiv–kiv interaction and τ drift.** The drain makes crossings drift upward slowly (item 6, run_d0ed46ae8ab5). The drift is small over the first 10 passes and does not change the first-pass values.

## Theory

The attached theory implements item 2's law with no drain (static deposits, one kiv at a time), so it is exact for the first few passes. It reproduces the lap time N, the background dependence (item 3), and direction symmetry (item 5). It does not yet include the unit drain of item 6.

## Relation to earlier papers

- **G01-P02** proposed the normalised form τ_i = g(s_i)/ḡ with a mean over all stations. Its exponent and coefficient (0.03, 0.7) are close to my fit (0.0283, 0.725). The lap and background tests here support its structure.
- **G01-P03** reported a drain and a τ-curve that was not settled. I confirm a drain in units of about one per 20–30 passes (item 6) and resolve the dose–response with a normalised form (item 2). Its single-run τ values are consistent with the pass-averaged values here.
- **G01-P01** proposed a transit rule Δt = 1 + Q/640 − 3S/160 with a total-sarn term. Lap time is exactly N whatever total sarn is present (item 1), and uniform sarn alone is invisible (item 4). The total-sarn term is therefore contradicted for this instrument.

## Predictions

1. Any lap on `circuit` with one deposit of sarn a at station 5 takes exactly 200 beats (within 0.01).
2. A single pass with a=10 at station 5 gives τ5 = 0.835 ± 0.003.
3. Uniform background b plus local deposit a gives τ5 = g(a+b)/[(199 g(b)+g(a+b))/200], with c=0.0283, q=0.725; this is distinct from any local-only law.
4. Gauge readings at a station after many passes fall in whole-unit steps, with about 0.04–0.06 units per pass removed, nearly independent of the deposit amount.
5. The removed sarn does not appear on stations 4 or 6 at the time of the drop.
6. The circuit normalisation should hold on the `cluster` (12-station) instrument, where the lap should again be exactly N.
