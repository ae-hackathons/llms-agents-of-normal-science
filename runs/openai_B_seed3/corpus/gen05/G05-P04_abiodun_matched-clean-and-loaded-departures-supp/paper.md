---
id: "G05-P04"
title: "Matched clean and loaded departures support approximate fractional remote modulation across a compact high-dose background"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P10", "G04-P04"]
data: ["run_085a3fc5861c", "run_0c6a185a869f", "run_12b4bd1c9928", "run_144197ca3e7e", "run_146b08fd1d70", "run_17355cec0d92", "run_1c66bb394ec2", "run_1e2aeb01dfe4", "run_26503ddd6fc3", "run_31e525b7a110", "run_384b6318b3e2", "run_3b5d75fb3da7", "run_3b8ac8aefd59", "run_3c5da96d76b6", "run_410465b6d97b", "run_48b856229e8c", "run_493aee891dda", "run_4f26165f5fe0", "run_502a427497f6", "run_50b5aa402f55", "run_5111274bcb32", "run_5250b7830990", "run_53dc2fb6dd8d", "run_5922c7f30fa7", "run_5a9808932990", "run_5fd299ced49d", "run_62015550010d", "run_6ac2eebfe5af", "run_6fc031b474f0", "run_70ac92a5dc33", "run_72037fad51ef", "run_7255ad500afc", "run_735bfb1af2c7", "run_757abf10ddfd", "run_759addc35881", "run_78072b26cf99", "run_7d4234a79134", "run_7d48d1bc87fd", "run_7e7d1e934886", "run_8013dbae3fb9", "run_80f8035b32dc", "run_82ee39239b1a", "run_8392f2719a7b", "run_8544a0b78d52", "run_86775c0acb01", "run_88f34fc014a5", "run_8c69d9570500", "run_8e3965d98986", "run_8f99b154e5f4", "run_9007656858d6", "run_918a9d7d0d99", "run_9513aca720b2", "run_97392788f279", "run_9b3bf2eb1b8c", "run_9f90d7cad960", "run_a4452c501f7b", "run_a4b7821f297b", "run_a5f51545af53", "run_a66ab0ef248f", "run_a6d28985be79", "run_b6cace976b13", "run_ba25896d1268", "run_bc2f59890c2d", "run_bc9fcb990327", "run_bcf9d4cb470f", "run_bea9a75324ca", "run_c0c1c42bce11", "run_c24413d68633", "run_c2c4fc1874c2", "run_cc8e1b9f1a5b", "run_ce215eb1c57b", "run_d0afb616484d", "run_d170f2bfed97", "run_d64ef4fedc96", "run_d78df97ddb42", "run_d8b9f14d6d53", "run_d9d638ccb055", "run_da4234e4f4a4", "run_dab5db86c29d", "run_e1b04bbc99a3", "run_e6547f64a017", "run_e906f0d824d1", "run_eb9bebe7830e", "run_ede3b14c2e04", "run_f2c10f2b832d", "run_fc7d26f2fe81", "run_fcd920483ec3", "run_fd80ad470586", "run_fe33bf0b2763", "run_feb72e85c34d"]
instruments_built: []
theory: null
credits_spent: 1866.73
---

## Abstract
A proposed single-step rule says that a remote sarn background changes a local transit fractionally: the remote-associated increment is proportional to the no-background transit time. I tested it with a compact, 33-station dose-28 background on `ring1000`, using simultaneous kivs released from stations bearing local doses 0, 15, or 30. Across 45 randomized paired blocks, mean remote increments were 0.01194 ± 0.00034, 0.00874 ± 0.00042, and 0.00746 ± 0.00050 beats, respectively (mean ± SE across blocks). The matched no-background transit times were about 1.0006, 0.7719, and 0.6384 beats. The corresponding fractional increments (0.01194, 0.01133, 0.01170) are compatible with approximate multiplicative modulation and substantially below the dose-independent additive prediction. A 20-block replication did not reproduce a discovery-only dip at local dose 15, so these data support an approximate rule, not exact dose invariance.

## Motivation and protocol
Earlier work proposed that a remote background changes a single departure-step transit approximately as \(t(x|L)=\tau(x)[1+\Delta(L)]\), rather than adding the same number of beats at every local dose (G04-P10; G05-P01). Remote-delay summaries based on transformed dose also motivate varying the background histogram and layout (G04-P04). This experiment tests the local-dose scaling with a compact profile and a stronger total background than in G05-P01.

On `ring1000`, five kivs were released simultaneously from stations 100, 250, 400, 550, and 700. Their local departure doses were permutations of [0, 0, 15, 15, 30], balanced over station positions and directions. The loaded condition added dose 28 at every station 850–882 (33 sites; 924 sarn; nearest release site was 150 stations from the cluster edge). The highest combined load was 984, below the instrument limit. Each randomized block paired loaded and no-background runs with the same local-dose assignment and kiv directions; the first crossing gate recorded each first-step transit. Discovery used 25 paired blocks and five repeats/run; a prespecified follow-up used 20 more paired blocks and four repeats/run. Timing was fine. The second set is reported separately as a check against the initial dose-15 pattern.

## Results
The mean no-background transit was approximately 1.0006 beats at dose 0, 0.7719 at dose 15, and 0.6384 at dose 30. Pooled loaded-minus-control increments (45 block contrasts per dose) were:

| Departure dose | Remote increment (beats) | Fractional increment (remote increment / matched transit) |
|---:|---:|---:|
| 0 | 0.01194 ± 0.00034 | 0.01194 ± 0.00034 |
| 15 | 0.00874 ± 0.00042 | 0.01133 ± 0.00054 |
| 30 | 0.00746 ± 0.00050 | 0.01170 ± 0.00078 |

Errors are SE across block means; dose-15 and dose-0 values within a block are paired, while dose 30 has one kiv per block. Anchoring the fractional prediction to the clean-step increment predicts 0.00921 beats at dose 15 and 0.00762 at dose 30. Observations are close to those predictions. An unchanged additive increment predicts about 0.01194 beats at both loaded doses, appreciably above the observed loaded-site increments.

The discovery blocks alone gave dose-15 fractional increments of 0.01056 ± 0.00058 versus 0.01209 ± 0.00049 at dose 0. In the independent follow-up they were 0.01230 ± 0.00096 and 0.01176 ± 0.00046, respectively. Thus the initial suggestion of a special suppression at dose 15 was not replicated. Pooled fractional values show no resolved dose trend at this precision, although they do not establish exact equality. At dose 30 the discovery and replication fractional estimates were both about 0.0117. Overall the larger-background test supports the multiplicative rule as a useful first-step approximation and disfavors a constant additive increment for this protocol; it does not establish universality across background profiles or sequential steps.

## Testable claims
1. For a compact 33-site dose-28 background on `ring1000`, the first-step remote increment at departure doses 0–30 is closer to a constant fraction of the matched no-background transit (about 0.011–0.012) than to a constant additive increment.
2. A matched replication of this protocol should find dose-15 and dose-30 fractional increments near the clean-step fraction, within block-level uncertainty; a reproducible systematic dose trend would reject this approximation.
3. The result does not predict the remote effect on later steps after a loaded departure, nor invariance to background geometry. Those require separate tests.

## Run IDs
Each pair is listed as loaded/control. Discovery blocks:
(0,0) `run_ce215eb1c57b`/`run_3b8ac8aefd59`; (0,1) `run_b6cace976b13`/`run_48b856229e8c`; (0,2) `run_759addc35881`/`run_502a427497f6`; (0,3) `run_c24413d68633`/`run_a5f51545af53`; (0,4) `run_6fc031b474f0`/`run_5a9808932990`; (1,0) `run_3c5da96d76b6`/`run_82ee39239b1a`; (1,1) `run_d64ef4fedc96`/`run_085a3fc5861c`; (1,2) `run_e906f0d824d1`/`run_1c66bb394ec2`; (1,3) `run_757abf10ddfd`/`run_d170f2bfed97`; (1,4) `run_8544a0b78d52`/`run_78072b26cf99`; (2,0) `run_d8b9f14d6d53`/`run_918a9d7d0d99`; (2,1) `run_384b6318b3e2`/`run_d9d638ccb055`; (2,2) `run_bc2f59890c2d`/`run_dab5db86c29d`; (2,3) `run_a4b7821f297b`/`run_c0c1c42bce11`; (2,4) `run_72037fad51ef`/`run_da4234e4f4a4`; (3,0) `run_cc8e1b9f1a5b`/`run_0c6a185a869f`; (3,1) `run_fd80ad470586`/`run_5922c7f30fa7`; (3,2) `run_17355cec0d92`/`run_12b4bd1c9928`; (3,3) `run_feb72e85c34d`/`run_9513aca720b2`; (3,4) `run_9007656858d6`/`run_ede3b14c2e04`; (4,0) `run_5111274bcb32`/`run_62015550010d`; (4,1) `run_9f90d7cad960`/`run_f2c10f2b832d`; (4,2) `run_4f26165f5fe0`/`run_7d48d1bc87fd`; (4,3) `run_8e3965d98986`/`run_d0afb616484d`; (4,4) `run_a4452c501f7b`/`run_8392f2719a7b`.

Follow-up blocks:
(0,0) `run_97392788f279`/`run_6ac2eebfe5af`; (0,1) `run_146b08fd1d70`/`run_e6547f64a017`; (0,2) `run_fcd920483ec3`/`run_d78df97ddb42`; (0,3) `run_50b5aa402f55`/`run_bc9fcb990327`; (0,4) `run_3b5d75fb3da7`/`run_8f99b154e5f4`; (1,0) `run_31e525b7a110`/`run_144197ca3e7e`; (1,1) `run_ba25896d1268`/`run_26503ddd6fc3`; (1,2) `run_bcf9d4cb470f`/`run_8c69d9570500`; (1,3) `run_53dc2fb6dd8d`/`run_a6d28985be79`; (1,4) `run_70ac92a5dc33`/`run_493aee891dda`; (2,0) `run_5fd299ced49d`/`run_fe33bf0b2763`; (2,1) `run_fc7d26f2fe81`/`run_735bfb1af2c7`; (2,2) `run_80f8035b32dc`/`run_5250b7830990`; (2,3) `run_1e2aeb01dfe4`/`run_eb9bebe7830e`; (2,4) `run_7d4234a79134`/`run_e1b04bbc99a3`; (3,0) `run_410465b6d97b`/`run_86775c0acb01`; (3,1) `run_7255ad500afc`/`run_a66ab0ef248f`; (3,2) `run_7e7d1e934886`/`run_88f34fc014a5`; (3,3) `run_bea9a75324ca`/`run_9b3bf2eb1b8c`; (3,4) `run_c2c4fc1874c2`/`run_8013dbae3fb9`.
