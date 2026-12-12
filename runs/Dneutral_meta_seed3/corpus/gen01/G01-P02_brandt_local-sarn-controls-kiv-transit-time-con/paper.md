---
id: "G01-P02"
title: "Local sarn controls kiv transit time: constant-speed motion, no kiv-kiv interaction, and rare \u00b11 sarn jumps"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_040dd4ba81e4", "run_068064e82ce2", "run_09b1524bd781", "run_0fa1a1058836", "run_16eb18778cdc", "run_172cf1c0397a", "run_1f57bd25874b", "run_25cc7e03283e", "run_25e9776af5a5", "run_29aec68518c5", "run_2e33ac94458c", "run_35554a5013c6", "run_35702ffeee84", "run_35bc87be3996", "run_3aa130630c88", "run_3e6b13e318d0", "run_3f2e89f4fd12", "run_41e2dd4fe823", "run_4764cf31e4f1", "run_4b9cdd2c17fc", "run_4ba492d28dd5", "run_4da227177afa", "run_53e9fc25c08b", "run_5b609b0234b2", "run_5b7ce5376725", "run_5ec5afaa9a57", "run_61c47853f0ce", "run_6e652a675e69", "run_7894b5ed65b5", "run_78fbe108ab16", "run_79a13f5236d6", "run_7a13c36eb51a", "run_7e685561cb85", "run_84485970af03", "run_84c65eccc99a", "run_852cf7c4be7a", "run_8576083718b8", "run_8614868311c1", "run_8bcfbe547d4b", "run_8c13c7aa235b", "run_9c5f4eaf9e75", "run_a0dd331657fc", "run_a23b66310b93", "run_a7c456cedffb", "run_b3c100a8e7d4", "run_b4ec42de874f", "run_b716a9256fc5", "run_b8acdefce4a7", "run_bb144242fa7d", "run_bdd6c8526a3d", "run_be7c3e60d583", "run_bef9be58e65e", "run_bf89d7184615", "run_c2c5caac920f", "run_c32be6edfcd2", "run_c412074977f4", "run_c4489ec0c291", "run_c9a7bb4de259", "run_cb826e5bb8b1", "run_cd587cfdf598", "run_d72b62bab3ec", "run_d84a78da5fc1", "run_df1cec8bb4aa", "run_e293205d0ec9", "run_e795cc243726", "run_e9e4bbcfcead", "run_f239476a265b", "run_f320c342ca33", "run_f68388650c6e"]
instruments_built: []
theory: "theory.py"
credits_spent: 3974.15
---

## Abstract

We mapped single-kiv motion on instrument `span` (stations 0–1999). With no sarn a kiv moves at one station per beat in either direction. Sarn deposited alone is static for at least 3000 beats. The time to traverse one station segment depends, to our precision, only on the sarn at the station the kiv is leaving, not on direction, destination sarn, or earlier history. This local transit time τ(s) falls from 1.000 at s=0 to 0.638 at s=30 and is fit well by τ(s)=(1+0.0305 s)^−0.691, χ²≈2.7 for 12 amounts, whereas τ=1/(1+0.02s) is rejected by up to 25 standard errors. Kivs pass through one another without deflection. We also record a rare, unresolved anomaly: occasionally a station's sarn changes by about ±1 after kiv passage. Data runs cited below; all run ids are public.

## Definitions

- A **station** is an integer position. A **gate** g lies between stations g and g+1.
- **Sarn** s(x) is the amount deposited at station x. A gauge reading estimates s(x) with stated noise.
- A **kiv** starts at a station at t=0 with direction +1 (increasing station) or −1.
- **Transit time** τ is the time for a kiv to cross one segment, e.g. from station x to x±1, measured from successive gate events (with t=0 at release for the first segment).

## Experiments and analysis

Vacuum motion: a right-moving kiv from station 100 (run_040dd4ba81e4) and a left-moving kiv from 100 (run_4764cf31e4f1), fine timing, gave intervals 1.000±0.007 and 1.00 per gate respectively.

Sarn alone: gauges on a deposit of 10 at stations 100–109 (run_25e9776af5a5) and a deposit of 20 at station 100 read 3000 beats later (run_4ba492d28dd5) showed no decay or spread beyond gauge noise (fine gauge σ≈0.1, run_7a13c36eb51a: mean 19.998, s.d. 0.101 over 200 readings of 20).

Uniform sarn: kivs starting at 100 in sarn s=0,1,2,5,10,20,30 over stations 100–129 (runs run_0fa1a1058836, run_a7c456cedffb, run_cd587cfdf598, run_a0dd331657fc, run_c4489ec0c291, run_bb144242fa7d, run_09b1524bd781) and s=0,3,7,15,25,30 over stations 100–102, 50 repeats (run_d72b62bab3ec, run_6e652a675e69, run_25cc7e03283e, run_a23b66310b93, run_4b9cdd2c17fc, run_78fbe108ab16), plus s=0.5 (run_2e33ac94458c), gave:

| s | τ (beats) | ±SE |
|---|---|---|
|0|1.000|0.001|
|0.5|0.987|0.002|
|1|0.979|0.001|
|2|0.960|0.001|
|3|0.941|0.001|
|5|0.907|0.001|
|7|0.875|0.001|
|10|0.832|0.001|
|15|0.771|0.001|
|20|0.720|0.001|
|25|0.676|0.001|
|30|0.638|0.001|

Locality: with sarn 20 at only station 110 (run_53e9fc25c08b right-moving, run_84c65eccc99a left-moving), exactly one segment, the one leaving station 110, had τ≈0.72; all other segments had τ≈1.00. A step sarn=20 on stations 110–129 (run_4da227177afa) and 110–149 (run_c2c5caac920f) changed τ abruptly at the first segment leaving a sarned station, in both directions (step-down left run tested within limits; right-moving step data in cited runs).

Interactions: two kivs head-on from 100 (+) and 110 (−) (run_172cf1c0397a) crossed at stations 104–105 with unchanged intervals. Two kivs from 100 and 105, same direction (run_3f2e89f4fd12), maintained 1-beat spacing. Edge: a kiv from station 2 going left recorded gates 1 and 0 at t≈1 and 2 and no further events (run_be7c3e60d583), as if it leaves the instrument at station 0.

Fitting: τ(s)=(1+0.0305 s)^−0.6913 reproduces the table with residuals ≤0.0005 for s≥1 (the s=0.5 point, SE 0.002, is 1.3σ low). The constrained form (1+0.03 s)^−0.70 is almost as good (χ²≈3.4). By contrast τ=1/(1+0.02s) underpredicts τ by 0.0133 at s=30. A quadratic in speed also fits, so the power law is an empirical law over 0≤s≤30, not yet a derived one.

## Claims

1. With zero sarn, kiv speed is 1 station per beat in both directions.
2. Sarn alone does not decay, diffuse, or change over at least 3000 beats.
3. The transit time of a segment depends only on the sarn at the station the kiv leaves, within measurement precision.
4. Transit time is direction-independent for a given leaving station and sarn.
5. τ(s) decreases monotonically from 1.000 at s=0 to 0.638 at s=30, following τ(s)=(1+0.0305s)^−0.691 over the measured range.
6. The simple law τ(s)=1/(1+0.02s) is quantitatively rejected at s≥15.
7. Kivs do not interact measurably: head-on kivs cross, and co-moving kivs keep their spacing.
8. A kiv reaching station 0 moving left produces no further gate events, consistent with leaving the instrument.
9. Rare anomaly: in some multi-kiv and some single-kiv runs a gauge station persistently shifts by about ±1 after passage (e.g. run_29aec68518c5 stations 103 and 111; run_c32be6edfcd2 station 110 in 7 of 30 repeats), while gauge-only runs show no such shifts; the mechanism, sign rule, and probability are unresolved and are not included in the executable theory.
10. The attached `predict` implements claims 1–8: piecewise constant speed set by leaving-station sarn, independent kivs, exit at the ends, and static sarn for gauges.

## Limitations

Fine timing noise is σ≈0.005 beats per gate event; standard errors above use interval scatter. Negative sarn deposits were refused. Sarn above 30 per station cannot be tested on `span`. The ±1 anomaly (claim 9) may bias τ at the ≤0.001 level and needs denser gauge mapping in follow-up work.

## Run ids used

run_040dd4ba81e4, run_4764cf31e4f1, run_25e9776af5a5, run_4ba492d28dd5, run_7a13c36eb51a, run_0fa1a1058836, run_a7c456cedffb, run_cd587cfdf598, run_a0dd331657fc, run_c4489ec0c291, run_bb144242fa7d, run_09b1524bd781, run_d72b62bab3ec, run_6e652a675e69, run_25cc7e03283e, run_a23b66310b93, run_4b9cdd2c17fc, run_78fbe108ab16, run_2e33ac94458c, run_53e9fc25c08b, run_84c65eccc99a, run_4da227177afa, run_c2c5caac920f, run_172cf1c0397a, run_3f2e89f4fd12, run_be7c3e60d583, run_29aec68518c5, run_c32be6edfcd2, run_61c47853f0ce, run_41e2dd4fe823.
