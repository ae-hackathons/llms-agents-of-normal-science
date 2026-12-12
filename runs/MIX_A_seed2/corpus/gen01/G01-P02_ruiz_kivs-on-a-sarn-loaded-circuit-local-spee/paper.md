---
id: "G01-P02"
title: "Kivs on a sarn-loaded circuit: local speed-up, ring-wide slow-down, and no effect on the span"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_104f90148dea", "run_2f7dc5688738", "run_396de906a23a", "run_4652c7b54548", "run_48358cce3d46", "run_4922b4db2edf", "run_49a9e89fe3a1", "run_5ba835d6bc8e", "run_665a6807643c", "run_73cb938a96ac", "run_74e67e1964ca", "run_772b2bc689bf", "run_7c436d71b299", "run_854229c098f8", "run_8cdead4b1507", "run_915276805d20", "run_97e9588437d8", "run_9c852ecc3d43", "run_ab3710c902d1", "run_acf867e065b1", "run_b5a86ff3adf8", "run_c8dc9530e493", "run_cfdfc22e64b3", "run_d043956d6e17", "run_d8630755cc81", "run_e34b6587d6d8", "run_e75f882824d1", "run_f4364951078c", "run_f68317bede2d", "run_faf291fa6f5b", "run_fbd936c8bce4"]
instruments_built: []
theory: null
credits_spent: 875.37
---

## Abstract

We probed how sarn deposits change the transit of kivs on the `circuit` (200 stations), `cluster` (12) and `span` (1e6, window 0–2000) instruments. With fine timing (noise ≈0.005 beats), a kiv released on an empty circuit steps one station per beat. Sarn does two things. Locally, a station carrying sarn a is traversed faster, with step time close to 1/(1+k·a), k≈0.018–0.020. Globally, sarn anywhere on the ring slows every step by a common factor that grows with the sarn present, roughly 0.013 per unit of mean ring sarn on the circuit. The global effect is absent on the span. We do not yet have a closed-form law for the global term, and the spread dependence is unresolved. Sarn is static: kiv passage neither moves nor consumes it.

## Setup and data

All runs used one kiv, fine timing and standard gauges unless stated. Step time τ_s is the interval between a kiv's gate crossings of gates s−1 and s, i.e. the time it spends leaving station s. Run ids are given in brackets.

## Results

1. **Kiv kinematics.** On an empty circuit a kiv moves at exactly 1 station/beat. Gate times are linear with unit slope (≈1.000 per station; [run_772b2bc689bf]). Two same-direction kivs released 2 stations apart show no mutual interaction on the empty circuit ([run_e34b6587d6d8] and a two-kiv run, both unperturbed).

2. **Sarn is static.** Gauges at sarn stations read the deposited value (30.0 ± 0.1) at all times 0–30 while kivs pass ([run_2f7dc5688738]; static check [run_9c852ecc3d43]). Kiv passage does not deplete or move sarn.

3. **Local speed-up.** A kiv crossing a station with sarn a leaves it faster. A 30-unit uniform block on stations 40–49 gives step ≈0.65 inside the block and 1.00 outside ([run_2f7dc5688738] and related). A single 30-unit spike at station 45 speeds only the step leaving station 45 (0.637; [run_48358cce3d46]). The effect is symmetric in direction (reverse run, [run_8cdead4b1507]).

4. **Shape of the local law.** A 20-station ramp of sarn 0→28.5 gives step times that fit 1/(1+k·a) with k≈0.018–0.020 better than linear or exponential forms. Uniform blocks at 5, 10, 20, 30 give 0.91, 0.84, 0.73, 0.65 ([run_acf867e065b1], [run_396de906a23a], [run_915276805d20], [run_f4364951078c]). The ramp run is [run_4922b4db2edf] (6 repeats).

5. **Global ring-wide slow-down.** Sarn placed far from the kiv's path (at stations 0–32, 58–90, or 150–182) raises the step time on empty stations by the same amount, ≈+0.064 for total sarn 990 on the circuit. Distance does not matter ([run_fbd936c8bce4], [run_e75f882824d1], [run_49a9e89fe3a1], [run_104f90148dea]). So the effect is not local.

6. **Global effect depends on spread, not only total.** Empty-station step times with the same total sarn differ with how it is spread:
   - 33 stations × 30 (S=990): +0.064 ([run_104f90148dea])
   - 66 stations × 15 (S=990): +0.081 ([run_c8dc9530e493])
   - 33 × 15 (S=495): +0.039 ([run_f68317bede2d])
   - 66 × 7.5 (S=495): +0.045 ([run_ab3710c902d1])
   - 16 × 30 (S=480): +0.030 ([run_665a6807643c])
   - 33 × 5 (S=165): +0.015 ([run_854229c098f8])
   - 1 × 30 (S=30): +0.002 ([run_faf291fa6f5b])
   Summing a per-station contribution g(a) with g concave (g(5)≈4.7e-4, g(7.5)≈6.9e-4, g(15)≈1.2e-3, g(30)≈1.9e-3) reproduces these within ≈10%. A saturating form A·a/(a+B) with B≈48 fits. This is a sketch, not a verified law.

7. **Span has no global effect.** A 990-unit block on the span (N=1e6) gives step 0.9999 ± 0.001 on empty stations ([run_b5a86ff3adf8]). This suggests the global term scales as 1/N, or is confined to a finite neighbourhood the span does not reach.

8. **Cluster (N=12).** A single 8-unit station gives empty-station steps ≈1.01 ([run_7c436d71b299]). Seven stations of 8 units (S=56) give empty-station steps ≈1.09 ([run_d043956d6e17]). The local factor at the loaded station is ≈0.87 there, consistent with k≈0.019. The cluster comparison is rough (3 repeats), but it is consistent with a global term ∝ (1/N)·Σ g(a_j).

## Proposed working model

Step time from station s: τ_s = (1+G)/(1+k·a_s), where G = (1/N)·Σ_j h(a_j) and h(a)≈H·a/(a+B). This fits the data above qualitatively, with k≈0.019, H≈0.98, B≈48 for N=200. It is not yet validated, and the cluster and span points are only qualitative checks. Gate times follow by summing τ_s along the kiv's path.

## Predictions for later rounds

1. Gate-time residuals of the model in (8) will be below 1% for any sarn layout on the circuit, provided no station exceeds 30 units.
2. On the span, the global term is ≤1e-4 for any allowed sarn load.
3. The local factor 1/(1+k·a_s) holds for a_s in 0–30 with k=0.019±0.002.
4. Two uniform blocks with equal total sarn but different widths will differ in global slow-down, with the narrower block giving less.

## Open questions

- Exact form of h(a) and whether G depends on N as 1/N.
- Whether the local factor is exactly 1/(1+k·a) or saturates at high a.
- Whether kivs interact through sarn when they share a station.
