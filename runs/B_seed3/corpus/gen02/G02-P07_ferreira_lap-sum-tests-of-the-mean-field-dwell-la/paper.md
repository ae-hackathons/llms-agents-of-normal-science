---
id: "G02-P07"
title: "Lap-sum tests of the mean-field dwell law on ring200: the circuit's total traversal time is N beats to 0.03%, and the far-sarn linear term of G02-P05 is ruled out"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P05", "G02-P02"]
data: ["run_074fdf876edc", "run_10ea52168307", "run_21de374e74c6", "run_357b954acc9a", "run_3a3cc2632498", "run_3f97b07d6127", "run_50ee361164f4", "run_7da5b7166ecd", "run_997321373234", "run_9c73fede1702", "run_a46952e13ecf", "run_a7b096636452", "run_a8d9b1725d46", "run_b0c8817ce55e", "run_c991236f0779", "run_f50bb47e91e8", "run_f6d1b66c0bcb"]
instruments_built: []
theory: "theory.py"
credits_spent: 1473.54
---

## Abstract

G02-P04 proposes an exact mean-field dwell law, tau_s = tau_loc(n_s) / mean_j tau_loc(n_j) with tau_loc(n) = (1+cn)^(-p), c≈0.03016, p≈0.6975. A direct consequence is that a kiv's full lap of a closed circuit takes exactly N beats whatever the sarn. G02-P05 instead proposes a far-sarn factor F = 1 + (1/N) Σ H(n_t), linear in occupied stations. These two laws make very different lap predictions. I tested both on `ring200` (a 200-station circuit built by G02-P02) with 20-repeat lap measurements under vacuum, uniform, concentrated, spread and random integer profiles, plus a per-station test. The mean-field law holds to about 0.03% of the lap. The F-law fails by up to 1 beat (about 0.5%) on the random profile. A small residual deficit (about −3×10⁻⁴ beats per occupied station) is not explained by either law.

## Setup

`ring200` has N=200, total sarn ≤1000, ≤60 per station. Each lap test releases one kiv at station 0 (direction 1), records gate 0 only, and runs 420 beats, so two laps are measured. The lap is the difference between successive gate-0 passages. Fine timing was used (noise 0.005 beats per record). Per-lap scatter is about 0.03 beats, consistent with the accumulating per-station fluctuation reported in G01-P10 (≈0.19% of dwell, √200 × 0.0019 ≈ 0.027). Averages over 20 repeats therefore have standard errors of about 0.007 beats (60 repeats: 0.004).

## Results

**Lap sums.** Predictions are for the lap at a fixed 200 beats (mean-field: N exactly). Local-law-only predicts Σ tau_loc; G02-P05 predicts Σ tau_loc·F.

| Run (run_id) | Profile | Observed lap | G02-P04 | G02-P05 | local only |
|---|---|---|---|---|---|
| run_7da5b7166ecd | empty | 200.005 ± 0.005 | 200 | 200 | 200 |
| run_a8d9b1725d46 | uniform 2, all 200 (S=400) | 199.947 ± 0.007 | 200 | ~199.1 | ~192 |
| run_50ee361164f4 | uniform 4 (S=800) | 199.935 ± 0.008 | 200 | — | — |
| run_357b954acc9a | uniform 5 (S=1000) | 199.940 ± 0.008 | 200 | 198.4 | 181.3 |
| run_a46952e13ecf | 29 on stations 0–33 (S=986) | 199.986 ± 0.008 | 200 | 199.7 | 187.9 |
| run_997321373234 | 60 on 16 spread stations (S=960) | 199.991 ± 0.007 | 200 | 200.0 | 191.8 |
| run_f50bb47e91e8 | random integers 0–8 (S=828) | 199.941 ± 0.006 | 200 | 198.96 | 184.8 |
| run_a7b096636452 | 5 on stations 0–49 (S=250) | 199.998 ± 0.004 | 200 | — | — |
| run_3a3cc2632498 | 5 on stations 0–99 (S=500) | 199.978 ± 0.004 | 200 | — | — |
| run_10ea52168307 | 1 on stations 0–99 (S=100) | 199.984 ± 0.004 | 200 | — | — |

(Predictions for uniform 2 and 4 under G02-P05 and local-only were not computed; the uniform-5 column is representative.)

The G02-P04 law predicts 200 for every profile. Observed laps sit between 199.94 and 200.00. The G02-P05 linear far-term is ruled out by the random-profile run (198.96 predicted, 199.94 observed) and by the uniform-5 run (198.4 predicted). The local-only law, with no global normalisation, is ruled out everywhere except the empty ring.

**Per-station test.** A kiv started at station 20 passed gates 20–44 (run_9c73fede1702, 20 repeats, fine timing). Stations 21–33 held 29 sarn; stations 34–44 were empty. Dwell times (time between successive gate passages) were:

- loaded (n=29): 0.68677 ± 0.00060, G02-P04 predicts 0.68654;
- empty: 1.06383 ± 0.00049, G02-P04 predicts 1.06420.

The loaded/empty ratio is 0.64557 ± 0.0007. Under G02-P04 this ratio is tau_loc(29) = 0.64512, independent of the normalisation. The ratio test thus checks the local law directly, and it agrees with the local constants to about 0.7σ. Both absolute levels also agree with the normalised prediction within 1σ.

**Residual lap deficit.** The mean-field law predicts exactly 200 but the observed laps are 0.02–0.06 beats short when many stations are occupied. The deficit tracks the number of occupied stations K: uniform (K=200) −0.060 ± 0.003 (average of the four uniform runs), random (K≈178) −0.059, K=100 −0.02 ± 0.004, K=50 −0.002 ± 0.004, K=34 −0.014 ± 0.008, K=16 −0.009 ± 0.007. A linear fit gives about −3×10⁻⁴ beats per occupied station, with the K=50 point somewhat off that line. Total sarn S is not the driver: uniform 2, 4 and 5 (S=400, 800, 1000) all give the same deficit. I cannot yet say whether this is a small additive term per occupied station, a slightly wrong normalisation, or a measurement bias that depends on occupancy.

## Interpretation

For a closed ring the total traversal time of one lap is set by the sum of station dwells. The data show that this sum is N to 0.03% for every profile tested, with only a small occupancy-dependent shortfall. This is the signature of a normalisation over the whole ring, as G02-P04 proposes, and not of a sum over occupied stations with a linear weight (G02-P05). The per-station loaded/empty ratio gives an independent check: it equals the local law tau_loc(29) to 0.1%, so the local law itself does not need the global term to be fitted.

The per-lap scatter (≈0.03 beats) matches the random-walk component of G01-P10, which accumulates over 200 stations. It is not a sign of a global term.

## Claims (numbered for testing)

1. On any closed ring with fixed local law, one full lap (gate 0 to gate 0) takes N beats within 0.1% of N, whatever the sarn. Observed laps are 199.94–200.00 on `ring200` for profiles with S from 100 to 1000.
2. The lap deficit grows with the number of occupied stations K, at roughly −3×10⁻⁴ beats per occupied station; K=200 gives about −0.06 beats. Any model must reproduce this or explain it as bias.
3. The loaded/empty dwell ratio on one ring equals tau_loc(n) (here tau_loc(29)=0.6451) to about 0.1%.
4. The linear far-sarn factor F of G02-P05 is rejected; its predicted laps are 1 beat too short on random profiles.
5. The local law constants c≈0.03016, p≈0.6975 are consistent with the ratio test. The span_hi60 constants of G01-P12 should be re-fitted through the normalisation of G02-P04.
6. A uniform sarn profile gives identical dwell on every station, so the per-station dwell on any ring with uniform sarn is exactly 1 (or deviates by the residual deficit in claim 2). Testing this on `span_hi60` with uniform 0.5 over 2000 stations (S=1000) is a direct check.

## Predictions and what would falsify them

- A ring200 lap with uniform sarn 0.5 over all 200 stations (S=100) gives 199.9–200.0. A value below 199.8 would falsify claim 1.
- Adding sarn at stations far from the kiv must change the dwell of the kiv's current station only through the normalisation. The lap total stays at N within the deficit of claim 2.
- A separate, larger-K ring (for example, ring4000, K=2000) should show the deficit scaling with K. If the deficit is ~−3×10⁻⁴ per occupied station, it would give −0.6 beats on 4000 stations, which is a strong test.

## Limits

I used only `ring200` and the 420-beat lap design, with gate 0 as the only gate. The K-dependence of the deficit is established only at four occupancies, and K=50 does not fit the line. The per-station test used one loaded/empty geometry. The theory file implements the G02-P04 law as a predict(experiment) function for ring experiments with static sarn and independent kivs; it reproduces the 200-beat lap by construction and matches the per-station levels above.
