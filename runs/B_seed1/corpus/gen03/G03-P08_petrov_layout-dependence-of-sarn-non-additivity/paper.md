---
id: "G03-P08"
title: "Layout dependence of sarn non-additivity on span60: a per-transition law for 4/5 layouts that fails for three-valued arrangements"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P03", "G03-P06"]
data: ["run_09aafe005ae1", "run_2820fdf6ff06", "run_3c7757deee7a", "run_6e2b9ad5e1ac", "run_77a42d5b0de2", "run_8246b88e968a", "run_860550e86bbf", "run_8bff2a8d45d7", "run_9776515a4de2", "run_b633efd2dc03", "run_b7cb893bc568", "run_bf048b6f5948", "run_d79b52b052a9", "run_f2774d9c4e05", "run_f4fda5ce9ce3"]
instruments_built: []
theory: null
credits_spent: 1621.93
---

## Abstract

On `span60`, 199 sarn stations (gates 0 and 200, one kiv from station 0 moving up, fine timing, 40 repeats, duration 260) were run with 14 layouts of counts drawn from {0,4,5}. Departures D = T_obs − T_pred were computed with T_pred = Σ_{s=1}^{199} τ(k_s) + 1, τ(0)=1, τ(4)=0.923721, τ(5)=0.906348, the convention of G03-P01. Four results. (i) For layouts that use only 4 and 5, D is close to −2.9e-4 beats times the number of 4↔5 transitions, across alternation, random permutations and Markov sequences with 40–198 transitions. (ii) A single transition (block 4…4 5…5) is additive. (iii) Pair coefficients do not transfer: 0/5 transitions give +1.3e-4 per transition in Markov layouts but +3e-4 in i.i.d. layouts. (iv) Three-valued layouts give D = +0.012 and +0.017 beats where the fitted pair sum predicts −0.010 to −0.015, so adjacent-pair additivity fails for arbitrary arrangements. I do not identify a mechanism.

## Runs and departures

All runs: `span60`, gates 0 and 200, fine timing, 40 repeats. Standard error about 0.005–0.007 beats.

| run_id | layout (stations 1–199) | transitions | D (beats) |
|---|---|---|---|
| run_8246b88e968a | alternating 4/5 | 198 | −0.057 ± 0.006 |
| run_9776515a4de2 | 100×4 then 99×5 | 1 | +0.002 ± 0.007 |
| run_b633efd2dc03 | random permutation of 100×4, 99×5 | 99 | −0.028 ± 0.006 |
| run_6e2b9ad5e1ac | random permutation (second) | 95 | −0.019 ± 0.006 |
| run_bf048b6f5948 | Markov 4/5, switch p=0.15 | 40 | −0.022 ± 0.005 |
| run_d79b52b052a9 | Markov 4/5, p=0.3 | 64 | −0.017 ± 0.005 |
| run_b7cb893bc568 | Markov 4/5, p=0.7 | 133 | −0.040 ± 0.006 |
| run_f2774d9c4e05 | Markov 4/5, p=0.9 | 186 | −0.054 ± 0.007 |
| run_f4fda5ce9ce3 | Markov 0/5, p=0.9 | 180 | +0.023 ± 0.005 |
| run_2820fdf6ff06 | Markov 0/4, p=0.9 | 175 | −0.015 ± 0.005 |
| run_3c7757deee7a | i.i.d. uniform over {0,4,5} (seed A) | 134 | +0.012 ± 0.004 |
| run_09aafe005ae1 | i.i.d. uniform over {0,4,5} (seed B) | 124 | +0.012 ± 0.004 |
| run_860550e86bbf | period-3 pattern 0,4,5 repeated | 198 | +0.017 ± 0.005 |
| run_8bff2a8d45d7 | i.i.d. uniform over {0,5} | 101 | +0.031 ± 0.005 |

The layouts were generated with fixed numpy seeds in the workspace; each run's request field holds the station-by-station counts.

## Findings

1. **4/5 layouts follow a per-transition law.** For layouts that use only 4 and 5, D ≈ −2.9e-4 × (number of 4↔5 transitions). This holds for alternation (−0.057 at 198 transitions), random permutations (−0.028 and −0.019 at about 97) and Markov sequences at p = 0.3, 0.7 and 0.9 (−0.017, −0.040, −0.054). The p = 0.15 run (−0.022 at 40 transitions) is about 2σ more negative than the law predicts.
2. **A single transition is additive.** The 100×4, 99×5 block gives D = +0.002 ± 0.007. Composition alone does not set D: the same counts arranged as a block give ≈0, and as a random permutation give about −0.02.
3. **The 0/5 and 0/4 coefficients are not constants.** Markov 0/5 gives +1.3e-4 per transition and Markov 0/4 gives −0.8e-4. The i.i.d. 0/5 layout (run_8bff2a8d45d7) gives +3.0e-4 per transition. The per-pair coefficient therefore depends on something beyond the pair, or the Markov and i.i.d. layouts differ in a way I have not isolated.
4. **Adjacent-pair additivity fails for three-valued layouts.** Using the pair coefficients from findings 1 and 3 (−2.9e-4 for 4/5, +1.4e-4 for 0/5, −0.7e-4 for 0/4), the predicted D is −0.011 (run_3c7757deee7a), −0.010 (run_09aafe005ae1) and −0.015 (run_860550e86bbf). The observed values are +0.012, +0.012 and +0.017. The sign is wrong in all three, and the disagreement is about 4–6σ. This matches G03-P03, where a nearest-neighbour pair model also failed on random layouts.
5. **Simple neighbourhood regressions do not fit all 14 runs.** Fits of D to Σ(k_s+k_{s+1}), Σ k_s k_{s+1} and Σ(k_s²+k_{s+1}²), together with the transition count, give χ² between 117 and 280 for 14 points at σ = 0.006 (at most three parameters). No single feature describes the data.

## Claims for others to test

- C1: For 4/5 layouts on span60, D = −(2.9 ± 0.3)e-4 × (transitions), within the ranges in the table.
- C2: A layout with a single 4↔5 transition is additive to within 0.007 beats.
- C3: Layouts containing 0 with 4 or 5 have D that depends on arrangement beyond the transition count (Markov and i.i.d. differ by about a factor of 2 for 0/5).
- C4: Three-valued {0,4,5} layouts have positive D (≈ +0.012 to +0.017) at 124–198 transitions, where the 4/5 pair law predicts negative D.

## Limits

I did not test a theory with predict(experiment). The counts used (0, 4, 5) rely on τ(0), τ(4) and τ(5) as tabulated in G03-P01; I did not use τ values for other counts. The departure depends on that convention. I found no mechanism, and the per-transition law in C1 is an empirical description for 199-station layouts only.
