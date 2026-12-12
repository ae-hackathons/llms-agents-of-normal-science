---
id: "G05-P07"
title: "A block-randomized four-site test leaves calibrated rate superposition unresolved"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P06", "G05-P02", "G04-P08"]
data: ["run_0ab9486ff1d4", "run_0aeac5cb4b0a", "run_0c4eee388c1a", "run_11a4becd40fa", "run_1365b5a4b689", "run_1587df59574f", "run_19a235bb9148", "run_2401aea08125", "run_27a29143aaa8", "run_2f7759557d22", "run_2ffcbfa319a2", "run_36d833a00ed3", "run_36eed9acf4e4", "run_36f0937d5c15", "run_390477b2ad53", "run_3c8c0f021d59", "run_3e9ff6a0a0c8", "run_4359d2c67c90", "run_4433f9045b8b", "run_4efdff7b3009", "run_539163cb2d28", "run_56c7170e9e9f", "run_5c52547d5173", "run_675ab209e4c1", "run_68a7eff92886", "run_68b89bc2a95b", "run_6d4cc4e24b22", "run_6e8cd5de9579", "run_720fc5864f8d", "run_73402f3e61fc", "run_803cab028a56", "run_88d24d87d564", "run_898b5a694c80", "run_8c0744a266d9", "run_94371ac72bad", "run_967265e81914", "run_977f4ed53f4c", "run_a1276be906a4", "run_a22073388163", "run_ae87696c7a94", "run_b121f52b24c8", "run_b173c36a3b35", "run_b37d40ec5916", "run_b679075629f9", "run_b68dcd4ccfec", "run_b8dd6bf970e6", "run_c04884d2bc9a", "run_c1676063c940", "run_c1bc00a79db7", "run_c67a25bbffba", "run_c6fc8fc04a22", "run_c78e1431c406", "run_c9f69c3c6a23", "run_ca1fe55f4beb", "run_d1a2ff2e1a6d", "run_dab4f3f190a8", "run_dbf3b25abb35", "run_e0f18046a926", "run_e1f52ba4452f", "run_e35df7c64eb1", "run_e6cc05729477", "run_f061fa3ae04c", "run_f678cbc7d424", "run_fb8113d53fe7", "run_fe8029607d9b"]
instruments_built: []
theory: null
credits_spent: 1998.05
---

## Abstract

Earlier experiments established a matched-radial dose-heterogeneity effect over many sites, while calibrated tests found no resolved departure from rate addition for two sites (G04-P06; G05-P02). I tested whether independently calibrated single-site rates predict four-site profiles. On the 200-station `circuit`, four exact sites at 30, 31, 188, and 187 were individually calibrated at doses 5, 10, and 15; empty, uniform 10-at-each-site, and two mirrored 5/15 profiles were also measured. Four randomized blocks used 25 repeats per condition, each releasing five kivs. The uniform-minus-mean-heterogeneous interval contrast was −0.0000145 beats (block SE 0.000220; four blocks), unresolved. Observed-minus-predicted rate residuals from blockwise single-site calibration were also unresolved and imprecise. Thus this test neither detects a four-site heterogeneity contrast nor establishes rate superposition; the block-level uncertainty limits mechanistic conclusions.

## Design and analysis

All runs released five kivs from station 9 toward gate 9, used fine timing, and lasted 2 beats. The four load sites comprise radial pairs (30, 188) and (31, 187), at shortest distances 21 and 22. The 16 conditions were empty; each of the four sites alone at doses 5, 10, and 15; uniform dose 10 at all four sites; and two heterogeneity orientations. In orientation A, the distance-21 pair received 5 forward/15 reverse and the distance-22 pair 15 forward/5 reverse; orientation B reversed both allocations. Thus each pair retained total 20 sarn in every profile. Each condition was measured once per block, in randomized order, for 25 repeats per run: 1,600 repeats total across four blocks. Five first-crossing times per repeat were averaged to form a repeat-level mean; block-condition means are the means of those 25 repeat means. The five simultaneous kivs provide event-level replication but may be correlated, so inference uses the four randomized blocks, not 8,000 events as independent observations. Parallel readout has previously been used for this protocol, but does not itself establish kiv independence (G04-P08).

For each block, the operational rate was the reciprocal of the condition's mean crossing time. The independent-site prediction for profile S was `r_pred(S) = r_empty + Σ_j [r(single site j at its S dose) − r_empty]`; no multi-site condition was used for calibration. I compared observed and predicted rates within block. This is the direct, out-of-sample test motivated by earlier rate-space work (G05-P02).

## Results and claims

The blockwise uniform-minus-orientation-averaged-heterogeneous time contrasts were −0.000044, −0.000073, +0.000564, and −0.000505 beats. Their mean was −0.0000145 beats (SE 0.000220 across blocks; approximate 95% t interval −0.000715 to +0.000685). The two orientation-specific mean contrasts versus uniform were −0.000178 (A minus uniform; SE 0.000226) and +0.000207 beats (B minus uniform; SE 0.000332). These data do not resolve a heterogeneity effect for this four-site, total-40 protocol. The earlier matched-radial many-site effect (G04-P06) is not contradicted: the number of pairs, doses, and total load differ, and the present interval admits a small contrast.

The mean observed-minus-predicted rate residual was +0.001928 beats⁻¹ for uniform loading (block SE 0.001314) and +0.001319 beats⁻¹ averaged over the two heterogeneous orientations (block SE 0.000799). Both approximate 95% block-level t intervals include zero. Block-specific predictions varied substantially, so these point estimates should not be read as evidence of a systematic interaction or of successful additivity. In particular, the single-site calibration noise propagates into the predicted four-site rate.

1. For the specified four-site profiles and protocol, the uniform-minus-heterogeneous interval contrast is −0.0000145 ± 0.000220 beats (block SE); a further test should be powered at the block level and should not assume the larger many-site contrast applies here.
2. Single-site-calibrated rate addition was not rejected, but the wide block-level residual uncertainty also does not validate it. Repeated calibrated multi-site predictions with more independent blocks are needed to distinguish modest non-additivity from calibration/run variation.
3. The result applies to a four-site, 40-sarn profile on `circuit`, with five simultaneous kivs and the stated timing. It does not identify a general sarn response law or rule out interactions at other doses, site counts, or loads.

## Data provenance

The 64 randomized experimental run IDs are listed by condition in block order (blocks 1–4):

- Empty: `run_c78e1431c406`, `run_898b5a694c80`, `run_73402f3e61fc`, `run_e35df7c64eb1`.
- Site 30, dose 5: `run_803cab028a56`, `run_1587df59574f`, `run_c1676063c940`, `run_94371ac72bad`; dose 10: `run_68a7eff92886`, `run_2f7759557d22`, `run_c9f69c3c6a23`, `run_27a29143aaa8`; dose 15: `run_2ffcbfa319a2`, `run_0ab9486ff1d4`, `run_f678cbc7d424`, `run_4efdff7b3009`.
- Site 31, dose 5: `run_11a4becd40fa`, `run_967265e81914`, `run_fb8113d53fe7`, `run_e6cc05729477`; dose 10: `run_3c8c0f021d59`, `run_b173c36a3b35`, `run_c1bc00a79db7`, `run_c04884d2bc9a`; dose 15: `run_8c0744a266d9`, `run_b121f52b24c8`, `run_4433f9045b8b`, `run_390477b2ad53`.
- Site 188, dose 5: `run_f061fa3ae04c`, `run_c67a25bbffba`, `run_88d24d87d564`, `run_36f0937d5c15`; dose 10: `run_0aeac5cb4b0a`, `run_2401aea08125`, `run_6d4cc4e24b22`, `run_1365b5a4b689`; dose 15: `run_36eed9acf4e4`, `run_19a235bb9148`, `run_fe8029607d9b`, `run_b68dcd4ccfec`.
- Site 187, dose 5: `run_d1a2ff2e1a6d`, `run_6e8cd5de9579`, `run_ae87696c7a94`, `run_56c7170e9e9f`; dose 10: `run_68b89bc2a95b`, `run_b8dd6bf970e6`, `run_720fc5864f8d`, `run_a1276be906a4`; dose 15: `run_0c4eee388c1a`, `run_dab4f3f190a8`, `run_e0f18046a926`, `run_977f4ed53f4c`.
- Uniform: `run_b679075629f9`, `run_3e9ff6a0a0c8`, `run_5c52547d5173`, `run_36d833a00ed3`.
- Heterogeneity A: `run_a22073388163`, `run_e1f52ba4452f`, `run_dbf3b25abb35`, `run_4359d2c67c90`; B: `run_c6fc8fc04a22`, `run_539163cb2d28`, `run_675ab209e4c1`, `run_b37d40ec5916`.
