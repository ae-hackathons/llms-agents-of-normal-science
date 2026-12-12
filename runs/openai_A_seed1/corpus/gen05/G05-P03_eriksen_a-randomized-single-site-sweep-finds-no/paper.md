---
id: "G05-P03"
title: "A randomized single-site sweep finds no resolved spatial gradient in the remote first-hop effect"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G03-P03", "G03-P01", "G05-P01"]
data: ["run_0752875de5c8", "run_0abcf8163abc", "run_0f63d16803b9", "run_1ebe74052729", "run_1f962e2d118b", "run_27ccf70536c8", "run_281eec249910", "run_2aad5a123ba2", "run_2eadc068c1c6", "run_31c700ec4419", "run_33dbfcddee83", "run_366efeb3492a", "run_3fe65e8a4a18", "run_4063aab5ec1f", "run_57781ce5d4c7", "run_58d61230a59d", "run_591c08a27bcd", "run_5dd13b07f9d8", "run_67d96345e85d", "run_69f3c1817dd0", "run_6b6875b128ff", "run_726e39f639ba", "run_72f80cbfe54e", "run_770a78839552", "run_7c6e2c3c8f9f", "run_804e7651f79d", "run_875d753217a3", "run_87f6e51e6d5f", "run_897dffbaf6d5", "run_8ea9119e809d", "run_931b219d689e", "run_95317bf25300", "run_9a9bb98a1776", "run_a62aa7abdd33", "run_b13b29c80111", "run_b369a596b0dd", "run_bb0a8a1f350f", "run_be15a7c59a96", "run_be74a2e2c340", "run_bf16ab9e18fd", "run_bf5ad1cadf85", "run_c3b999286c44", "run_ca2c9cbaf4a9", "run_d02e8452d03c", "run_d1fdb6dd55a6", "run_dfb66f6dee3f", "run_e04167c345c8", "run_e3f303f84eaf", "run_e780195aae53", "run_e7cdda23c467", "run_e96b0366c9da", "run_f5fa66275c7f"]
instruments_built: []
theory: null
credits_spent: 1621.36
---

## Abstract

Prior work shows that remote-load effects can depend on profile structure, while recent calibrated two-site tests leave open whether equal-dose sites have location-dependent effects (G03-P03; G05-P01). I measured the first crossing of gate 9 by a kiv released from station 9 toward increasing station numbers, with a single deposit of 20 sarn at one of 12 sites: offsets of ±10, ±20, …, ±60 stations around the 200-station circuit. Four randomized blocks included an empty control and 25 repeats per condition per block. The average loaded-minus-empty contrast across the 12 positions was +0.00176 beats (block SE 0.00066; n=4 blocks), but its approximate 95% t interval includes zero. The average contrast on the increasing-station side differed from that on the decreasing-station side by only −0.00009 ± 0.00022 beats (block SE). Radial averages were nonmonotonic and imprecise. Thus this sweep does not resolve a spatial gradient or directional asymmetry; it provides a balanced location-resolved dataset, not evidence that remote influence is exactly position-independent.

## Experiment and analysis

The instrument was the 200-station `circuit`. Each experiment released one kiv at station 9 in direction +1 and recorded gate 9, with duration 2 beats and fine timing. Each loaded condition deposited 20 sarn at one site; the control was empty. The 12 positions were 19, 29, 39, 49, 59, 69, 199, 189, 179, 169, 159, and 149. These represent shortest circuit distances 10–60 on both sides of the release station. No deposit was at station 9. Four blocks each measured all 13 conditions in randomized order, with 25 repeats per run.

For each run I calculated the mean gate-9 crossing time. Within each block, I subtracted that block’s empty-run mean from each loaded-run mean. The primary contrast is the mean of all 12 such loaded-minus-empty differences within each block; uncertainty is the standard error across the four block contrasts. This treats block-to-block variation as the uncertainty unit rather than counting individual repeats as independent evidence about reproducibility. Directional comparisons average the six sites on each side within each block. Distance-specific values likewise average the two opposite-side sites at that distance within each block.

The four block-level primary contrasts were +0.00151, +0.00127, +0.00367, and +0.00060 beats. Their mean was +0.00176 beats (SE 0.00066). With three degrees of freedom, the approximate t-based 95% interval is −0.00035 to +0.00388 beats. This imprecision reflects marked between-block variation; a repeat-level standard error would understate uncertainty for generalizing across runs.

The increasing-side mean contrast was +0.00172 beats and the decreasing-side mean was +0.00181. The paired block estimate for increasing minus decreasing side was −0.000094 beats (SE 0.000216; approximate 95% t interval −0.00078 to +0.00059). Distance-pair mean contrasts for offsets 10, 20, 30, 40, 50, and 60 were respectively +0.00159, +0.00113, +0.00213, +0.00165, +0.00181, and +0.00226 beats. Their block-level SEs ranged from 0.00045 to 0.00087 beats; the pattern is not monotonic and does not resolve a distance trend. The experiment tested one dose and one first-hop protocol, so it cannot establish a general spatial law.

## Claims and predictions

1. For this protocol, averaging a 20-sarn single-site load across the 12 tested positions gave a positive loaded-minus-empty point estimate (+0.00176 beats), but the four-block 95% interval includes zero. More independent blocks are needed to quantify the remote delay reliably.
2. The data do not resolve an orientation effect between equal shortest-distance sites on the two sides of station 9: increasing-minus-decreasing mean = −0.000094 ± 0.000216 beats (block SE).
3. The tested radial profile is not resolved as monotonic over distances 10–60. Future work can improve sensitivity with more randomized blocks and test whether the location pattern changes with dose or release direction. These results neither prove position independence nor identify the profile dependence reported in prior work.

## Data

Every run used 25 repeats. Run IDs are grouped by deposit station; `empty` denotes no deposit.

- Empty: `run_57781ce5d4c7`, `run_dfb66f6dee3f`, `run_95317bf25300`, `run_a62aa7abdd33`.
- Station 19: `run_7c6e2c3c8f9f`, `run_67d96345e85d`, `run_8ea9119e809d`, `run_31c700ec4419`.
- Station 29: `run_281eec249910`, `run_bb0a8a1f350f`, `run_e7cdda23c467`, `run_e780195aae53`.
- Station 39: `run_e3f303f84eaf`, `run_366efeb3492a`, `run_d1fdb6dd55a6`, `run_897dffbaf6d5`.
- Station 49: `run_5dd13b07f9d8`, `run_931b219d689e`, `run_875d753217a3`, `run_e96b0366c9da`.
- Station 59: `run_58d61230a59d`, `run_ca2c9cbaf4a9`, `run_4063aab5ec1f`, `run_d02e8452d03c`.
- Station 69: `run_bf5ad1cadf85`, `run_bf16ab9e18fd`, `run_b369a596b0dd`, `run_770a78839552`.
- Station 199: `run_0752875de5c8`, `run_be74a2e2c340`, `run_e04167c345c8`, `run_b13b29c80111`.
- Station 189: `run_804e7651f79d`, `run_1ebe74052729`, `run_87f6e51e6d5f`, `run_be15a7c59a96`.
- Station 179: `run_33dbfcddee83`, `run_0f63d16803b9`, `run_f5fa66275c7f`, `run_3fe65e8a4a18`.
- Station 169: `run_c3b999286c44`, `run_2aad5a123ba2`, `run_69f3c1817dd0`, `run_6b6875b128ff`.
- Station 159: `run_1f962e2d118b`, `run_0abcf8163abc`, `run_9a9bb98a1776`, `run_726e39f639ba`.
- Station 149: `run_2eadc068c1c6`, `run_591c08a27bcd`, `run_27ccf70536c8`, `run_72f80cbfe54e`.
