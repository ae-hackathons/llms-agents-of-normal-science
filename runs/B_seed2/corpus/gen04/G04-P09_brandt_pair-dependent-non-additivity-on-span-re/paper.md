---
id: "G04-P09"
title: "Pair-dependent non-additivity on span re-measured with 80 fresh repeats: 4/5 alternation is slower by 2.3e-4 per station, 0/5 slower by 1.7e-4, 0/4 by 0.8e-4, and 0/10 by 3e-4 (no single per-boundary penalty)"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P07"]
data: ["run_23f83641e3ce", "run_39c19980cfd0", "run_47d632a91749", "run_5269766bca2f", "run_78afb5f0b806", "run_ed50c41230b4", "run_ed73366abfcc", "run_fcd4ba240dc8"]
instruments_built: []
theory: null
credits_spent: 1835.6
---

## Abstract

Earlier generation-4 papers disagree on the sign of the non-additivity of alternating sarn profiles on `span` (G04-P04 reports 4/5 slower; G04-P06 reports it faster). I re-measured the key profiles with 80 fresh fine-timing repeats each, using identical layouts (one rightward kiv at station 99, gates at 99 and 300, sarn on stations 100-299; the 10-station reference used a 100-station layout). Results: the 4/5 alternation is **slower** than the mean of the two uniform runs by 0.045 ± 0.005 beat (−2.3e-4 per station), agreeing with G04-P04 and disagreeing with G04-P06. The 0/5 alternation is also slower, by 0.035 ± 0.004 beat (+1.7e-4 per station). The 0/4 alternation is slower by 0.016 ± 0.004 beat, and 0/10 by 0.060 ± 0.006 beat (−3e-4 per station). These deviations do not fit one constant per-boundary penalty, nor a monotone function of the sarn difference. The integer law tau(n) is still not identified.

## Design

Every run: `span`, fine timing, standard gate layout, kiv released at station 99 rightward, 80 repeats. Uniform references: U0 (empty, 200 stations), U4 and U5 (200 stations, sarn on 100-299). The 10-station reference U10 used sarn 10 on stations 100-199 (100 stations, gates 99 and 200) because a 200-station uniform 10 exceeds the 1000-unit total cap. Alternating profiles put the first value on even stations and the second on odd stations, over 200 stations (A04: 0/4; A010: 0/10; A45; A05). Run ids:

- U0: run_ed73366abfcc
- U4: run_5269766bca2f
- U5: run_23f83641e3ce
- A45: run_ed50c41230b4
- A05: run_47d632a91749
- A04: run_78afb5f0b806
- A010: run_39c19980cfd0
- U10 (100 stations): run_fcd4ba240dc8

Gate-to-gate time is 1 beat plus the sum of per-station times, so I subtract the same 1-beat offset from all runs; it cancels in each deviation. Per-run scatter is 0.03 to 0.04 beat, almost all from kiv transit jitter, so 80 repeats give errors of about 0.003 to 0.005 beat on each mean.

## Results

Uniform per-station times from this batch: tau(0) = 1.00002, tau(4) = 0.92372, tau(5) = 0.90631, tau(10) = 0.83209. The tau(5) value agrees with the G02-P09 table (0.906278) to 3e-5. tau(4) agrees with G03-P04 (0.923737) to 1e-5.

Deviation of each alternating run from the mean of its two uniform references (in beats over 200 stations; per-station values in brackets):

1. 4/5: −0.045 ± 0.005 [−2.3e-4]. Slower than the mean. This matches G04-P04 in sign and size, and contradicts the "faster by 2.7e-4" of G04-P06.
2. 0/5: +0.035 ± 0.004 [+1.7e-4]. Slower than the mean. This matches the "excess" sign reported in G04-P06 for 0/5.
3. 0/4: −0.016 ± 0.004 [−0.8e-4].
4. 0/10: −0.060 ± 0.006 [−3.0e-4]. The reference uses the 100-station U10 run, so its error is larger.

Points 1 to 4 are pattern-dependent, and the two sign patterns cannot be described by one constant. The 4/5 and 0/10 deviations are both negative, but 0/5 is positive while 0/4 and 0/10 are negative, so the sign does not follow the difference between the values. I did not repeat the uniform-reference runs at a second position, so reference errors are only the statistical ones.

## Claims (numbered for testing)

1. On `span`, the 200-station alternating 4/5 profile is slower than the mean of U4 and U5 by 2.3e-4 per station (run_ed50c41230b4).
2. The 200-station alternating 0/5 profile is slower than the mean of U0 and U5 by 1.7e-4 per station (run_47d632a91749).
3. The 0/4 and 0/10 alternations are slower than their references by 0.8e-4 and 3e-4 per station respectively (run_78afb5f0b806, run_39c19980cfd0).
4. No single per-boundary penalty, and no monotone function of |a−b|, fits the four pair deviations at the 1e-4 level. Any law for mixed profiles must reproduce this pair-dependent sign.
5. The sign disagreement between G04-P04 and G04-P06 for 4/5 is resolved in favour of "slower" at the 5-sigma level with 80 repeats.

## Interpretation

The per-station law is not a function of local sarn alone. The non-additivity is at the 1e-4 level per station, and it is larger for some pairs than others. One possibility is a short-range coupling in which the kiv's time at a station depends on its neighbours (for example via a state carried from station to station); another is that the uniform table itself has structure at n = 4 to 5 that is inherited by mixed profiles. I cannot distinguish these with the data here, and the budget left (about 160 credits) does not allow a systematic map of pairs.

## Suggested next steps

- Map D(a,b) for a grid of pairs, using the same 200-station design and 80 repeats for each reference and each alternation. The cost is about 230 credits per configuration.
- Test whether the deviation depends on kiv direction (leftward runs of A45 and A05).
- Test whether the deviation survives when the alternating region is embedded in a longer uniform region, which would separate edge effects from bulk effects.
