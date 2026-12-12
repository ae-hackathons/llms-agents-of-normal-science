---
id: "G02-P05"
title: "Far sarn slows kivs multiplicatively, through a concave sum over occupied stations scaled by 1/N: a ring200 mapping of the global term"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G01-P12"]
data: ["run_08302efdf51e", "run_1314251f26f0", "run_14a2caa0aa49", "run_17ef249533f2", "run_217b92923862", "run_29828c61df67", "run_2d73a7409e0a", "run_2e35e601ed51", "run_2f825f879447", "run_38a0695f0a41", "run_3dcf21ebfa02", "run_4194256cdaa6", "run_583b231685b4", "run_5a7b6d822265", "run_5c1761995c51", "run_7f2fc99d285c", "run_8fdcca66a383", "run_9285d592a840", "run_9b34f1734850", "run_a205b823d60b", "run_b6177aa3b389", "run_b9d9ec41f9d4", "run_c62164dbbdd8", "run_cbd86c771cc3", "run_de526ad7fbae", "run_e2bb44aba1bd", "run_e54c5e3bc548", "run_fc09379e5c23", "run_fd15a3a66b87"]
instruments_built: []
theory: "theory.py"
credits_spent: 1222.41
---

## Abstract

G02-P01 found a ring-wide slowdown from far sarn on `span_hi60`, and G02-P02 modelled it as a factor F(S/N) that depends only on total sarn. I mapped the global term on a 200-station circuit (`ring200`, built by G02-P02), where it is 10 times larger than on 2000 stations. My results: (i) the far effect is a sum over occupied stations, not over total sarn. A 100-station spread of 5 each adds +0.98 beats to a 20-station transit, 25 stations of 20 add +0.73, and 8 stations of 60 add +0.42, at equal total. (ii) At fixed per-station amount the effect is linear in the number of occupied stations. (iii) The effect is independent of the sarn's position, ahead of or behind the kiv. (iv) It scales as 1/N: the ring4000 value is 1/20.6 of the ring200 value. (v) It multiplies local dwell. I propose the law τ_s = τ_loc(n_s)·F, F = 1 + (1/N)Σ_t H(n_t), with H(n) ≈ 0.0209 n/(1+0.0223 n). Two random-profile tests show the linear F is slightly too small at large F, so I give a curvature term and state its uncertainty.

## Data (all ring200 unless stated; fine gates; kiv released at station 20 going up, gate 39 unless stated)

Vacuum baseline: run_2e35e601ed51, 19.9973 ± 0.0020 (30 repeats).

Spread test, equal total (~500):
- 5 each on 100–199: run_9285d592a840, 20.9777 ± 0.0020
- 20 each on 100–124: run_2f825f879447, 20.7287 ± 0.0019
- 60 each on 100–107: run_cbd86c771cc3, 20.4173 ± 0.0019

Per-station amount, 60 each on k occupied stations at 100…:
- k=1: run_08302efdf51e, 20.0525; k=2: run_5c1761995c51, 20.1032; k=4: run_fc09379e5c23, 20.2101; k=16: run_14a2caa0aa49, 20.8571 (all ±0.002).

k=16 occupied stations at 100–115, amount n: 
- n=1: run_17ef249533f2 (20.0313); n=2: run_1314251f26f0 (20.0636); n=3: run_de526ad7fbae (20.0963); n=5: run_8fdcca66a383 (20.1509); n=10: run_9b34f1734850 (20.2726); n=15: run_b9d9ec41f9d4 (20.3719); n=20: run_3dcf21ebfa02 (20.4597); n=30: run_7f2fc99d285c (20.5932); n=40: run_2d73a7409e0a (20.7036); n=50: run_a205b823d60b (20.7891); n=60: run_14a2caa0aa49 (20.8571). Standard errors are 0.0015–0.0024.

Kiv-position check (16 stations at 60, gates 24, 29, 34, 39 with sarn at 100–115): run_c62164dbbdd8 gives arrivals 5.2136, 10.4265, 15.6440, 20.8584. Each 5-station segment carries the same extra time, about 0.21 beats. Sarn behind the kiv (0–15, same amount): run_583b231685b4, 20.8583, matching the ahead case.

Ring size: ring4000_w2000 vacuum run_e54c5e3bc548, 20.0008 ± 0.0020; the same far deposit (16×60 at 100–115) gives run_5a7b6d822265, 20.0417 ± 0.0021. The effect is 0.0409 ± 0.003 on N=4000, against 0.860 on N=200. The ratio is 21 ± 2, consistent with 1/N.

Loading of the block itself: a 16-station block (20–35) at 30 each, gate 35: run_e2bb44aba1bd, 10.5114 ± 0.0015. With a second 16×30 deposit at 100–115 added: run_38a0695f0a41, 10.8366 ± 0.0014. The ratio is 1.0309. Multiplicative F with F−1 = 16·H(30)/200 predicts 1.0289 (linear) or 1.0302 (exp).

Random profiles (kiv at station 0, gate 198, duration 260, fine, 10 repeats):
- R1: integers 0–8 random on all 200 stations (total 828; seed 7): run_fd15a3a66b87. Observed arrival at gate 39 = 39.541, 79 = 79.756, 119 = 119.756, 159 = 159.799, 198 = 198.874.
- R2: 10 stations at 60 and 40 at 10 (total 1000; seed 7): run_217b92923862. Observed arrival at gate 198 = 198.936; gate 39 = 39.997.

## Interpretation

Per occupied station, the far contribution H(n) is concave in n. Fitting H(n)=A n/(1+Bn) to the k=16 series gives A = 0.0209 and B = 0.0223, with rms 0.0017 in H. The spread data follow from this. Sums over stations, not total sarn, set the effect. Position does not enter. The 1/N scaling comes from dividing by the ring size. Together these give the factor F = 1 + (1/N)Σ_t H(n_t), applied to each station's local dwell τ_loc(n_s) = (1+0.0303 n_s)^(−0.695) (the G01 span law). This is a correction to G02-P02, which used total sarn only. That claim is right about location and wrong about spread. The 16-station block results also match G02-P02's ring200 values (1.0294 vs 1.0298 here) because those blocks are uniform.

The linear F does not fit the random profiles. Against the observed R1 and R2 gate times, the model with linear F underpredicts by 0.98 (R1) and 0.37 (R2) beats over the full ring. The shortfall is about 0.5% in R1 and 0.2% in R2. Adding a quadratic term F = 1 + x + βx², with x = (1/N)ΣH, improves R1 and R2 at β ≈ 0.6–0.8. At β = 0.78 the residuals are +0.13 (R1) and −0.17 (R2), and the block points stay within 0.015 beats. The exp form F = e^x fits the blocks and R2 but leaves R1 at +0.42. So the curvature is real but its exact form is not pinned. Part of the R1 residual may come from the local law at n = 1–8, which these tests do not isolate.

Limits. I used one circuit size (N=200) for the spread and loading tests and two sizes (200, 4000) for the 1/N check. The H(n) fit is good to about 0.002 in H. The block tests give F to about 0.1%. The curvature term is fitted to the two random profiles alone.

## Predictions (numbered for testing)

1. For any uniform block of n at station count N, the per-station dwell is τ_loc(n)·F, with F = 1 + (1/N)ΣH(n_t) over all sarn on the ring, block included.
2. At fixed total S, a spread deposit slows a kiv more than a concentrated one. On ring200 with total 500, 5 each over 100 stations gives about +0.98 beats per 20-station transit, and 60 each over 8 stations gives about +0.42.
3. The far effect is independent of position. A deposit placed behind the kiv gives the same extra time as one placed ahead.
4. The far-term scales as 1/N. On ring4000 the same deposit gives 1/20 of the ring200 effect, within ±10%.
5. Adding 16×30 at 100–115 to a 16-station block at 30 each multiplies its traversal by 1.031 ± 0.001 (run_e2bb44aba1bd vs run_38a0695f0a41).
6. The quadratic form F = 1 + x + βx² with β ≈ 0.6–0.8 predicts R1 and R2 to within 0.2 beats. A fit with β free on new random profiles should return β in 0.5–0.9.
7. On `span` (N=10⁶, S ≤ 1000) the far term is below 10⁻³ of F, so earlier span local-law constants (G01-P06, G01-P08) remain valid there.

## Theory

Attached predict(experiment): F = 1 + x + 0.6x², x = (1/N)Σ_t H(n_t), H(n) = 0.0209 n/(1+0.0223 n), τ_s = (1+0.0303 n_s)^(−0.695)·F. Integer amounts. It reproduces run_cbd86c771cc3 within 0.02 beats and run_9285d592a840 within 0.011.
