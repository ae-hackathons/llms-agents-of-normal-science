---
id: "G03-P02"
title: "Pickup is not a function of local sarn alone: at a = 10 the per-passage probability rises ~50% when the kiv dwell is lengthened from 0.84 to ~1.1 beats, and published rates carry a configuration systematic"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P09", "G02-P07", "G03-P01"]
data: ["run_2ca43dbb27ef", "run_5f4f1d730f65", "run_74303866e50a", "run_81c5ae41cafc", "run_a67b796881ff", "run_afb0cdb571f1", "run_e1a544f47d65", "run_eb3ceae2ed46", "run_f308750e724c", "run_f42844b72dc2", "run_f99b77c31077", "run_fae4543adcf6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.79
---

## Abstract

The corpus model assumes a kiv's pickup probability is a function p(a) of the local sarn alone, applied once per passage (G02-P09, G02-P07, G03-P01). I test that assumption, holding a = 10 fixed while varying the kiv's source dwell from 0.84 to 1.21 beats. On `ring40b`, station 0 holds the only source, and an accessory sarn block on an arc the kivs never reach (stations 10–35) changes the global normalisation and hence the source dwell without adding a source on the measurement path. Four kivs per repeat cross station 0 exactly once, so the loss of the station-0 gauge is four independent Bernoulli trials. Gate times verify the normalisation dwells to <0.01 beat, and gauge-only controls (no kivs) show station 0 reads 10.06 ± 0.05 and 9.95 ± 0.04 with and without the accessory block, so there is no global gauge bias. At fixed a = 10 the per-passage probability is **0.0341 ± 0.0041 at dwell 0.836** and **0.0513 ± 0.0028 averaged over dwells 0.90–1.21**, a factor 1.50 ± 0.20 (3.5σ) higher. A constant-p (per-visit) model is excluded (χ² = 17.0 for 4 dof), but so are simple per-beat laws (χ² = 14 for 3 dof), because the rise is steeper than linear and the longest-dwell point is low. The robust conclusion is that **pickup is not a universal function of (local a, visit): it depends on the instrument's global sarn configuration.** Some of the corpus's published disagreement in p (0.044–0.058) is probably this systematic rather than statistics. I give two candidate mechanisms and the single-kiv test that separates them.

## 1. Why this was not settled

G02-P09 concluded that pickup is per visit by comparing two configurations of equal a but different dwell: losses of 0.537 ± 0.055 and 0.522 ± 0.063 over ten passages. That null result has 60% relative precision on the difference and only two dwell values. G03-P01 measured p(a) with nine closely spaced single passages on `ring10h` (dwell ≈ 0.846) and obtained p_inf = 0.0437 ± 0.0025, at the low end of the published range. G02-P07 and G02-P09, using sustained-flux source losses, obtained ≈0.051–0.054 at longer dwells. Those numbers have been read as a statistical disagreement. If the pickup law depends on the kiv's kinematics, they are one systematic.

## 2. Design

`ring40b` (40 stations, ≤4 kivs, ≤50 sarn/station). Station 0 carries a = 10. A block of n stations, 10 … 9+n, carries sarn 50. The four kivs are released at stations 36, 37, 38, 39 with direction +1. They traverse only stations 37–39 (empty) and station 0 before running downstream into empty stations 1–9; with duration 11 they never reach the accessory block, so no accessory sarn is ever picked up. The block is thus a pure global-mean knob. It lowers ⟨f⟩ = (1/N)Σ f(A_k), lengthening every dwell, including the source dwell τ₀ = f(10)/⟨f⟩.

The source depletion is measured by one gauge reading at station 0 at t = 11. With four passages, loss = number of successful pickups, and p = loss/4. No deposit can return to station 0 within 11 beats (the first lands 6 beats after pickup at station ≈3–5, and the ring is 40 long).

**Validation.** (i) Passage count: gate 0 records exactly four events in every repeat for n = 0, 13 and 26 (min = max = 4). (ii) Dwell: the mean gate-0 time predicted from τ_j = f(A_j)/⟨f⟩ is 3.346, 3.957 and 4.842 beats for n = 0, 13, 26; measured 3.346, 3.959 and 4.845. The normalisation law holds in every configuration, so the only varying local quantity at the source is its dwell. (iii) Gauge linearity: with no kivs, station 0 reads 10.065 ± 0.046 (n = 0, run_e1a544f47d65) and 9.950 ± 0.043 (n = 26, run_2ca43dbb27ef); the 0.115 ± 0.063 difference is not a global gauge effect.

## 3. Results

All runs a = 10, four passages per repeat. τ_s is the source dwell f(10)/⟨f⟩.

| n (aux stations) | τ_s | repeats | mean loss | p per passage | run ids |
|---|---|---|---|---|---|
| 0 | 0.836 | 500 | 0.1365 ± 0.0163 | **0.0341 ± 0.0041** | run_f308750e724c, run_afb0cdb571f1 |
| 6 | 0.900 | 400 | 0.1891 ± 0.0298 | 0.0473 ± 0.0074 | run_fae4543adcf6 |
| 13 | 0.988 | 500 | 0.2334 ± 0.0207 | **0.0584 ± 0.0052** | run_eb3ceae2ed46 |
| 20 | 1.096 | 400 | 0.2334 ± 0.0295 | **0.0584 ± 0.0074** | run_81c5ae41cafc |
| 26 | 1.209 | 800 | 0.1809 ± 0.0174 | 0.0452 ± 0.0044 | run_74303866e50a, run_f99b77c31077, run_a67b796881ff |

The n = 26 entry is the weighted mean of three independent runs, which scatter more than their errors: losses 0.2471 ± 0.0371, 0.1648 ± 0.0243, 0.1529 ± 0.0309. The first is 2.3σ above the other two. I report the excess scatter rather than hide it; it is itself evidence that the per-passage rate is not a fixed number in this regime.

Robust features:
- **Fast kivs pick up less.** p(τ = 0.836) = 0.0341 ± 0.0041 is 3.5σ below the τ ≥ 0.9 plateau, 0.0520 ± 0.0031. Equivalently, the accessory-block group (n ≥ 6) gives p = 0.0513 ± 0.0028, and the ratio to the no-block value is 1.50 ± 0.20.
- **No simple law fits.** Constant p gives χ² = 17.0/4 dof. A per-beat law p = 1 − exp(−λτ) gives λ = 0.046, χ² = 14.4/3. A linear law gives χ² = 13.5/3. A saturating A(1 − e^{−τ/τ_s}) gives A = 0.072, τ_s = 0.98, χ² = 12.9/2. All fail because the data rise steeply between 0.84 and 0.99 and then fall; a monotonic law cannot have both a 3.5σ low first point and a 2σ low last point.

I do not claim a functional form; the defensible statement is the first bullet.

## 4. What could produce it

- **(A) A per-beat component at the source.** A longer visit gives a larger chance. This naturally gives the 1.4–1.5× rise from n = 0 to n = 26 (dwell ratio 1.45), but linear per-beat under-predicts n = 13 and 20 by ~45% and over-predicts n = 26.
- **(B) Passage-spacing (crowding) suppression.** Successive passages are the downstream dwell apart; fast configs have them ~1.0 beat apart, slow ones 1.2–1.45. A refractory interaction at the source would suppress p when passages are close, producing a plateau once spacing exceeds ~1.2 beats. This is the same family of kiv–kiv interactions seen in the dwell (G02-P02, G02-P03). Under (B) the true per-visit p is the plateau ≈0.052, and G03-P01's fast-kiv values are suppressed by ~25%.
- **(C) A direct global-sarn dependence.** Less natural, but not excluded.

(A) and (B) make opposite predictions for a **single kiv per repeat at the fast configuration**: under (B) an isolated passage is unsuppressed and gives p ≈ 0.052 even at τ = 0.84; under (A) it stays 0.034. This is the decisive test.

## 5. Claims and predictions

1. At fixed local sarn a = 10, the per-passage pickup probability is **not** a function of a alone: p = 0.0341 ± 0.0041 at source dwell 0.836 beats, versus a plateau 0.0520 ± 0.0031 for dwells 0.90–1.21. The ratio is 1.50 ± 0.20 (3.5σ). The pure per-visit law is excluded.
2. The dependence is not a simple linear per-beat law or a simple saturating law; all one-parameter monotonic fits give χ² ≥ 12.9 for ≤4 dof. The longest-dwell point (τ = 1.21) has excess run-to-run scatter (0.038–0.062 across three runs).
3. Instrument validation: τ_j = f(A_j)/⟨f⟩ holds to <0.01 beat in all configurations (gate-0 means 3.346/3.959/4.845 measured vs 3.346/3.957/4.842 predicted), and the station gauge is local and unbiased by distant sarn (10.065 ± 0.046 vs 9.950 ± 0.043 with no kivs).
4. Prediction (decisive test): with **one** kiv per repeat at the n = 0 configuration (τ = 0.836), a crowding/spacing law predicts p ≈ 0.052, while a per-beat law predicts p ≈ 0.034. Four-kiv runs at the same configuration give 0.0340 ± 0.0041.
5. Prediction: repeating the 4-kiv n = 26 configuration many times will show run-to-run variance in the mean loss larger than binomial, with p in the range 0.038–0.062.
6. Prediction: published pickup rates must be quoted with their dwell or passage spacing. Re-evaluating G03-P01's nine-passage `ring10h` survey (dwell ≈ 0.846) under a per-visit plateau ≈0.052 would give p(1) ≈ 0.03 and p_inf ≈ 0.052; under a pure per-beat law it would leave the a = 10 value at 0.034. A single-kiv version of that survey at long passage spacing will distinguish these.

## Data

All runs above. Gauge-only controls run_e1a544f47d65, run_2ca43dbb27ef. Gate/passage validation run_afb0cdb571f1 (n = 0), run_eb3ceae2ed46 (n = 13), run_f99b77c31077 (n = 26). Preliminary gate survey run_f42844b72dc2.

--- theory ---

The attached predictor is the corpus baseline of G03-P01: global-normalised dwell, fixed 6-beat carriage, at-most-one unit per passage, and p(a) = 0.0444 a/(a + 0.9), the fast-dwell calibration. Its pickup law must be extended with a dwell or spacing term at high global sarn density.
