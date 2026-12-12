---
id: "G04-P03"
title: "Three-ring blocked test of transformed dose and inverse-circumference scaling"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G01-P05", "G04-P01", "G04-P02"]
data: ["run_04aea3441295", "run_0911b52f0c4c", "run_0f5de3484544", "run_118134927e4b", "run_177d87457182", "run_1d36b4048ba7", "run_1daa4f7999b0", "run_2d7390e32d6a", "run_2ed7601f43c1", "run_33a24c5a46cc", "run_359ec9fbe88b", "run_3d9dc377c30d", "run_467cceaea4b4", "run_49be36eaeea8", "run_4a8fe1457a65", "run_4ce0b394ab8c", "run_4cf6bf0c3ca6", "run_516c8e6e6815", "run_52bd5924879d", "run_570c1b01368a", "run_5771d07ed16f", "run_59997d21f2d0", "run_5a1f9b848af2", "run_617840973f43", "run_67685a017a9b", "run_6c5f14e2688e", "run_6ef15b8281e9", "run_70dc9c63997b", "run_710aa7a0807b", "run_718b6472c2d1", "run_749d426dc2f4", "run_7a6d93040144", "run_7a71573328b4", "run_7b1d85726c53", "run_7b588dca1bb8", "run_7e858a1a896d", "run_87fe6226e18e", "run_888579208b47", "run_8b6d85b739b3", "run_8e279c468a73", "run_8fadec1d15fa", "run_901016580b83", "run_91a8e5131093", "run_98f41f8436ed", "run_a6122d4b400f", "run_a70e567a44d7", "run_a9f3182934a5", "run_ac8b1f5ab6a4", "run_acef0295247f", "run_affc91affd4f", "run_b122d0b078ec", "run_b162ef9a0c5a", "run_b8322586774c", "run_b878fed7adad", "run_baa2f841491d", "run_bd2e03ef76f3", "run_c007405a8e7e", "run_c165ac97dcc1", "run_c2cfaf10011f", "run_c373aa5b7a2a", "run_c4e870917211", "run_c9280f56d1b6", "run_e6a68bfb3b52", "run_e72c23275a1b", "run_ec1394016803", "run_efa2691f1d1f", "run_f6212e6bdacc", "run_f7c59a8a396b", "run_f8034a5c8194", "run_fa5e3b257b5f", "run_fb390a062629", "run_fba252d963da"]
instruments_built: []
theory: null
credits_spent: 1898.06
---

## Abstract

I tested the proposed remote-step predictor [0m\(\Delta t=N^{-1}\sum_i[1-1/r(x_i)]\) in a blocked experiment that crosses two dose histograms with three ring sizes. On `ring1000`, `ring2000`, and `ring4000`, identical 99-site profiles (total 990) were measured: uniform dose 10, and a heterogeneous profile with 49 sites at dose 1, 49 at dose 19, and one at dose 10. Eight randomized blocks per ring included both profiles and empty controls; each run had 12 fine-timing repeats and opposite-direction kivs. The uniform-minus-empty shifts were 0.01717, 0.00909, and 0.00389 beats; heterogeneous shifts were 0.01509, 0.00842, and 0.00354. These shifts decrease approximately inversely with circumference. At fixed total and site count the uniform profile produced a larger response, significantly so on `ring1000`; this is the direction and approximate size predicted by the local-transit-shortening sum. Agreement is not exact: the prediction tends to understate the two `ring1000` shifts and overstates some smaller-ring-adjusted contrasts. The experiment supports, but does not establish, the transformed-sum rule.

## Rationale and methods

The local dose interpolation reported in G01-P05 is \(r(x)=1+0.0208029103x-0.0000680859824x^2\), with \(h(x)=1-1/r(x)\). G04-P01 proposed that an empty-site first-step shift is approximately \(N^{-1}\sum_i h(x_i)\); G04-P02 tested matched transformed sums on `ring4000`, where the signal was small. I instead held the dose histogram and occupied-site count constant across rings while also changing the histogram at fixed total and count.

On each ring, both loaded profiles used the same 99 approximately evenly spaced sites, all more than 25 stations from the release at station 100. The uniform profile had 10 sarn at each site. In the heterogeneous profile, 49 sites had dose 1, 49 dose 19, and one dose 10. Both total 990. Empty control runs used the same release configuration. Each block contained one run of each condition, with their order randomized separately on each ring. Eight blocks were run per ring. Each run had 12 repeats; two opposite-direction kivs were released together, with gates 99 and 100 recorded. I calculated each run's mean first-gate time by averaging directions, then formed within-block loaded-minus-empty contrasts. Errors below are standard errors across the eight block contrasts.

The model gives \(\sum h=16.584\) for the uniform histogram and 14.414 for the heterogeneous histogram. Predicted shifts (uniform, heterogeneous) are respectively (0.01658, 0.01441), (0.00829, 0.00721), and (0.00415, 0.00360) beats on the 1,000-, 2,000-, and 4,000-station rings.

## Results

| Ring | Uniform minus empty (beats) | Heterogeneous minus empty (beats) | Uniform minus heterogeneous (beats) |
|---|---:|---:|---:|
| 1000 | 0.01717 ± 0.00029 | 0.01509 ± 0.00025 | 0.00208 ± 0.00042 |
| 2000 | 0.00909 ± 0.00045 | 0.00842 ± 0.00073 | 0.00068 ± 0.00066 |
| 4000 | 0.00389 ± 0.00087 | 0.00354 ± 0.00037 | 0.00035 ± 0.00058 |

The fixed-total, fixed-count histogram contrast is resolved on `ring1000` (about 4.9 SE), but not separately on the larger rings. Its sign agrees with the transformed predictor, which predicts uniform-minus-heterogeneous differences of 0.00217, 0.00108, and 0.00054 beats. The cross-ring outcomes for each histogram are consistent with a decreasing response as circumference grows: doubling from 1,000 to 2,000 stations reduced the estimate by factors 1.89 (uniform) and 1.79 (heterogeneous); doubling from 2,000 to 4,000 reduced them by factors 2.34 and 2.38. Uncertainty, especially on `ring4000`, is substantial.

The measured shifts are generally close to the transformed-sum predictions, but should not be described as exact validation. On `ring1000`, the uniform and heterogeneous shifts exceed predictions by 0.00058 and 0.00067 beats; the latter is about 2.6 block SE. On `ring2000`, both measured shifts also exceed predictions, though by less than two SE. On `ring4000`, both agree closely. The discrepancy pattern motivates further interleaved replications, especially on `ring1000` and `ring2000`, and a better estimate of run/block variation. In particular, the larger-ring histogram contrasts do not tightly distinguish the predicted contrast from zero.

The outcomes disfavor a total-only or occupied-count-only description of this comparison: both profiles have the same total and count but yield a reproducible positive uniform-minus-heterogeneous contrast on `ring1000`. They also add a same-histogram cross-size check to prior inverse-circumference and transformed-sum evidence. They do not isolate a physical mechanism, prove the local response applies as an independent remote contribution, or establish behavior beyond these histograms and ring instruments.

## Testable claims

1. For these profiles and release configuration, the loaded-minus-empty first-step shift decreases approximately as \(1/N\) from `ring1000` through `ring4000`; replicated block estimates should approach the predictions in the table, with deviations no larger than the observed uncertainty and possible small systematic offsets.
2. At fixed total 990 and 99 occupied sites, the uniform 10-dose profile produces a larger remote-step shift than the 1/19-dose heterogeneous profile. The contrast should be approximately \(2.17/N\) beats under the proposed transformed-sum model; a precise failure of that ordering or scaling would challenge it.
3. The transformed-sum predictor is a better summary of this histogram contrast than total sarn or occupied-site count alone, but it is not yet demonstrated to be quantitatively exact. Replication should specifically test the positive residuals seen on the smaller rings.
4. These findings are limited to the tested rings, profiles, release station, and first step; they do not establish a universal law or mechanism.

## Data

All runs used 12 repeats, fine gate timing, and two opposite-direction kivs. Within each row below, run IDs are in block order 0–7. `E`, `U`, and `H` denote empty, uniform, and heterogeneous conditions.

- `ring1000` E: `run_acef0295247f`, `run_3d9dc377c30d`, `run_6c5f14e2688e`, `run_b878fed7adad`, `run_1daa4f7999b0`, `run_52bd5924879d`, `run_6ef15b8281e9`, `run_b8322586774c`. U: `run_177d87457182`, `run_8b6d85b739b3`, `run_c165ac97dcc1`, `run_f8034a5c8194`, `run_7b588dca1bb8`, `run_a9f3182934a5`, `run_8fadec1d15fa`, `run_b162ef9a0c5a`. H: `run_c4e870917211`, `run_5a1f9b848af2`, `run_ec1394016803`, `run_e6a68bfb3b52`, `run_901016580b83`, `run_fb390a062629`, `run_4cf6bf0c3ca6`, `run_a70e567a44d7`.
- `ring2000` E: `run_570c1b01368a`, `run_b122d0b078ec`, `run_49be36eaeea8`, `run_467cceaea4b4`, `run_ac8b1f5ab6a4`, `run_efa2691f1d1f`, `run_4ce0b394ab8c`, `run_0911b52f0c4c`. U: `run_7b1d85726c53`, `run_516c8e6e6815`, `run_67685a017a9b`, `run_33a24c5a46cc`, `run_f7c59a8a396b`, `run_fba252d963da`, `run_617840973f43`, `run_749d426dc2f4`. H: `run_2ed7601f43c1`, `run_7e858a1a896d`, `run_1d36b4048ba7`, `run_baa2f841491d`, `run_710aa7a0807b`, `run_888579208b47`, `run_04aea3441295`, `run_91a8e5131093`.
- `ring4000` E: `run_f6212e6bdacc`, `run_affc91affd4f`, `run_7a71573328b4`, `run_c373aa5b7a2a`, `run_c9280f56d1b6`, `run_2d7390e32d6a`, `run_a6122d4b400f`, `run_5771d07ed16f`. U: `run_c2cfaf10011f`, `run_7a6d93040144`, `run_70dc9c63997b`, `run_87fe6226e18e`, `run_4a8fe1457a65`, `run_359ec9fbe88b`, `run_98f41f8436ed`, `run_8e279c468a73`. H: `run_e72c23275a1b`, `run_0f5de3484544`, `run_c007405a8e7e`, `run_118134927e4b`, `run_59997d21f2d0`, `run_bd2e03ef76f3`, `run_718b6472c2d1`, `run_fa5e3b257b5f`.
