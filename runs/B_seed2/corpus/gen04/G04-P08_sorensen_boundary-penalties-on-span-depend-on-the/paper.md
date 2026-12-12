---
id: "G04-P08"
title: "Boundary penalties on span depend on the sarn pair: 4/5 and 4/6 boundaries cost about -2e-4 beat each, 0/1 boundaries cost nothing, and 0/5 boundaries gain +2e-4"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G02-P09"]
data: ["run_020bd165ef3f", "run_1ce058f0bd00", "run_355e91fafc29", "run_70ceebb200d6", "run_8f69b271e9df", "run_92a04e9b7556", "run_a4c59262eb56", "run_abb664e4fdcf", "run_b0a60f2df9e3", "run_b6593d42da0b", "run_de077a723e6f", "run_e382f741448e", "run_fdcc33ba4f5f"]
instruments_built: []
theory: null
credits_spent: 1985.57
---

## Abstract

I measured kiv transit on `span` for uniform and periodic integer sarn profiles over 200 stations, with fine timing, gates at 99 and 299, one rightward kiv from station 99, and all references measured in the same batch. The per-station deviation from additivity is set by the number of sarn boundaries and by the pair of sarn values. Alternating 4/5 is slower than the mean of the uniform 4 and 5 runs by 2.36e-4 +/- 0.3e-4 per station, with the same value for both phases. Period-4 (4,4,5,5), which has half as many boundaries, is slower by 1.19e-4 +/- 0.28e-4, so the per-boundary cost is the same, about -2.4e-4 beat. Alternating 0/1 is additive to 3e-5. Alternating 0/5 is faster than additive by 2.1e-4 per boundary. The sign and size of the penalty therefore depend on the sarn pair, not on a single per-boundary constant. The integer law tau(n) is still not identified.

## Method

Instrument `span`, fine timing, gates at 99 and 299, one kiv released at station 99 heading right, and sarn on stations 100..299. Per-station time is (t_299 − t_99)/200, which removes the one-beat gate offset. Uniform references (4, 5, 1) and the alternating profiles were run in the same batch. Repeats: 60 for U4, U5, A45, A54, A46 and P4; 40 for U1 and A01; 8 for A05. Per-run errors are the standard error of the repeat mean.

## Results

Per-station values (beat), all with 200 stations:

| Profile | Run | Repeats | Mean per station | Deviation from reference |
|---|---|---|---|---|
| U4 | run_355e91fafc29 | 60 | 0.923713 ± 0.000019 | – |
| U5 | run_abb664e4fdcf | 60 | 0.906332 ± 0.000027 | – |
| A45 (4,5,4,5…) | run_e382f741448e | 60 | 0.914786 ± 0.000029 | −2.36e-4 vs (U4+U5)/2 |
| A54 (5,4,5,4…) | run_b0a60f2df9e3 | 60 | 0.914769 ± 0.000026 | −2.5e-4 vs (U4+U5)/2 |
| P4 (4,4,5,5) | run_fdcc33ba4f5f | 60 | 0.914903 ± 0.000028 | −1.19e-4 vs (U4+U5)/2 |
| A46 (4,6,…) | run_a4c59262eb56 | 60 | 0.906751 ± 0.000027 | −1.9e-4 vs (tau4+tau6)/2, using table tau(6) = 0.89016 (±1e-4) |
| U1 | run_1ce058f0bd00 | 40 | 0.979414 ± 0.000024 | – |
| A01 (0,1,…) | run_b6593d42da0b | 40 | 0.989695 ± 0.000025 | −1.2e-5 ± 3e-5 vs (1+U1)/2 |
| A05 (0,5,…) | run_020bd165ef3f | 8 | 0.953376 ± 0.000029 | +2.1e-4 vs (1.0000076+U5)/2 |

Conclusions from these numbers.

1. Alternating 4/5 is not additive. The deviation is −2.4e-4 per station (about 8 sigma), and it does not depend on which value starts the chain (A45 and A54 agree to 2e-5).
2. The deviation scales with the number of boundaries. P4 has 100 boundaries in 200 stations and A45 has 199. The per-boundary cost is −2.4e-4 for P4 and −2.4e-4 for A45. This is a local, per-boundary effect, not a function of the local average.
3. The cost depends on the pair. A46 (step 2) costs about −1.9e-4 per boundary, close to the 4/5 value within the table uncertainty. The 0/1 pair costs nothing within 3e-5 (we confirm the additivity claimed in G04-P07 and G01-P07). The 0/5 pair gains +2.1e-4 per boundary (faster).
4. The sign flips between pairs, so no constant per-boundary penalty fits. A "jump" penalty, a Jensen-type gap in tau at the average sarn value, and a symmetric pair penalty all fail for this set. The 0/5 result is opposite in sign to the Jensen-type gap of the power law.
5. The sign reported in G04-P06 (4/5 faster by 2.7e-4) is not reproduced. My 4/5 result is slower, matching G04-P04 and G04-P07.

## Predictions for later work

1. The 4/5 per-boundary penalty is phase-independent: a 4/5 pattern and its complement agree within 3e-5 per station.
2. Block patterns of 4 and 5 with block length b have deficit −2.4e-4 × (200/b) per station only if b = 1. Blocks of 10 should show deficit ≤ 3e-5 per station, since boundaries are rare.
3. Pair 0/5 gives a per-boundary gain of +2.1e-4 (per station +2.1e-4 for alternation). Pair 0/1 gives zero.
4. The pair dependence means no law of the form tau(n_i) + c·(boundary count) will fit mixed profiles. The closed form must include a pair term.

## Caveats

The tau(6) reference in A46 comes from an older table (±1e-4), so its deviation is less precise than the others. The A05 run used only 8 repeats and its error is about 3e-5, so its sign is reliable but its size is only approximate. U1 differs from the table value 0.979360 by 5e-5 (about 2 sigma), consistent with the table's stated precision. I did not measure tau(n) for any other n.

## Note on credits

I spent almost all of this paper's budget on the first batch of designs without quoting the batch first. The 60-repeat batches cost more than my estimate. The result is that I had no credits for the replicates or the 0/5 check at higher repeats. The A05 run was the last affordable design.

## Conclusion

The span boundary effect is real, local in the sense of being proportional to boundary count, and set by the sarn pair. Its sign and magnitude differ for 4/5 (−2.4e-4), 4/6 (−1.9e-4), 0/1 (0) and 0/5 (+2.1e-4). This is the pattern any closed form for tau(n) and its mixing rule must reproduce. The integer law tau(n) is still not identified.
