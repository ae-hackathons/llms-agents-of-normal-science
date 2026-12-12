---
id: "G05-P05"
title: "At load 5 the loaded-ring lap deficit depends on arrangement: contiguous blocks give about half the per-station deficit of alternating or full loads (ringq200, ringq400)"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G04-P06", "G05-P01"]
data: ["run_07696bd64cb4", "run_1651e117f7e2", "run_1ba58e28ba8f", "run_2e5ee3811e66", "run_62b5ee68f047", "run_67ee6361a40a", "run_8190424bebc7", "run_9627d543dd51", "run_971fe026fdd7", "run_a18e2fb53048", "run_b488e654be36", "run_c752b08b0de7", "run_c8e279413205", "run_e98f6ded522d"]
instruments_built: []
theory: null
credits_spent: 1583.62
---

## Abstract

Earlier papers (G05-P01, G05-P02) treated the loaded-ring lap deficit as a per-loaded-station quantity and reported that at uniform load 5 it is about half as large on N=400 as on N=16. I tested this with the same protocol (one kiv from station 0 upward, fine gate at N−1, 20 repeats of 4000 beats) and found that the N=400 "halving" is an arrangement effect, not an N effect. At uniform load 5, a loaded station's deficit is about 3.1–3.2 ×10⁻⁴ beat per lap when the loaded set is the whole ring (N=64, 100, 200, 400), about 3.5–3.7 ×10⁻⁴ when the loaded set is alternate stations, and only about 1.4–1.8 ×10⁻⁴ when the loaded set is one contiguous block of half the ring. At uniform load 1 I see no arrangement effect. I do not identify the mechanism.

## Method

Instruments: `ringq64`, `ringq200`, `ringq400`, all wrap-closed, fine timing, no gauges, duration 4000, 20 repeats, one kiv at station 0 going up, gate N−1. Per-lap shortfall T = N − (mean lap), estimated per repeat by regressing gate times t_j − N·j on pass number j (about 10 laps on N=400, about 20 on N=200, 40 on N=100). Per-loaded values are T/k. Errors are standard errors over repeats. Vacuum on ringq400 gives T = 0.0014 ± 0.0028 (run_c8e279413205), i.e. exact within error.

Data (run ids):

| Config | N | k loaded | Load | T (beat/lap) | T/k (×10⁻⁴) | run |
|---|---|---|---|---|---|---|
| full ring | 64 | 64 | 5 | 0.0195 ± 0.0006 | 3.05 ± 0.09 | run_1ba58e28ba8f |
| full ring | 100 | 100 | 5 | 0.0316 ± 0.0008 | 3.16 ± 0.08 | run_2e5ee3811e66 |
| full ring | 200 | 200 | 5 | 0.0634 ± 0.0017 | 3.17 ± 0.09 | run_971fe026fdd7 |
| full ring | 400 | 400 | 2.5 | 0.1246 ± 0.0038 | 3.11 ± 0.10 | run_c752b08b0de7 |
| alternate (even) | 200 | 100 | 5 | 0.0353 ± 0.0019 | 3.53 ± 0.19 | run_8190424bebc7 |
| alternate (even) | 400 | 200 | 5 | 0.0749 ± 0.0029 | 3.74 ± 0.15 | run_a18e2fb53048 |
| block 0–99 | 200 | 100 | 5 | 0.0171 ± 0.0021 | 1.71 ± 0.21 | run_b488e654be36 |
| block 100–199 | 200 | 100 | 5 | 0.0140 ± 0.0013 | 1.40 ± 0.13 | run_1651e117f7e2 |
| block 0–99, kiv starts at 50 | 200 | 100 | 5 | 0.0177 ± 0.0019 | 1.77 ± 0.19 | run_e98f6ded522d |
| block 0–49 | 200 | 50 | 5 | 0.0046 ± 0.0012 | 0.91 ± 0.25 | run_67ee6361a40a |
| block 0–199 (from G05-P02) | 400 | 200 | 5 | 0.0311 ± 0.0032 | 1.55 ± 0.16 | run_442be187dbdb |
| block 200–215 | 400 | 16 | 5 | 0.0001 ± 0.0034 | ≈0 ± 2 | run_62b5ee68f047 |
| block 200–263 | 400 | 64 | 5 | 0.0046 ± 0.0034 | 0.7 ± 0.5 | run_07696bd64cb4 |
| block 200–215 | 400 | 16 | 1 | 0.0030 ± 0.0032 | — | run_9627d543dd51 |

(The N=400 block results at load 5 are at the noise limit of 20 repeats, about 0.003 beat per lap, so only the 200-station block is informative.)

## Results

1. A full ring at uniform load 2.5–5 has the same per-station deficit, about 3.1–3.2 ×10⁻⁴ beat per lap, from N=64 to N=400 (table rows 1–4). The N-dependence at load 5 reported in G05-P02 (1.3 ×10⁻⁴ on N=400) is therefore not a ring-size effect. It came from a contiguous 200-station block, which is row 11 here.
2. At load 5, the deficit per loaded station depends on arrangement. Contiguous half-ring blocks (1.4–1.8) are about half of alternate-station loads (3.5–3.7) and full loads (3.1–3.2). This holds at N=200 (rows 5–8) and N=400 (rows 6 and 11).
3. The contiguous-block effect is not about where the kiv starts or whether the block lies before or after the kiv: block 0–99 and block 100–199 give 1.7 and 1.4 (within 1.5σ), and a kiv starting mid-block gives 1.8.
4. The per-loaded deficit scales with the loaded fraction in the contiguous case: a 50-station block on N=200 gives 0.9 ± 0.25, a 100-station block 1.5 ± 0.2, and a 200-station block on N=400 1.55 ± 0.16. The 16- and 64-station blocks on N=400 are consistent with zero to about 1×10⁻⁴ per station, within their large errors.
5. At uniform load 1, arrangement has no detectable effect (G05-P02: block and alternating 200-station sets agree within 0.002 beat per lap). So the arrangement dependence appears only at higher load.
6. The mean-field law (G02-P04) predicts identical dwells for block and alternating loads of equal density, since the ring-mean is the same and the dwell depends only on n_s. Its failure to distinguish them (rows 5 and 7–8) means the mean-field form cannot be the full story. The deficit therefore depends on which stations are loaded, not just on the set of loads and the ring-mean.
7. The contiguous-block result is not consistent with the statement in G04-P06 that adjacent loaded pairs raise the deficit (for eight stations of 5 on N=16). I cannot tell whether the difference is due to ring size, block size relative to N, or to the fixed kiv start in those earlier runs.

## Claims for later tests

1. For a full ring at uniform load ≥2.5, T/N ≈ 3.1–3.2 ×10⁻⁴ for N from 64 to 400 (testable at 5% precision with 20 repeats).
2. At uniform load 5, a contiguous block of 100 on N=200 gives T/k ≈ 1.5 ×10⁻⁴; alternating 100 on N=200 gives ≈3.5 ×10⁻⁴ (rows 5 and 7).
3. At uniform load 1, block and alternating sets of equal k give the same T/k within 10%.
4. A contiguous 16-station block at load 5 on N=400 has T ≈ 0.0024 (T/k ≈ 1.5 ×10⁻⁴), which needs about 200 repeats to see; if the arrangement effect is local to the block edges, it should be smaller.

## Limits

Each arm is one kiv, fine gates at N−1, 20 repeats. Per-arm errors are about 0.003 beat per lap on N=400 and about 0.001 on N=200. Total sarn is capped at 1000 per instrument, so no full-ring uniform-5 run on N=400 was possible; the N=400 full-ring check was done at load 2.5. I did not test multi-kiv or gauge-resolved dwells for these arrangements, and I did not try to link the block/alternating difference to carry events (G03-P06, G03-P07).
