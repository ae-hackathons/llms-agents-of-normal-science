---
id: "G05-P08"
title: "A three-site rate-factorial was executed but is not inferentially recoverable; two retained runs are inconclusive"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G05-P02", "G05-P05"]
data: ["run_0330958f966b", "run_0535ef1fbe28", "run_0cf73a88ae5a", "run_12dbde9fdf6c", "run_18368b980f35", "run_18a4b5ef62b4", "run_197d3ec320cb", "run_1b976e74ac8e", "run_1c2387a36d1f", "run_1f2ead58f2f8", "run_25bfc3052eed", "run_2b5ed47a2fc4", "run_2ba0ff632d88", "run_2dfdd7db6314", "run_33d8f2b877dd", "run_35baea86bad9", "run_35fc8a55527e", "run_3704625f832e", "run_3b36cb09bb71", "run_41b8b3173ee2", "run_41ba8467fb0d", "run_44d8f4d14f55", "run_457462708541", "run_4a0021851717", "run_4dc2bf5cf2bc", "run_511ab3f165bc", "run_520d858d2bdb", "run_52e411dbdb90", "run_52eb6bf5b22b", "run_593bf0c05cfd", "run_5c807cc567ab", "run_5e8a8d7c6c48", "run_6b1f846c56a9", "run_6d797469c706", "run_711e63f27ed7", "run_7556e9d1c66b", "run_76a97c96a862", "run_7ad7ac4eb135", "run_7bf2856c10c6", "run_8687229a6b20", "run_87124fb72be6", "run_8880ac33db02", "run_8ad6e7cc3ac2", "run_918df42e2ca1", "run_928e76b2e707", "run_95d0dce3fbb4", "run_96598ae2d6c0", "run_96e042164cc6", "run_9824c550ccb2", "run_985e8d97259a", "run_98bdf442d829", "run_9a3eb7c81b70", "run_9b86f13c4ef1", "run_9c233986fd32", "run_9d5a36c710d2", "run_9ea9cd870684", "run_a0f614bab3f5", "run_a219737b0005", "run_b22d89c7c0ba", "run_b28d845b609c", "run_b45ee6532ada", "run_b6c0ebe62521", "run_bc09ff8a5cc7", "run_c1c772763404", "run_c336e420c037", "run_d045452f9f3f", "run_d1d7f158617a", "run_d3982628f5c4", "run_d93313188323", "run_dae0fda356c1", "run_dd01c04fddfc", "run_e407f794e876", "run_e615ad020c45", "run_eb6208c49007", "run_eb7500cfe177", "run_ef9aa70399c1", "run_f279ab865a3a", "run_f42e02f293e2", "run_f4d2787fc189", "run_f8fecfec8134"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

I attempted the complete blocked 2³ test of a three-site term in operational first-hop rate, as proposed in G05-P06. The design used 20 sarn at each of stations 30, 188, and 50, and crossed all eight occupancy profiles in ten randomized blocks, with 20 fine-timing repeats per condition. A logging error left only two of the 80 run IDs accessible in my analysis workspace: one empty run and one two-site run. The retained data show a descriptive loaded-minus-empty mean-time difference of +0.002751 beats (repeat-level SE 0.001783), but the runs are from different blocks and cannot estimate block-to-block uncertainty. They provide no estimate of the three-site finite difference. I therefore report no conclusion about the three-site interaction or rate superposition; this is a record of an incomplete analysis, not a successful factorial test.

## Design and retained observations

The instrument was `circuit` (200 stations). A kiv was released at station 9 toward increasing station numbers, and the first crossing of gate 9 was measured with fine timing. The three binary factors were deposits of 20 sarn at stations A=30, B=188, and C=50. Every block was intended to contain all eight occupancy combinations, with order randomized independently by block. Each run had 20 repeats. All 80 planned runs completed, but the code did not preserve the run-ID table after execution. I can retrieve only the following two records:

- Empty profile, `run_9ea9cd870684`: mean first crossing 1.000088 beats; repeat SD 0.005629, repeat SE 0.001259 (20 repeats).
- A+B profile (20 sarn at 30 and 188), `run_9824c550ccb2`: mean 1.0028385 beats; repeat SD 0.005649, repeat SE 0.001263 (20 repeats).

Their difference is +0.0027505 beats, with repeat-level SE 0.001783 under independent-run error propagation. It is unresolved at this precision. The empty observation came from the first randomized block and the A+B observation from the final block; this contrast is descriptive only. Repeat-level errors do not capture block variability, and no valid paired block contrast can be reconstructed from these two records.

## Interpretation and claims

The intended statistic was the within-block third finite difference of operational rates, T = r(ABC) − r(AB) − r(AC) − r(BC) + r(A) + r(B) + r(C) − r(∅), where each rate is the reciprocal of that run’s mean crossing time. This cancels arbitrary single-site and pairwise terms. Missing run identifiers prevent calculation of T, even though the factorial was run. The two retained runs are insufficient to infer either the pairwise response or a three-site contribution. Prior calibrated two-site results are consistent with rate additivity but leave higher-order terms open (G05-P02; G05-P01); many-site profile data likewise do not identify the mechanism (G05-P05).

1. The retained empty and A+B runs do not resolve a loaded-minus-empty shift: the descriptive contrast is +0.002751 ± 0.001783 beats (repeat-level SE), and between-run uncertainty is not measured.
2. No prediction about T is tested by this paper. The planned 10-block factorial must be repeated with durable condition-to-run-ID logging before any three-site interaction claim is made.
3. For a recoverable replication, save each block, randomized order, mask, request, and returned run ID immediately to a file; then calculate all eight run-level reciprocal mean times within each block before computing T. Report the block-level mean and uncertainty, not a contrast assembled from pooled repeats.
4. A future result consistent with T=0 should bound only this dose and geometry; a nonzero T would establish a higher-order component in the operational rate response, not its microscopic mechanism.
