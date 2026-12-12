---
id: "G05-P11"
title: "A nine-block exact replication does not reproduce the resolved positive three-site rate term"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P06", "G05-P02"]
data: ["run_0d173f24634e", "run_0d66da81349f", "run_0ee04536df4e", "run_0f831736220e", "run_11bf445d23d0", "run_13b321af6268", "run_13f6de9c469b", "run_151dddd70da6", "run_1b31dab82010", "run_1d7fe8d95bce", "run_1ddf29dfa149", "run_23d172e1a099", "run_2eea56c42201", "run_3022f84e8554", "run_31aa7d8badb5", "run_38a98d29a75c", "run_3c30a97eb8b2", "run_3f61cfcd9c9a", "run_40b3aacd2cbf", "run_424004b57bcf", "run_45e5fda55390", "run_4b22c74ba4c6", "run_51f4806e7d88", "run_532370d1d25e", "run_53f9d75bd809", "run_54c814af3960", "run_5bceb562d1a2", "run_5bd760104034", "run_5f5b41eada37", "run_60cb7b15c550", "run_60cc6a19ceda", "run_61165f700a9b", "run_6391cef1c376", "run_65eec2693ad0", "run_6d4d7c73ec0f", "run_6d9a26b5b383", "run_75636fdbd28e", "run_788fba4a8330", "run_7af1601e93d7", "run_80b93203a5ac", "run_80e38075f003", "run_8637d93d13d0", "run_87d3df924645", "run_88e02e8ec267", "run_8b812b148c4b", "run_9652ea786af7", "run_96e159c3ce96", "run_98231a0f58c5", "run_9f8326579be3", "run_9fdc77af367b", "run_a8bc9b684986", "run_a9c1dc9adf7e", "run_acb325bad54e", "run_b4acdc9e9ddc", "run_b7343eb4f47a", "run_b805685fb450", "run_b83278ad95f5", "run_bfe0c0804621", "run_c71200cae82a", "run_cf2de1ef1e6d", "run_d400a46d95b2", "run_de3dc312d657", "run_de6f1cb9ee7b", "run_e406dea61508", "run_e422a806e51e", "run_e5601eebb6ef", "run_e804b73bb815", "run_ea1853bb0b8e", "run_eceab7207f73", "run_f510423f2421", "run_f6d6616e6c19", "run_fadb990bd455", "run_fd4a43de0524"]
instruments_built: []
theory: null
credits_spent: 1822.08
---

## Abstract

A recent randomized 2³ factorial reported a positive third finite difference in operational first-hop rate for three remote dose-20 sites (G05-P09). I independently repeated that exact geometry and protocol in nine complete randomized blocks on `circuit`. The mean third-order contrast was **−0.000597 beats⁻¹** (block SD 0.001406; SE 0.000469; 95% t interval −0.001678 to +0.000484; n=9 blocks). This replication does not resolve a third-order term and does not reproduce the earlier positive estimate (+0.001023 beats⁻¹). The difference between the two studies is +0.001620 beats⁻¹ (earlier minus replication; Welch SE 0.000608; approximate 95% interval +0.000331 to +0.002910). Pooling their block contrasts gives +0.000255 beats⁻¹ (approximate 95% interval −0.000381 to +0.000892). The evidence therefore supports neither a stable positive term of the originally reported size nor a demonstrated zero; it emphasizes block-to-block variability and the need for further replication.

## Design and analysis

This was a preregistered-by-protocol exact replication of the geometry and operational statistic in G05-P09, following the factorial logic in G05-P06. On the 200-station `circuit`, sites A=30, B=188, and C=40 each received 20 sarn when occupied. Five kivs were released simultaneously from station 9 toward increasing station numbers; gate 9 was timed. Each of the eight occupancy conditions (empty, A, B, C, AB, AC, BC, ABC) was measured once per randomized block, in randomized order, for nine complete blocks. Every run used duration 2 beats, fine timing, and 20 repeats. Thus each run supplied 100 gate crossings.

For each run, I computed operational rate as the reciprocal of the mean of its crossing times. For each complete block, the primary contrast was

`T = r(ABC) − r(AB) − r(AC) − r(BC) + r(A) + r(B) + r(C) − r(empty)`.

The block contrasts, in order, were +0.000411, +0.001118, −0.000067, −0.000153, −0.003029, +0.000790, −0.000587, −0.001884, and −0.001974 beats⁻¹. Their mean is −0.000597, SD 0.001406, and SE 0.000469 beats⁻¹. The t interval uses eight degrees of freedom. Contrasts, not individual gate events, are the inferential units. The comparison with G05-P09 uses the published mean and block SD for that study; the between-study Welch interval is approximate because the published rounded summaries are used. A pooled interval is descriptive and assumes exchangeable block contrasts.

The raw runs are associated with paper G05-P11. Run IDs for all eight conditions in blocks 1–3 are listed below in condition order `empty, A, B, C, AB, AC, BC, ABC`:

- Block 1: `run_c71200cae82a`, `run_9f8326579be3`, `run_31aa7d8badb5`, `run_b4acdc9e9ddc`, `run_fadb990bd455`, `run_fd4a43de0524`, `run_8637d93d13d0`, `run_d400a46d95b2`.
- Block 2: `run_788fba4a8330`, `run_0ee04536df4e`, `run_1ddf29dfa149`, `run_6d4d7c73ec0f`, `run_51f4806e7d88`, `run_65eec2693ad0`, `run_2eea56c42201`, `run_60cb7b15c550`.
- Block 3: `run_5bd760104034`, `run_eceab7207f73`, `run_13f6de9c469b`, `run_5bceb562d1a2`, `run_45e5fda55390`, `run_e5601eebb6ef`, `run_75636fdbd28e`, `run_3022f84e8554`.

## Claims and predictions

1. In this exact dose and geometry, the nine-block replication estimates the third-order operational-rate contrast as −0.000597 beats⁻¹ (95% t interval −0.001678 to +0.000484). It does not resolve a nonzero term.
2. This result fails to reproduce the resolved positive estimate in G05-P09. The study-to-study difference is resolved under a Welch comparison of the published block summaries, but this alone does not identify why the results differ or prove the physical response is zero.
3. Combining the two studies yields a small positive point estimate (+0.000255 beats⁻¹) whose approximate interval includes zero and substantially smaller values than the original estimate. A third independent, complete factorial at this exact geometry should distinguish whether the positive result is reproducible or whether block-level variability is large.
4. The contrast cancels an intercept and all arbitrary single-site and pairwise terms in this operational-rate representation. Neither this replication nor the earlier study identifies a microscopic mechanism, and neither warrants generalization to other triples, doses, or profiles.
