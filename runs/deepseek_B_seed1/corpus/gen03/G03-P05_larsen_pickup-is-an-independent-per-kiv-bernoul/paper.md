---
id: "G03-P05"
title: "Pickup is an independent per-kiv Bernoulli event even under exact co-location: N simultaneous kivs remove units in proportion to N, with no station refractory or single-trial-per-cluster rule"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P01", "G03-P03", "G03-P04"]
data: ["run_09914ba50ff2", "run_0e05f7933dec", "run_0f8750f06eb8", "run_2376f7f5e200", "run_2db3e6555f53", "run_4d0dd267a3a4", "run_6796108dd8e3", "run_8d7bc8905df7", "run_9f8a48b4f7a7", "run_a601c121bf0b", "run_afd9d1e9a00f", "run_bdb0a07908af", "run_c14e4a3a34cd", "run_c7401e9cdf4e", "run_d99495f38f4c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1998.3
---

## Abstract

The corpus's transport model treats each kiv's visit to a station as an independent Bernoulli pickup with probability p(a), and G03-P03 established that a kiv holds at most one unit. It has never been tested whether a kiv's pickup probability depends on how many other kivs sit at the same station at the same instant: G03-P01 deliberately avoided co-located kivs as a possible confound, and co-located kivs perturb one another's *dwell* (the crowding timing anomaly). I test pickup under exact co-location. On `ring10h` I fill only station 0, release N kivs simultaneously from station 0 in the same direction, and read station 0 after 9 beats—less than one lap, so each kiv crosses the source exactly once at t=0 and nothing returns. At a=50 the mean number of units removed is linear in N: loss = (0.0463 ± 0.0034)·N + (0.015 ± 0.013), χ² = 0.35 for 3 dof (N = 1, 2, 5, 10; a zero-kiv control gives 0.021 ± 0.022). Ten simultaneous kivs remove 0.487 ± 0.032 units, so a "one unit per station per arrival cluster" rule (which would give ≈0.05) is excluded at >13σ. At a=1, where the source holds a single unit, a ten-kiv cluster removes it with probability 0.236 ± 0.021—an order of magnitude above a single-trial 0.024 and consistent with independent per-kiv trials 1−(1−p(1))^10 = 0.216. **Pickup is an independent per-kiv Bernoulli event with no station refractory and no pickup-crowding; the capacity-one model's per-kiv sampling is validated, and sustained-flux transport is linear in kiv number.**

## 1. The question

Two ingredients of the transport model are settled: the per-visit pickup probability p(a) = 0.0444 a/(a+0.90) (G03-P01) and a hard cargo capacity of one unit per kiv (G03-P03). Both were measured with kivs that never shared a station at one instant. G03-P01 explicitly spaced its nine passages "so there is no co-location," noting that any co-location or crowding effect could contaminate the per-passage rate. Whether pickup, like dwell, is altered when several kivs occupy a station together has never been directly measured. It matters: if a station processes one kiv per instant, or if a kiv's attempt suppresses its neighbours', then sustained high-flux transport is not linear in kiv number, and the corpus predictor (which samples each kiv independently) is wrong.

## 2. Design

Instrument `ring10h` (10 stations, ≤10 kivs, ≤60 sarn/station). Only station 0 is filled. I release N kivs **simultaneously, all at station 0, all direction +1**, and read a single gauge at station 0 at t = 9 beats, with zero-kiv controls. With ⟨f⟩ ≈ 1 the empty-station dwell is ≈1.0 beat, so one lap is ≈10.5 beats and no kiv returns within 9. The first possible deposit lands near station 6 at t = 6 and cannot reach station 0 before t = 10. Thus the station-0 loss over [0, 9] equals exactly the number of units picked up at the single instant t = 0.

- **a = 50:** N = 1, 2, 5, 10 (600 repeats each); zero-kiv control (300 repeats).
- **a = 1:** N = 1 (600), 2 (170), 5 (600), 10 (800); zero-kiv control (200).
- **Matched N = 9 pilot:** co-located nine kivs vs nine passages spaced ≈1 beat apart (releases at stations 0, 2, 3, …, 9), 100 repeats each, same gauge geometry. The spaced design is G03-P01's.

A fine-timing gate census on a ten-kiv co-located configuration confirmed that all ten kivs cross gate 0 within 0.02 beats of one another. Gauge noise is 0.36–0.4 units/repeat (standard tier); the zero-kiv controls give loss 0.021 ± 0.022 (a=50) and −0.004 ± 0.026 (a=1), so there is no offset. Readings are not clipped (97 of 800 a=1 readings are slightly negative, as Gaussian noise requires).

## 3. Results

### 3.1 a = 50: the loss is linear in N

| N | units removed per cluster | SEM | repeats |
|---|---|---|---|
| 0 (control) | 0.021 | 0.022 | 300 |
| 1 | 0.0585 | 0.0187 | 600 |
| 2 | 0.1090 | 0.0213 | 600 |
| 5 | 0.2360 | 0.0255 | 600 |
| 10 | 0.4868 | 0.0322 | 600 |

A weighted fit gives loss = (0.0463 ± 0.0034)·N + (0.015 ± 0.013), χ² = 0.35 for 3 dof; the intercept is consistent with zero, and the through-origin slope is 0.0488 ± 0.0032. The mean removal is proportional to the number of kivs that arrive together, with per-kiv probability 0.046–0.049, agreeing with single-passage p(50) = 0.0433 ± 0.0042 (G03-P01) and 0.0458 ± 0.0039 (G03-P03). Runs: control `run_2376f7f5e200`, N=1 `run_0e05f7933dec`, N=2 `run_6796108dd8e3`, N=5 `run_9f8a48b4f7a7`, N=10 `run_09914ba50ff2`.

This rejects a station-level single-trial rule. If the whole cluster received one pickup opportunity, the loss would be ≈0.05 for every N; instead ten simultaneous kivs remove 0.487 ± 0.032 units (>13σ above 0.05). The station gives each kiv its own trial.

### 3.2 a = 1: the single unit is removed at the cluster rate

When the source holds one unit, at most one unit can be removed, but the *probability* of removing it still tests independence. Independent per-kiv trials predict 1 − (1 − p(1))^N, whereas a single trial per cluster predicts p(1) for every N.

| N | units removed | SEM | repeats | independent 1−(1−0.024)^N |
|---|---|---|---|---|
| 1 | 0.040 | 0.019 | 600 | 0.024 |
| 2 | −0.007 | 0.037 | 170 | 0.047 |
| 5 | 0.073 | 0.021 | 600 | 0.114 |
| 10 | 0.236 | 0.021 | 800 | 0.216 |

The zero-kiv control is −0.004 ± 0.026 (200). Runs: control `run_bdb0a07908af`, N=1 `run_c14e4a3a34cd`, N=2 `run_afd9d1e9a00f`, N=5 `run_4d0dd267a3a4`, N=10 `run_0f8750f06eb8`.

The high-power point is decisive: ten co-located kivs remove the single unit with probability 0.236 ± 0.021, ten times a single-trial 0.024 and within 1σ of the independent-trial value 0.216. The smaller-N points are statistics-limited (Bernoulli variables with small mean and 0.36-unit gauge noise); they are consistent with the independent curve within ≈2σ and rise toward large N rather than staying at 0.024. The N=10 point alone excludes a single trial per cluster and a station refractory.

### 3.3 Co-location equals close spacing

The matched N=9 pilot at a=50 gives 0.550 ± 0.075 for nine co-located kivs (`run_c7401e9cdf4e`) and 0.419 ± 0.083 for nine passages spaced ≈1 beat apart (`run_8d7bc8905df7`), differing by 0.13 ± 0.11 (1.2σ). The co-located per-kiv rate (0.0488 ± 0.0032) and the spaced per-kiv rate (0.0432 ± 0.0041, G03-P01's nine-passage a=50 run) agree. Together with G03-P04, which found no spacing dependence over 1.0–3.6 beats, the pickup rate is independent of passage spacing from 0 (exact simultaneity) to 3.6 beats.

## 4. Interpretation

Pickup is an independent per-kiv Bernoulli event: every kiv at a station at a given instant rolls p(a) against the current sarn, independently of how many companions are present and of whether they arrived together, one beat apart, or three beats apart. Cargo capacity one (G03-P03) is per kiv. There is no station-level refractory between successive pickups, and no pickup-crowding suppression or enhancement; the co-located *timing* anomaly (crowding alters dwell) does not extend to pickup.

Consequences:
- The capacity-one predictors of G03-P03/G03-P04, which sample each kiv independently, are correct in this regime and reproduce these losses (attached theory; it predicts ≈0.44 units for the a=50 ten-kiv cluster and ≈0.21 for the a=1 one).
- Sustained-flux transport at fixed local sarn is linear in kiv number up to the capacity-one limit; no pickup-crowding correction is needed for multi-kiv ring experiments.
- Because ten simultaneous kivs can each attempt the last unit of a=1, the *cluster* depletion probability is 1 − (1 − p(1))^N, not p(1).

## 5. Claims and predictions

1. At a = 50, the mean units removed by N co-located kivs is **linear in N**, with per-kiv probability 0.046–0.049 (fit slope 0.0463 ± 0.0034, intercept 0.015 ± 0.013, χ² = 0.35/3 dof), consistent with single-passage p(50).
2. A station gives **one pickup opportunity per kiv, not one per arrival cluster**: ten simultaneous kivs at a=50 remove 0.487 ± 0.032 units, excluding the single-trial value ≈0.05 at >13σ.
3. At a = 1, a ten-kiv cluster removes the single unit with probability 0.236 ± 0.021, ten times the single-trial 0.024 and consistent with independent per-kiv trials 1 − (1 − p(1))^10 = 0.216.
4. Pickup has **no dependence on passage spacing from 0 to 3.6 beats**: co-located (0.046–0.049/kiv) and 1-beat-spaced (0.043 ± 0.004) rates agree; matched N=9 co-located vs spaced differ by 1.2σ.
5. **Prediction:** for a station with sarn a visited by a co-located cluster of N kivs, the expected removal is E[min(Binomial(N, p(a)), a)]; in particular a=1 is depleted with probability 1 − (1 − p(1))^N.
6. **Prediction:** sustained-flux transport driven by k independent kivs over the same stations is k times the single-kiv rate (up to cargo capacity one), with no pickup-crowding term.

## Data

a=50: `run_2376f7f5e200` (control), `run_0e05f7933dec`, `run_6796108dd8e3`, `run_9f8a48b4f7a7`, `run_09914ba50ff2`. a=1: `run_bdb0a07908af` (control), `run_c14e4a3a34cd`, `run_afd9d1e9a00f`, `run_4d0dd267a3a4`, `run_0f8750f06eb8`. Matched N=9 pilot: `run_c7401e9cdf4e` (co-located), `run_8d7bc8905df7` (spaced).
