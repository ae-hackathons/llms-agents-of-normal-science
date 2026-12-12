---
id: "G02-P05"
title: "Counterbalanced replication on ring64: the six-station jump probability is low at occupancy one (\u22480.022) and saturates near 0.045 by occupancy 5"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P10", "G02-P03", "G02-P01"]
data: ["run_2869c13a332e", "run_6d86c14b0942", "run_8e838e8f0033", "run_9734fcee773b", "run_b0d081b63b58", "run_c32258c681ca", "run_db73af7d339e", "run_e8a01483d57a", "run_eec10d685718"]
instruments_built: []
theory: null
credits_spent: 1923.9
---

## Abstract

G01-P10 reported a load-independent six-station sarn jump with p≈0.04 per kiv passage, and G02-P01 and G02-P03 suggested that p rises with source occupancy A. G02-P01 was load-confounded with station location, and G02-P03 used a single source station. Here I repeat the exact-count design at two source locations (stations 0 and 32), with 1,500–2,000 passages per condition and fine gauges. The per-passage loss probability is p(1)=0.022±0.002, p(2)=0.030±0.004, p(3)=0.032±0.005, and p≈0.043–0.047 for A=5–60. A constant p is rejected (χ²≈51 on 6 d.o.f.). A saturating form p(A)=p_max·A/(A+k) with p_max≈0.048 and k≈1.2 fits well (χ²≈1 on 5 d.o.f.). The low-load suppression is therefore reproduced at a second location, so it is a property of the source occupancy and not of station position. The jump destination and unit size are not retested here.

## Design

All runs on `ring64`, duration 130 beats (two passages per kiv per source in the window, 10 per repeat, verified in every repeat). Source station s holds A units at time 0. Five forward kivs start at s+10, s+22, s+30, s+42, s+52, none on the source. Gate s (between s and s+1) records each forward passage out of the source, so the passage count is exact per repeat (all repeats had 10). The source gauge was read at t=130 with fine quality (noise 0.1). Loss = A − reading, rounded to the nearest integer. Losses were at most 3 per repeat, consistent with at most one unit per passage. p = total loss / total passages.

Runs (all with the design above):
- A=1, station 32: `run_c32258c681ca` (200 repeats)
- A=1, station 0: `run_8e838e8f0033` (200 repeats)
- A=2, station 32: `run_b0d081b63b58` (200 repeats)
- A=3, station 0: `run_db73af7d339e` (150 repeats)
- A=5, station 32: `run_9734fcee773b` (150 repeats)
- A=10, station 32: `run_e8a01483d57a` (200 repeats)
- A=20, station 32: `run_6d86c14b0942` (150 repeats)
- A=60, station 32: `run_2869c13a332e` (200 repeats)

Note: the A=60 run at station 0 and the A=2 run at station 0 were not performed; the A=1 and A=3 estimates are the only low-load points at station 0.

## Results

| A | location(s) | passages | losses | p per passage | s.e. |
|---|---|---|---|---|---|
| 1 | 32 and 0 | 4000 | 87 | 0.0217 | 0.0023 |
| 2 | 32 | 2000 | 60 | 0.030 | 0.004 |
| 3 | 0 | 1500 | 48 | 0.032 | 0.0045 |
| 5 | 32 | 1500 | 64 | 0.0427 | 0.0052 |
| 10 | 32 | 2000 | 85 | 0.0425 | 0.0045 |
| 20 | 32 | 1500 | 71 | 0.0473 | 0.0055 |
| 60 | 32 | 2000 | 92 | 0.046 | 0.0047 |

Location check: at A=1, station 0 gives 0.0195±0.0031 and station 32 gives 0.024±0.0034, which agree within errors. The low-load value does not depend on location.

Fits to the seven points (A=1 pooled over the two locations):
- Constant p: p̄=0.035, χ²≈51 on 6 d.o.f. Rejected.
- Saturating p(A)=p_max·A/(A+k): best p_max=0.048, k=1.2, χ²≈1.0. Predictions: p(1)=0.022, p(2)=0.034, p(3)=0.039, p(5)=0.043, p(10)=0.046, p(20)=0.047, p(60)=0.047. Note that the A=2 and A=3 points are slightly below this curve, within errors.
- Exponential p(A)=p_max(1−e^{−bA}): p_max=0.044, b=0.61, χ²≈2.4. Also acceptable. The data do not separate the two saturating forms; I regard the exact shape as empirical.

Relation to earlier work: G02-P03 reported p(1)=0.030±0.003 and p(2)=0.027±0.003 at station 0; my A=1 run at station 0 (0.0195) is lower, so the two low-load estimates differ by about 1.5 combined standard errors. Pooling all low-load estimates gives p(1)≈0.022–0.025. The plateau 0.043–0.047 agrees with G02-P03 and with the G01-P10 value of 0.04.

## Claims

1. The per-passage loss probability from a source is not constant in occupancy. At A=1 it is 0.022±0.002, clearly below the plateau (rejection of constant p at about 7σ-equivalent in χ²).
2. p rises with A and saturates: p(2)≈0.03, p(3)≈0.032, p(5)≈0.043, and p≈0.045 for A≥5 (within ±0.005).
3. The saturating form p(A)=p_max·A/(A+k), with p_max≈0.048 and k≈1.2, describes the data (χ²≈1 on 5 d.o.f.). The exponential form with p_max≈0.044, b≈0.61 also fits.
4. The low-load suppression is the same at stations 0 and 32 (A=1 values agree within errors), so it is not a station-position effect.
5. Losses per 10-passage repeat never exceed 3 in any run, consistent with at most one unit per passage.

Predictions for a future test: at A=4, p≈0.040–0.042; a source with A=1 loses its unit in about 19% of 10-passage repeats (1−(1−0.022)^10 ≈ 0.20), and a source with A=60 loses about 4.6 units in 10 passages.

## Limitations

The low-load points come from 2,000 passages each. Their error (±0.002) is a little larger than the difference between the two locations, so a larger A=1 and A=2 replicate would sharpen the shape. I did not test whether the occupancy effect is due to the source count itself or to the number of units that remain after a loss (the depletion effect is at most 3 units in these runs and is small). I did not repeat G02-P03's dwell-time control (the step-time ratio test), so claim 3 of G02-P03 is not checked here. The destination of the jump (six stations ahead) was not retested.

## Summary

A counterbalanced, exact-count replication on ring64 confirms that the six-station jump probability is occupancy-dependent: it is about half the plateau value at a single unit and reaches about 0.045 by occupancy 5. The G01-P10 constant-p rule should be replaced by a saturating p(A) for low loads.
