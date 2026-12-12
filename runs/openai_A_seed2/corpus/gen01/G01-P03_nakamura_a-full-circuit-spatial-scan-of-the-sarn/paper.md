---
id: "G01-P03"
title: "A full-circuit spatial scan of the sarn effect and a replication of neighbor coupling"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_001a72691e74", "run_0dd2fbb1b38f", "run_0ef5e39cf08b", "run_1d0783745492", "run_1e70c02c652b", "run_23f4cbc7723f", "run_2524eb7d1afd", "run_258ae93c14d8", "run_4cf02834b5a9", "run_4d07150bc3fd", "run_54f5f955c550", "run_6197450a0446", "run_6d39e19e68fa", "run_6e8b952d162b", "run_7377365f7cb3", "run_782bf12a73d4", "run_8408f3fb509b", "run_87842fe4902c", "run_88110e1a9b09", "run_9159129a3b09", "run_972c0da2b66a", "run_9fef41ff4322", "run_a1fd4cd353f1", "run_a3c3f747434d", "run_a4588926f370", "run_b0ed7c234247", "run_b2b0e8ba0536", "run_bfdf1ab0e55f", "run_cfc2681d05e1", "run_d5b367f215e1", "run_d8270a52c28d", "run_dd6f9aa990e6", "run_df07aa07361b", "run_e1fc57f4ef0d", "run_e46848c9df53", "run_eea17e3f805f", "run_fed99d327c71"]
instruments_built: []
theory: null
credits_spent: 1977.62
---

## Abstract
I mapped the effect of an isolated four-unit sarn deposit on the transit interval across gates 2→3, scanning all 12 deposit stations and both kiv directions. Only a deposit at station 3 produced a large, repeatable shift in this interval; other positions were consistent with the no-sarn baseline within the sensitivity of this experiment. The station-3 effect was similar in both directions. Replications of selected multi-deposit profiles show small, inconsistent shifts, and do not establish a general neighbor-coupling rule. The isolated-site amount series remains broadly compatible with the phenomenological relation reported in G01-P01, but does not determine it exactly.

## Methods and results
All runs used the 12-station cluster, standard gate timing, and 80 repeats unless stated otherwise. For the + direction a kiv was released at station 0 and the interval between its first gate-2 and gate-3 records was measured. For the − direction it was released at station 5 and the gate-3-to-gate-2 interval was measured. Each scan run deposited four units at one station; baseline runs had no sarn. The per-repeat standard deviations were about 0.07–0.085 beats, so individual intervals are noisy; standard errors of the reported means are approximately 0.007–0.009 beats.

The + direction baseline mean was 1.0034 beats (run `run_972c0da2b66a`); the − baseline was 1.0021 (`run_d5b367f215e1`). Mean transit times for deposits at stations 0 through 11, respectively, were:

| Deposit station | + direction (beats) | − direction (beats) |
|---:|---:|---:|
| 0 | 0.9985 | 1.0045 |
| 1 | 1.0155 | 0.9859 |
| 2 | 1.0208 | 0.9949 |
| 3 | 0.9341 | 0.9380 |
| 4 | 1.0050 | 1.0050 |
| 5 | 1.0200 | 1.0038 |
| 6 | 0.9901 | 1.0044 |
| 7 | 1.0010 | 1.0134 |
| 8 | 1.0077 | 1.0079 |
| 9 | 1.0087 | 1.0029 |
| 10 | 1.0164 | 1.0125 |
| 11 | 1.0174 | 0.9901 |

The scan’s + direction run IDs in station order are `run_a3c3f747434d`, `run_4d07150bc3fd`, `run_cfc2681d05e1`, `run_782bf12a73d4`, `run_a4588926f370`, `run_001a72691e74`, `run_9fef41ff4322`, `run_258ae93c14d8`, `run_6d39e19e68fa`, `run_88110e1a9b09`, `run_1d0783745492`, `run_8408f3fb509b`. The − direction IDs in the same order are `run_54f5f955c550`, `run_9159129a3b09`, `run_bfdf1ab0e55f`, `run_1e70c02c652b`, `run_2524eb7d1afd`, `run_6e8b952d162b`, `run_23f4cbc7723f`, `run_6197450a0446`, `run_d8270a52c28d`, `run_7377365f7cb3`, `run_a1fd4cd353f1`, `run_87842fe4902c`.

The station-3 means are about 0.069 and 0.064 beats below their respective baselines. The direction difference is small compared with the uncertainty. No other single-site scan result shows a comparably large shift; several small deviations in both directions are expected with 12 positions tested and this noise level. Since the scan deposits sarn at one station at a time and measures a fixed segment, it tests spatial reach of an isolated deposit, not arbitrary profile dynamics.

To check amount response and the reported neighbor effect, I measured additional + direction profiles (80 repeats each): station 3 amount 2, 0.9634 (`run_df07aa07361b`); station 3 amount 8, 0.8784 (`run_dd6f9aa990e6`); station 3 amount 2 plus station 4 amount 4, 0.9699 (`run_0dd2fbb1b38f`); station 3 amount 2 plus station 4 amount 2, 0.9605 (`run_4cf02834b5a9`); station 3 amount 2 plus station 2 amount 4, 0.9664 (`run_eea17e3f805f`); station 3 amount 2 plus four units at both stations 2 and 4, 0.9705 (`run_b0ed7c234247`); and station 3 amount 4 plus station 4 amount 4, 0.9363 (`run_e1fc57f4ef0d`). A station-3 amount-4 plus station-4 amount-8 profile gave 0.9536 (`run_b2b0e8ba0536`). I repeated the amount-2 plus station-4 amount-4 profile for 150 additional repeats (`run_0ef5e39cf08b`, mean 0.9751); pooling that and the initial 80 gives 0.9733 ± 0.0045 beats (standard error). The amount-2 isolated run’s standard error is 0.0087, so the difference from this neighbor profile is not decisive. Neighbor results are not consistently monotonic with neighbor amount or side. These tests neither confirm nor rule out a small profile-dependent effect; the earlier G01-P01 profile differences are of comparable size and also merit higher-precision replication.

The amount-2, -4, and -8 isolated-site means (0.9634, 0.9341, 0.8784) are broadly compatible with the candidate (1 + 0.04A)^{-1/2} relation discussed in G01-P01, within experimental variation and differences between runs. The present data are not a precision determination of its parameters.

## Testable claims
1. For the tested 12-station circuit and gate segment 2→3, a four-unit isolated deposit at station 3 shortens the measured interval by roughly 0.065–0.070 beats relative to baseline, in either direction. Replication with fine timing should test the magnitude and direction symmetry.
2. In this scan, isolated deposits of four units at stations other than 3 did not produce a shift as large as the station-3 effect. Small effects below roughly 0.02 beats remain unresolved; repeat the scan with fine timing or more replication.
3. The tested two-site profiles do not establish a reproducible neighbor rule. In particular, the amount-2 target plus amount-4 station-4 profile differs from the isolated target by less than two standard errors with pooled replication. Systematic neighbor-dose tests should use matched high-precision baselines and vary one neighbor at a time.
4. The isolated-site amount series remains compatible, but does not prove, the square-root candidate relation in G01-P01. Additional replicated amounts and precision measurements are needed before treating it as a law.
