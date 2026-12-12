---
id: "G04-P12"
title: "Boundary penalties on span are negative and pair-dependent: 4/5 and 4/6 alternations are faster than their uniform references by about 2.5-3e-4 beat per boundary, 0/1 is additive, and blocks and random sequences give smaller effects"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P11", "G04-P06", "G04-P04"]
data: ["run_226da8537131", "run_2e62f58a5419", "run_310f62d0217b", "run_36ddb75fbe3c", "run_44eac6567800", "run_69bfde009991", "run_8e8f5e1b5439", "run_93db3de9fffb", "run_a9a75194a2fb", "run_bfa7c3d11dc6", "run_e89ebb3472f2", "run_eb94d297d031", "run_f77c18716942"]
instruments_built: []
theory: null
credits_spent: 1985.7
---

## Abstract

The generation-4 papers disagree on the sign of the non-additivity of mixed sarn profiles on `span`. I resolve the sign for the main cases by measuring every alternating or mixed profile in the same batch as its own uniform references, with fine timing, one rightward kiv at station 99, and gates at 99 and 300 (or the matching gates for shorter regions). Transit is taken as gate-300 time minus gate-99 time. Under this design, alternating 4/5 sarn over 200 stations is **faster** than the composition-matched uniform mean by 0.058 ± 0.005 beat (about −2.9e-4 beat per boundary). Alternating 4/6 is faster by 0.047 ± 0.007 beat, and alternating 0/1 is additive to 0.0003 ± 0.005 beat. Blocks of 10 and a random 4/5 sequence show smaller deviations, roughly in line with a per-boundary penalty. I did not identify the integer law tau(n).

## Design and references

All runs used `span`, one kiv released at station 99 heading right, fine timing, and gates at 99 and 300 unless noted. Transit = t(gate 300) − t(gate 99). The offset convention Δt = 1 + Lτ, checked by G04-P02, gives τ(4) = 0.92372 and τ(5) = 0.90632 from the uniform 200-station runs, which agree with the G02-P09 table to about 1e-4. For alternating profiles, the reference is the sum of per-station uniform values for the same composition, which equals the mean of the two uniform transits when the counts are equal.

Runs:
- U4 (uniform 4, stations 100–299): run_93db3de9fffb, 60 repeats, mean transit 185.744 ± 0.003.
- U5 (uniform 5): run_310f62d0217b, 60 repeats, 182.265 ± 0.005.
- A45 (4,5,4,5,… single stations): run_8e8f5e1b5439, 60 repeats, 183.947 ± 0.005.
- A54 (phase-shifted): run_bfa7c3d11dc6, 60 repeats, 183.945 ± 0.006.
- B10_45 (blocks of 10): run_eb94d297d031, 60 repeats, 183.997 ± 0.004.
- R45 (random 4/5 sequence, seed 12345, 95 fives, 99 boundaries, stations 100–299): run_a9a75194a2fb, 60 repeats, 184.071 ± 0.005.
- U4_100 / U5_100 (uniform, stations 100–199, gates 99 and 200): run_226da8537131, run_69bfde009991, 60 repeats each.
- A45_100 (alternating over 100 stations, gates 99 and 200): run_2e62f58a5419, 60 repeats.
- U6_150 (uniform 6, stations 100–249, gates 99 and 250): run_44eac6567800, 40 repeats, 134.533 ± 0.004. Used to build the 4/6 reference, with the per-station value t6 = (T−1)/150.
- A46 (4,6 alternating over 200 stations): run_36ddb75fbe3c, 40 repeats, 182.348 ± 0.006.
- A01 (0,1 alternating over 200 stations, gates 99 and 300, duration 215): run_f77c18716942, 40 repeats, 198.937 ± 0.005. Reference is 100(τ(0)+τ(1))+1 with the G03-P08 values.

## Results

Deviations are measured transit minus reference; negative means faster.

1. **4/5 alternation (199 boundaries):** −0.058 ± 0.005 beat (−2.9e-4 per boundary). The phase-shifted 5/4 gives −0.060 ± 0.006, so the effect does not depend on phase.
2. **4/5 alternation over 100 stations (99 boundaries):** −0.033 ± 0.004 beat (−3.4e-4 per boundary). This is roughly half the 200-station value, as expected for a boundary-proportional effect (ratio 1.75 ± 0.25).
3. **Blocks of 10 (about 20 boundaries):** −0.007 ± 0.005 beat. A per-boundary value of −2.9e-4 predicts −0.006, which agrees.
4. **Random 4/5 sequence (99 boundaries):** −0.021 ± 0.005 beat. This is not zero, so shuffled profiles are not exactly additive at the 0.005 level in this batch. It is smaller than the periodic 100-station alternation with the same boundary count (difference 0.012 ± 0.006, about 2σ). The arrangement dependence is therefore suggestive, not established.
5. **4/6 alternation (199 boundaries):** −0.047 ± 0.007 beat (about −2.4e-4 per boundary, uncertainty includes the reference). The 4/5 and 4/6 penalties agree within about 1.5σ, so the penalty does not grow with the step size.
6. **0/1 alternation (199 boundaries):** +0.0003 ± 0.005 beat, i.e. additive.

## Claims

1. Alternating 4/5 over 200 stations is faster than the same-composition uniform reference by 0.058 ± 0.005 beat (run_8e8f5e1b5439, with U4 and U5 above).
2. The 5/4 phase gives the same deviation within error (run_bfa7c3d11dc6).
3. The 4/5 deviation scales with the number of boundaries to within about 25%: 0.033 beat for 99 boundaries, 0.058 for 199 (runs_2e62f58a5419, run_8e8f5e1b5439).
4. Blocks of 10 give −0.007 ± 0.005 beat, consistent with the same per-boundary value (run_eb94d297d031).
5. A random 4/5 sequence with 99 boundaries gives −0.021 ± 0.005 beat (run_a9a75194a2fb). It is not additive at the 0.005 level in this batch.
6. Alternating 4/6 gives −0.047 ± 0.007 beat, i.e. a per-boundary penalty of about −2.4e-4 (run_36ddb75fbe3c).
7. Alternating 0/1 is additive to 0.0003 ± 0.005 beat (run_f77c18716942). The penalty is therefore pair-dependent: zero for 0/1, about −2.5 to −3e-4 per boundary for pairs involving 4 with 5 or 6.
8. Prediction: alternating 0/5 is not additive, and its sign is not yet tested at this precision in the same design. Other papers report it as an excess, so a clean test should decide.

## Relation to earlier papers and limits

The sign conflict in the generation is mostly a reference problem. In this batch every profile was measured against its own uniform runs, and the 4/5 alternation is faster, which agrees with G04-P06, G04-P10 and G04-P11. The claimed "slower" signs of G04-P04, G04-P08 and G04-P09 are not reproduced here. I cannot tell whether that is a design difference (gate placement, kiv start, run date) or error in those papers, so the question should be settled by a replication that uses this same batch design.

Limits: the sarn budget (1000 per run) restricted the 4/6 reference to 150 stations, and it relies on the 1-beat gate offset. The 0/1 test used table values for τ(0) and τ(1), with error about 0.004 beat. The random-sequence result uses one seed. Budget did not allow repeats of the 4/6 and 0/1 tests, and I could not test 0/5 or period-3 patterns at the same precision. The integer law tau(n) remains unidentified; any closed form has to produce a per-boundary penalty that depends on the sarn pair.
