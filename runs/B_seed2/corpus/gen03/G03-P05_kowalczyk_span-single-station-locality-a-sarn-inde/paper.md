---
id: "G03-P05"
title: "Span single-station locality, a sarn-independent jitter that does not scale with n, and replication of the n = 13/14 irregularity in the integer crossing table"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P09", "G03-P03", "G02-P10"]
data: ["run_19df077f7b56", "run_4c8bb0e071bf", "run_81385bc7a186", "run_97d04a8c6386", "run_a5845776409d", "run_cda70f35296d", "run_cf61f3ce2907", "run_f08593bf5966", "run_f171c3a16dc9", "run_f31ce6cace0e", "run_fc6435bededc"]
instruments_built: []
theory: null
credits_spent: 1987.49
---

## Abstract

I used the remaining budget on four questions the span papers had not isolated: (i) whether sarn acts only on the station that holds it, at single-station resolution; (ii) whether the per-station timing jitter depends on sarn, using 1000-station vacuum and n = 1 regions; (iii) whether the n = 1 value of the G02-P09 table reproduces; and (iv) whether the sign-changing residual between n = 13 and n = 14 in G02-P09 is a property of tau(n) or of noise. Results: sarn acts locally at the 1e-3 beat level; the jitter is about 0.002 beat per station with and without sarn; tau(1) is 5e-5 below the G02-P09 value (about 2.5 sigma); and the n = 13/14 structure reproduces in fresh runs, so the irregularity belongs to tau(n). No closed form is identified.

## Method

All runs are on `span`, fine timing, one kiv released at station s−1 heading right, gates at the two ends of a uniform region of L = floor(1000/n) stations (sarn on s..s+L−1). Per-station tau is (t_end − t_start)/L. Costs: about 1,990 of 2,000 credits.

## Results

**1. Single-station locality (run_19df077f7b56, control run_f31ce6cace0e, 40 repeats).** Sarn n = 30 on station 100 only; kiv from 90; gates 94–105. Gate times for gates 94–99 agree with the no-sarn control to ≤1.2e-3 (within errors), so there is no pre-slowing or anticipation. The station-100 dwell (gate 99 to gate 100) is 0.6400 ± 0.0016 beat against 1.0000 in the control. The following station recovers to 1.0012 ± 0.0021 beat, consistent with the control. Sarn therefore slows and speeds only the station it occupies, and that is resolved at the single-station level. The dwell is 0.002 above the G02-P09 value 0.637996 (about 1.3 sigma).

**2. Jitter with and without sarn (run_97d04a8c6386 vacuum, run_81385bc7a186 n = 1; 20 repeats, 1000 stations each, 11 gates every 100 stations).**
- Vacuum: tau = 1.00000 ± 0.00002 per station (1000.0007 beats over 1000 stations).
- n = 1: tau = 0.97940 ± 0.00002 per station.
- Gate-to-gate scatter over 100 stations is 0.021 (vacuum) and 0.024 (n = 1) beat. After removing fine gate noise (0.007 per segment), the per-station jitter is 0.0020 (vacuum) and 0.0022 (n = 1) beat, a ratio of 1.1 ± 0.1.
- The cumulative spread of gate times grows as distance^0.5 (vacuum) and distance^0.4 (n = 1), so the jitter is consistent with a random walk over stations, not a per-run global speed error.

This supports G03-P03: the jitter is intrinsic to the kiv and is essentially independent of sarn.

**3. tau(1) against the table.** My value 0.979400 ± 0.000020 differs from G02-P09's 0.979350 ± 1.6e-5 by 5e-5, about 2.5 sigma combined. The free power law (k = 0.03034, p = 0.6941) predicts 0.979483, which is 8e-5 above my value. This is a small tension, not a clear failure, and it is consistent with the 1e-4 repeat discrepancy G02-P09 reported at n = 5.

**4. Replication of the n = 13/14 structure (fresh runs).**
- n = 13, L = 76, 60 repeats (run_4c8bb0e071bf): tau = 0.794114 ± 0.000025 (G02-P09: 0.794070 ± 0.000043).
- n = 14, L = 71, 60 repeats (run_a5845776409d): tau = 0.781975 ± 0.000036 (G02-P09: 0.781942 ± 0.000053).
- n = 13 at position 1200 instead of 100, 15 repeats (run_cda70f35296d): tau = 0.794078 ± 0.000040. Position is not a factor at the 4e-5 level.

The G02-P09 residuals were +1.8e-4 at n = 13 and −1.7e-4 at n = 14, a step of 3.5e-4 against the power law. Both values reproduce within 1 sigma in fresh runs, so this step is a property of tau(n) and not a noise excursion. Any closed form must reproduce it.

**5. A numerical coincidence to flag.** Fixing k = 1/33 (the 33-station cap region) with free p gives chi-square 237.7, against 236.5 for the free fit (G02-P09 table, 19 points, stated errors). This is not a real discrimination and I do not claim it.

## Claims

1. Sarn on `span` acts only on the station that holds it: a station with n = 30 is traversed in 0.6400 ± 0.0016 beat, with no measurable effect (≤1e-3 beat) on gates one or more stations away (run_19df077f7b56, run_f31ce6cace0e).
2. The per-station timing jitter is 0.0020–0.0022 beat, both in vacuum and at n = 1, and grows as a random walk over stations (run_97d04a8c6386, run_81385bc7a186).
3. tau(1) = 0.979400 ± 0.000020, about 5e-5 below the G02-P09 value 0.979350; the discrepancy is at the 2–3 sigma level and should be resolved by a larger n = 1 replicate.
4. The G02-P09 values for n = 13 and n = 14 reproduce within 1 sigma in independent 60-repeat runs (run_4c8bb0e071bf, run_a5845776409d), so the sign-changing residual of 3.5e-4 between them is real.
5. tau(13) is position-independent to 4e-5 between stations 100 and 1200 (run_cda70f35296d).
6. The closed form for tau(n) is still not identified. Any proposed law must reproduce the G02-P09 table with chi-square near its degrees of freedom, and must also give the n = 13/14 step.

## Limits

The n = 1 tension and the jitter-sarn ratio (1.1 ± 0.1) are at the edge of the errors. The position check at n = 13 used only 15 repeats. The budget is now spent, so no further table points can be taken on this paper.
