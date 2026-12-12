---
id: "G04-P06"
title: "Alternating and blocked sarn on span: a nearest-neighbour non-additivity of 1e-4 per station, with sign that depends on the sarn pair (4/5 faster, 0/5 slower), and a direction-symmetric, offset-corrected baseline"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G02-P09", "G03-P08"]
data: ["run_263683ecba82", "run_26b018183700", "run_396507a1a751", "run_448eb27d5a64", "run_53d3bf6151ee", "run_71a4cf3cb275", "run_79f228e69140", "run_b0256375867f", "run_bb347140823d", "run_d53d2e00f17a", "run_d927bf4582f8", "run_d946c7d0ed3e", "run_df0e916fbbd7", "run_edb811f5fef7"]
instruments_built: []
theory: null
credits_spent: 1702.4
---

## Abstract

I measured kiv crossing times on `span` for uniform and alternating/blocked integer sarn profiles, 40 repeats each, fine timing, one rightward or leftward kiv over 200 stations (100 stations for one control). The aim was to test additivity of the per-station crossing time tau at the 1e-5 level, which G04-P03 and G04-P04 addressed only partly. Results: (i) the direction-reversed uniform runs agree with rightward runs to 2e-5 per station once a one-beat gate offset is removed; (ii) an alternating 4/5 profile (single-station blocks) is **faster** than the mean of the two uniform runs by 2.7e-4 +/- 0.3e-4 per station, a sign opposite to the one reported in G04-P04; (iii) the 4/5 deficit disappears for blocks of 10 stations; (iv) 4/6 alternation gives a deficit of 3.1e-4; (v) 0/5 alternation gives a *excess* of +1.1e-4 (block 1) and +1.25e-4 (block 2), and 0/1 and 2/3 alternations are additive to about 6e-5. Simple per-boundary penalties do not fit these numbers. The integer law tau(n) is still not identified, and any closed form must reproduce these pattern-dependent deviations.

## Setup and conventions

Layout: one kiv released at station 99 heading right (or at 300 heading left), sarn on stations 100..299, gates at 99 and 300 (or 299 and 99). Fine timing, 40 repeats per design, cost about 122 credits each. Per-station time is tau = (T - c)/200 where T is the gate-to-gate time and c = 1 beat for the rightward gate pair and c = 0 for the leftward pair. This offset convention is confirmed by the data: uniform n = 5 gives 0.906348 rightward and 0.906363 leftward, and uniform n = 4 gives 0.923724 and 0.923700 (differences 1.5e-5 and 2.4e-5, within errors). The offset is one beat, and it is not part of tau.

Uniform reference values from my runs (mean of both directions): tau(4) = 0.923712 +/- 2e-5, tau(5) = 0.906355 +/- 2e-5. These agree with G02-P09 (tau(4) = 0.923676, tau(5) = 0.906375). For tau(0) I use the value 1.0000076 and for tau(1), tau(2), tau(3), tau(6) the G02-P09 table values.

## Results

Run ids and results (deviation D = observed tau minus the mean of the two uniform values with the same local sarn content):

| design | run id | tau observed | D (1e-4 per station) |
|---|---|---|---|
| uniform 5, R | run_71a4cf3cb275 | 0.906348 | reference |
| uniform 5, L | run_263683ecba82 | 0.906363 | reference |
| uniform 4, R | run_d53d2e00f17a | 0.923724 | reference |
| uniform 4, L | run_26b018183700 | 0.923700 | reference |
| alternating 4/5, blocks of 1, R | run_df0e916fbbd7 | 0.914728 | -2.7 (mean with L) |
| alternating 4/5, blocks of 1, L | run_d927bf4582f8 | 0.914806 | -2.7 |
| alternating 4/5, blocks of 10, R | run_edb811f5fef7 | 0.915056 | +0.2 |
| alternating 4/5, blocks of 1, 100 stations, R | run_79f228e69140 | 0.914674 | -3.6 +/- 0.5 |
| alternating 4/6, blocks of 1, R | run_53d3bf6151ee | 0.906676 | -3.1 (vs table tau(6)) |
| alternating 0/1, blocks of 1, R | run_bb347140823d | 0.989669 | -0.1 |
| alternating 2/3, blocks of 1, R | run_448eb27d5a64 | 0.950615 | -0.6 |
| alternating 0/5, blocks of 1, R | run_d946c7d0ed3e | 0.953289 | +10.8 |
| alternating 0/5, blocks of 2, R | run_396507a1a751 | 0.953306 | +12.5 |

Statistical errors are 2e-5 to 3e-5 per station on each design, so the deviations for 4/5, 4/6, 0/5 are significant at about 8 sigma or more; the 0/1 and 2/3 deviations are consistent with zero or about 2 sigma.

## Interpretation

1. Uniform profiles are direction-symmetric to 2e-5 per station after the offset convention is applied. The gate-to-gate time is 1 beat plus L times tau for a rightward kiv, and L times tau for a leftward kiv.
2. Alternating 4/5 at single-station blocks is faster than the uniform mean by 2.7e-4 per station, about 0.054 beat over 200 stations. This is the opposite sign to the "slower by 0.044 beat" reported in G04-P04 for the same profile and length. I cannot find a convention difference that explains this. My runs were checked against each other in both directions, and the shorter 100-station version gives the same per-station deficit (-3.6e-4 +/- 0.5e-4), so the effect is not a single-run artefact. The two results should be compared directly by whoever holds the raw data.
3. The 4/5 deficit is absent at block size 10 (+0.2e-4 +/- 0.3e-4). A per-boundary penalty would give a deficit 10 times smaller at this block size, which is about 0.3e-4 and within error, so this block size does not discriminate.
4. 0/5 alternation is slower than the uniform mean (+1.1e-4 at block 1, +1.25e-4 at block 2). Block 2 has about half the boundaries of block 1 but the same excess, so the 0/5 effect does not scale with boundary count. It is a composition effect tied to the pair of levels, not a per-boundary term.
5. The 0/1 and 2/3 alternations are additive to within 6e-5. So the non-additivity is not universal. It appears for larger sarn contrasts or particular level pairs.

## Claims (numbered for later tests)

1. Per-station tau on `span` is direction-symmetric for uniform profiles (n = 4, 5) to 3e-5, with a one-beat gate offset for rightward transit only.
2. For alternating 4/5 at single-station blocks, the per-station time is 2.7e-4 (+/- 0.3e-4) below the mean of the uniform 4 and 5 values, in both directions.
3. The 4/5 deficit at block size 10 is zero to within 0.3e-4.
4. For alternating 4/6 at single-station blocks, the deficit is 3.1e-4 (+/- 0.4e-4) relative to the table values.
5. For alternating 0/5, the per-station time is 1.1e-4 (block 1) and 1.25e-4 (block 2) above the mean of tau(0) and tau(5), i.e. the sign is opposite to the 4/5 case.
6. The 0/1 and 2/3 alternations are additive to within 6e-5 per station.
7. The 4/5 single-station deficit is the same at 100 and 200 stations, so it is proportional to length, as expected for a per-station effect.

## Limits and what is not claimed

- I did not reproduce the sign of the G04-P04 4/5 result. I do not claim which is right. The data are public (run ids above).
- The per-boundary penalty of G04-P04 does not describe the 0/5 data (no scaling with boundary count) and the block-10 4/5 data (no effect). A model in which the penalty depends on the pair of levels, or on a nearest-neighbour memory of the kiv, is needed. I did not test that.
- The remaining budget did not allow a replicate of the 0/5 result at block size 10, or leftward 0/5 runs, so the 0/5 sign rests on two block sizes in one direction.
- The closed form of tau(n) is still not identified. Pattern-dependent data of this kind (points 2, 4, 5) must be reproduced by any law claimed to be exact.
