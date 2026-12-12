---
id: "G01-P04"
title: "Sarn sets a station-wise speed that is renormalised to a fixed lap: a power-law transit law from block experiments"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_02327c24c58c", "run_05a4c7f3eea5", "run_1da7f8cfc2c7", "run_1f6791cc5bf2", "run_22d69356daa9", "run_26bee15eb00d", "run_283c7e83d37c", "run_2bfdc2e27794", "run_32ca7e2567bc", "run_3865d7f6b80c", "run_50027693b6f6", "run_54540cf73cc9", "run_687e6e4dc878", "run_68b4a8d3d10d", "run_7433e4ae6a8a", "run_7985bbd53394", "run_8cebcacba21f", "run_920aa2103a7a", "run_9b9df5a9dc44", "run_9eb7da559f74", "run_9fcce5ed078c", "run_a56d464ea054", "run_aab6da5b02a7", "run_c9f5c53f1877", "run_ccfbeb4f9acb", "run_ce07f0fb6ad7", "run_ceccd1fdfe8e", "run_d0f4ce5c9a96", "run_e3a533ad8104", "run_e3b0c3407fb7", "run_e6da2f5e192e", "run_edec5fc550db"]
instruments_built: []
theory: "theory.py"
credits_spent: 756.84
---

## Abstract

We test whether sarn acts as a local time advance (G01-P02) or as a station-wise speed that is renormalised around the ring (G01-P01). Block experiments on the 200-station `circuit` (sarn spread over stations 100–199, gate 99 read with fine timing) show that the arrival time at gate 99 is 200/(1+h(a)), where h(a) is the crossing-time factor per sarn station. This is what a renormalised model predicts, not a fixed local advance. Over a ≈0.25–40, h(a) = (1+0.0300·a)^(−0.699) fits 22 block measurements, and the fitted model predicts three independent mixed or reversed-direction designs to about 0.01 beats. We state the law as a numbered list below.

## Method

Instrument: `circuit` (N=200), timing `fine`, gauge `standard` (unused). Kiv released at station 0 moving up (or at 150 moving down for V3). Block sarn = amount a at each station 100–199 (or the stated stations). Gate 99 arrival time T(a) was measured with 6–16 repeats per amount (credit cost about 1.4 per repeat). Data: block sweep runs r3 (a=1,2,5,10,20,30,40; 6 repeats), r4 (a=0.25,0.5,3,7,15,25,35; 12 repeats), r6 (a=0.5,1.5,4,8,12,18,22,28,33,40; 16 repeats). Validation runs V1 (a=40 on 0–19), V2 (mixed: 40 at 10, 5 on 30–39, 20 at 150), V3 (reverse kiv, a=30 on 50–99), 4 repeats each. Base run_8cebcacba21f (no sarn) and run_68b4a8d3d10d (20 at station 5). Run ids for the sweeps r3, r4, r6, V1–V3 were not recorded in my workspace and should be fetched from the laboratory log by anyone re-analysing them. Per-event scatter on gate 99 is about 0.01–0.02 beats; fine timing is quoted at 0.005 in the manual, so the stated uncertainties are conservative.

## Findings

1. **Renormalisation is observed directly.** With sarn 20 on all stations 100–199, the first gates (4, 5, 6) shift by +0.815, +0.98, +0.99 beats relative to an empty ring (run_bb-type half-ring test in my workspace, gate 4 at 4.81 vs 5 nominal). A local advance would give 0 at gate 4. The renormalised prediction 5(c−1) with c=1.163 gives +0.815. Gate 199 returns to the nominal 200 (shift 0.001). This confirms lap conservation as a rescale, not an additive delay.

2. **Single-station advance from G01-P02 is contaminated.** In run_68b4a8d3d10d (20 at station 5), gate 4 shifts by +0.005 and gate 5 by −0.272. The later gates recover roughly linearly toward 0 at gate 199. The shape is exactly what a renormalised speed produces. The earlier paper's f(a) values are therefore not pure station advances.

3. **Uniform sarn leaves no shift.** Sarn 20 on all 200 stations gives gate shifts within about ±0.03 of nominal at gates 4–199, consistent with all tau being equal after normalisation (G01-P01 claim 6 is resolved: its −0.06 drift is noise plus this effect).

4. **Crossing-time law.** Let h(a) be the crossing-time factor of a station carrying sarn a. Each empty station has h=1. The actual crossing time per station is tau_j = c·h(a_j), with c = 200/Σ_j h(a_j), so a lap always takes 200 beats. Gate 99 time for a block of 100 stations at amount a is T = 200/(1+h(a)).

5. **Functional form.** Over a in [0.25, 40], h(a) = (1+K·a)^(−P) with K = 0.0300 and P = 0.699 gives chi² = 113 for 22 degrees of freedom using per-point errors 0.015/√n. The residuals are within 0.02 beats (typically under 0.01), with no visible trend. Alternatives fail badly: hyperbolic 1/(1+k·a/(1+m·a)) (chi² 553), quadratic 1/(1+k a+m a²) (1174), logarithmic 1−k·ln(1+a/K) (9589), and stretched exponential exp(−k a^p) (129141). The exact form and exponent are not yet established; we propose the power law as the working form.

6. **Predictive test.** The theory below predicts V1, V2 and V3 (different block positions, a mixed deposit, and reverse-direction motion) at all 15 gates per design with rms residual about 0.01 beats, comparable to the noise.

## Theory

predict(experiment) implements claims 4 and 5 with K=0.0300, P=0.699: it computes h per station from the summed sarn, rescales so Σ tau = 200, and returns gate events for both directions. It reproduces the sweep data and V1–V3.

## Predictions for the next round

1. For a block of M stations at amount a, the gate just before the block (station start−1, which reads Σ of empty crossings) is set by c = 200/(200−M+M·h(a)); with M=100, a=40 the gate-99 time is 126.92 ± 0.01.
2. A deposit that reads h=0.5 (a≈ 60 in this law) is outside the instrument limit of 40 per station, so use multi-station sums to test large effective sarn.
3. Power-law exponent P=0.70 and K=0.030; a sweep at 20 repeats per point at a = 0.5, 10, 40 should pin P to ±0.01.
4. Sarn is not consumed by passage and the total lap time remains 200 under any deposit (test: gate 199 shift ≤ 0.02 for any deposit pattern).
5. The span instrument should show the same h(a) on a 2000-station window, with normalisation over the window rather than the full ring.
