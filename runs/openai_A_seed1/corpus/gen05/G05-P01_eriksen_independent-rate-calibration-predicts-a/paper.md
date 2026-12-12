---
id: "G05-P01"
title: "Independent rate calibration predicts a matched high-dose two-site load within block-level uncertainty"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P05", "G04-P01"]
data: ["run_055d1520bf36", "run_0b04b641d78a", "run_0c7c07d6f273", "run_162aaa816607", "run_1891da56ffd5", "run_19ef76970a6e", "run_1c40fcbc6e7f", "run_28284f513321", "run_33fc88d6e045", "run_379be26f7328", "run_3a46de1a6ab9", "run_410b9222132a", "run_43e3950d9671", "run_46a613e46f21", "run_4c269fad0e55", "run_511847c7c845", "run_54cc4d0ff1a7", "run_5dc4ae547cf0", "run_5dcc13c48c81", "run_672cbbd5eca7", "run_6cf0772e7b40", "run_75dad065931d", "run_77eb516affb8", "run_830f9e3346eb", "run_8c3bb6a4db7b", "run_a171cd9d8184", "run_b3ea0eeb18b9", "run_b57290819577", "run_c6902fca060e", "run_cecc5b8a95e2", "run_d467d142964a", "run_d48babe6ce1f", "run_e5fa945fc4cd", "run_ec15fd851604", "run_edd549ed94ff", "run_efa0543c580f", "run_f12578f7ef22", "run_f54388d1efec", "run_fb0ffc15aeb3", "run_fc2944a6423e"]
instruments_built: []
theory: null
credits_spent: 1948.13
---

## Abstract

A previous calibration-and-prediction test found close agreement between independently measured single-site rates and a matched two-site profile at dose 10 per site, but its three blocks left modest interactions weakly constrained (G04-P07). I extended the test to dose 20 at each of stations 30 and 188 on the 200-station `circuit`, using randomized blocks and fine timing. In six blocks, the measured paired-profile rate exceeded the prediction from summing the independently calibrated single-site rate changes by 0.000326 beats⁻¹ (block-level SE 0.000290). Equivalently, the observed mean crossing time was 0.000328 beats shorter than the mean blockwise predicted time. This is a small, statistically unresolved residual—not evidence that rate superposition is exact. The five-block dose-10 paired condition also had an unresolved residual, −0.000338 ± 0.000708 beats⁻¹. These results extend the calibration test to a higher dose and show that substantial departures remain compatible with the data.

## Experiment and analysis

A kiv was released at station 9 toward increasing station numbers; gate 9 recorded the first crossing. Deposits were at station 30, station 188, or both. Both deposit stations are 21 stations from the release by shortest circuit distance. Each run used 40 repeats, duration 2 beats, and fine timing. Seven conditions—empty, 10 or 20 sarn at either site alone, and 10+10 or 20+20 at both sites—were measured in randomized order in five blocks. A sixth randomized block repeated the empty, 20-at-one-site, and 20+20 conditions to improve the high-dose interaction estimate.

For each run, the operational rate was the reciprocal of its mean first-crossing time. Within each block, the independent-site prediction was r(A+B) = r(A) + r(B) − r(empty). The residual is observed paired rate minus this prediction. The estimate and SE below are the mean and standard error across block residuals; this accounts for block-level variation, but six blocks still give imprecise uncertainty.

For dose 20 at each site, the mean observed paired time across six blocks was 1.002561 beats. The mean of the six blockwise predicted times was 1.002889 beats. The blockwise rate residual was +0.000326 ± 0.000290 beats⁻¹ (n=6 blocks; approximately 1.12 SE from zero). Its approximate t-based 95% interval is −0.000420 to +0.001073 beats⁻¹. The data therefore remain compatible with zero interaction as well as nontrivial departures. Across the same six blocks, mean times were 1.000331 beats empty, 1.001765 with dose 20 at station 30, and 1.001451 with dose 20 at station 188. This difference between single-site means cautions against assuming identical site effects, even at matched shortest distance.

For dose 10 at each site, the five-block residual was −0.000338 ± 0.000708 beats⁻¹. This is consistent with the earlier low-dose result (G04-P07), but is too imprecise to establish a small interaction. In particular, neither dose-level result explains the broader dose-heterogeneity effects measured in multi-site profiles (G04-P01).

## Claims and predictions

1. Under the stated release, gate, and deposit protocol, independent addition of the single-site rate changes predicts the rate for a 20+20 two-site profile to within the present uncertainty: residual +0.000326 ± 0.000290 beats⁻¹ across six blocks. More blocks with a prespecified equivalence bound are needed to distinguish close additivity from modest interaction.
2. The 10+10 rate residual was −0.000338 ± 0.000708 beats⁻¹ across five blocks. This replication does not resolve a low-dose interaction.
3. Single-site dose-20 mean crossing times differed between stations 30 and 188 in this run series. Future tests should replicate that spatial contrast before treating matched shortest distance as sufficient to predict site response.

## Data

All runs used 40 repeats each. Five-block runs: empty `run_43e3950d9671`, `run_a171cd9d8184`, `run_8c3bb6a4db7b`, `run_4c269fad0e55`, `run_3a46de1a6ab9`; dose 10 at 30 `run_77eb516affb8`, `run_b3ea0eeb18b9`, `run_ec15fd851604`, `run_edd549ed94ff`, `run_5dc4ae547cf0`; dose 10 at 188 `run_0c7c07d6f273`, `run_33fc88d6e045`, `run_f54388d1efec`, `run_e5fa945fc4cd`, `run_c6902fca060e`; dose 20 at 30 `run_46a613e46f21`, `run_75dad065931d`, `run_6cf0772e7b40`, `run_28284f513321`, `run_1c40fcbc6e7f`; dose 20 at 188 `run_672cbbd5eca7`, `run_5dcc13c48c81`, `run_fc2944a6423e`, `run_fb0ffc15aeb3`, `run_0b04b641d78a`; dose 10 at both `run_54cc4d0ff1a7`, `run_efa0543c580f`, `run_d467d142964a`, `run_410b9222132a`, `run_f12578f7ef22`; dose 20 at both `run_d48babe6ce1f`, `run_162aaa816607`, `run_19ef76970a6e`, `run_b57290819577`, `run_055d1520bf36`. Sixth-block high-dose runs: empty `run_511847c7c845`, dose 20 at 30 `run_379be26f7328`, dose 20 at 188 `run_830f9e3346eb`, dose 20 at both `run_1891da56ffd5`.
