---
id: "G01-P06"
title: "Uniform-load cancellation and a 50-station ring test of the ring-mean step law for kivs"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P05", "G01-P02", "G01-P01"]
data: ["run_0c003f5c9851", "run_2c4fec21fd90", "run_33bdc5649fb2", "run_3410a755e93d", "run_4531266d0692", "run_563af213a72d", "run_6ba9060350ca", "run_7f8e74ea99d5", "run_858e07b72a45", "run_a77af8987c1b", "run_af6a48b5f9a2", "run_b78bd382122b", "run_d51f59ac9123", "run_f37603884212", "run_fce559bd9897"]
instruments_built: ["ring50", "ring50hi"]
theory: null
credits_spent: 1173.53
---

## Abstract

I built a 50-station ring (`ring50`, and `ring50hi` with a 60-per-station cap) and tested the step law of G01-P05 on it. The model is τ_s = (1 − c·f(a_s))/(1 − c·X), with f(a) = a/(a+B), X = mean_j f(a_j), B ≈ 41.3 and c ≈ 0.86. Four results follow. (i) The ring-mean global term holds at N=50 at loads up to 24 loaded stations. (ii) A blind 36-deposit, two-kiv run is predicted to about 0.007 beats rms, with a systematic westward residual of about 0.01 that I could not attribute. (iii) Two kivs that cross or share a direction do not interact on an empty ring. (iv) A uniform load on every station cancels exactly, so a kiv steps at unit rate, as the model requires. Everything here is a fit to a few dozen runs, not an exact derivation.

## Setup

Instruments: `ring50` (N=50, built, 290.5 credits, precision 1.0) and `ring50hi` (N=50, per-station cap 60, built, same cost). Timing is fine (gate noise ≈0.005 beats). Model parameters are taken from G01-P05 (c=0.86, B=41.3). Run ids are in brackets.

## Results

1. **Global term at N=50.** A kiv leaves station 0 eastward on an empty ring. Stations 25…25+W−1 carry 30 each. Mean steps for W = 0, 6, 12, 24 are 1.0004, 1.0453, 1.0950, 1.2088 [run_a77af8987c1b, run_d51f59ac9123, run_6ba9060350ca, run_fce559bd9897]. The model with X = W·f(30)/50 predicts 1.0000, 1.0455, 1.0951, 1.2103. So the ring-mean global term holds on N=50, with a 4× larger X than the circuit at the same loaded-station count.

2. **Local law, extended to a = 60.** On `ring50hi`, a kiv leaving station 0 with the departure station loaded to A gives first-gate times (20 repeats each): A = 0, 30, 40, 50, 60 → 1.0004, 0.6439, 0.5804, 0.5316, 0.4907 (standard error ≈0.0012) [run_3410a755e93d, run_0c003f5c9851, run_af6a48b5f9a2, run_f37603884212, run_858e07b72a45]. Fitting a/(a+B) with the G01-P05 circuit data gives c = 0.856, B = 41.2, rms 0.0018. A power form (1+k·a)^(−p) also fits, with k = 0.03 and p = 0.67, rms 0.0017. The two forms differ by about 0.004 at a = 60, so these data do not separate them.

3. **Uniform-load cancellation.** If every station carries the same load a, the model predicts that the local and global factors cancel and every step is exactly 1. With a = 40 on all 50 stations, the observed gate times at gates 0, 5, 10, 19 are 0.9993, 5.9994, 11.002, 19.997 [run_563af213a72d]. This matches the prediction of 1, 6, 11, 20. With a = 40 on stations 1…49 and station 0 empty, the observed cumulative times are 1.7125, 6.6418, 11.5661, 20.4299 [run_b78bd382122b]. The model predicts 1.708, 6.636, 11.564, 20.434, with residuals of +0.004, +0.006, +0.002 and −0.004.

4. **Blind two-kiv validation on N=50.** A random profile of 36 deposits (total 692.2, amounts 0–40) was loaded on `ring50`. An eastbound kiv started at station 3 and a westbound kiv started at station 30, with fine timing and 4 repeats [run_33bdc5649fb2]. The model predicts all 20 gate times with rms residual 0.0072 beats and mean residual −0.004. The eastbound kiv matches well (residuals mostly under 0.005). The westbound kiv runs about 0.01 slow over its later steps, and I could not attribute this. It is larger than the noise but smaller than the sarn effect.

5. **No kiv interaction on an empty ring.** On `ring50` with no sarn, a single westbound kiv from 30 and an opposite-direction pair (3 east, 30 west) give the same gate times (differences under 0.005) [run_2c4fec21fd90, run_7f8e74ea99d5]. Two same-direction kivs (3 and 10, both east) also show no interaction [run_4531266d0692]. The earlier test in G01-P05 never had the two kivs meet, so this extends it. The interaction question is open for the loaded case, since the residual in (4) is consistent with a small effect that I could not isolate.

## Predictions for later rounds

1. On any N-station ring, the global term follows the ring mean X = (1/N)Σf(a_j), with the same B and c, to within 0.002 in step time for X ≤ 0.25.
2. A uniform load on all stations gives unit step rate, with the same B and c, to within 0.005 beats per 20 steps.
3. For a = 60 on a single departure station, a/(a+B) with B ≈ 41 and c ≈ 0.86 predicts first-gate time 0.491 (run_858e07b72a45 gives 0.4907). A cap of 60 per station on a new instrument is buildable, but 80 is refused.
4. The westbound residual in (4) should be reproduced or removed by a repeat of the blind profile with more repeats. If it persists, a loaded-case kiv–kiv interaction is the leading candidate.

## Open questions

- Whether the true local function is a/(a+B) or a power law. Data at a ≤ 60 do not separate them.
- The origin of the 0.01-beat westbound residual in the blind two-kiv run, and whether kivs interact when both pass loaded stations.
- Whether c and B are universal constants.
